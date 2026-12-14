import asyncio
from websockets.asyncio.client import connect
import json
import sltfluxpy.log as log
from . import config
from livekit import rtc

advancedlog = config.advanced_logging
websocket = None
room = None
mic_source = None
mic_track = None
mic_stream = None
mic_task = None
mic_publication = None

async def gatewayconnect(subscriptions):
    token = config.token
    gatewayapi = config.gatewayapi
    global websocket
    async with connect(gatewayapi, max_size=10 * 1024 * 1024) as websocket:
        log.success("Connected to gateway!")
        authobj = {"op": 2,"d": {"token": token,"properties": {"os": "Linux","browser": "Fluxer Client","device": "desktop"}}}
        await websocket.send(json.dumps(authobj))

        queue = asyncio.Queue()

        async def receiver():
            async for message in websocket:
                await queue.put(json.loads(message))
                if advancedlog:
                    print(message)

        async def heartbeat():
            while True:
                await websocket.send(json.dumps({"op": 1,"d": 42}))
                await asyncio.sleep(41.25)
        
        heartbeat_task = asyncio.create_task(heartbeat())
        receiver_task = asyncio.create_task(receiver())
        
        log.success("Done subscribing to channels, websocket ready!")
        try:

            ready = False

            while True:
                message = await queue.get()
                event = message.get("t")

                if event == "READY" and not ready:
                    await lazyrequest(websocket, subscriptions)
                    ready = True

                elif event == "VOICE_SERVER_UPDATE":
                    data = message.get("d", {})
                    await connectvc(data["endpoint"], data["token"])

                elif event == "VOICE_STATE_UPDATE":
                    pass

                elif event == "GATEWAY_ERROR":
                    print("GATEWAY ERROR:", message.get("d", message))
                
                yield message
                queue.task_done()

        finally:
            websocket = None
            heartbeat_task.cancel()
            receiver_task.cancel()

async def lazyrequest(websocket, message):
    await websocket.send(json.dumps(message))

async def joinvc(guild_id, channel_id):
    if websocket is None:
        raise RuntimeError("Not connected to gateway!")

    payload = {"op": 4,"d": {"guild_id": str(guild_id),"channel_id": str(channel_id),"self_mute": False,"self_deaf": False}}

    await websocket.send(json.dumps(payload))

async def leavevc(guild_id):
    if websocket is None:
        raise RuntimeError("Not connected to gateway!")

    await stopmic()

    await websocket.send(json.dumps({"op": 4,"d": {"guild_id": guild_id,"channel_id": None}}))

    if room is not None:
        await room.disconnect()

async def connectvc(endpoint, token):
    global room
    print("LiveKit endpoint:", endpoint)
    if room is not None:
        await room.disconnect()
    room = rtc.Room()

    room.on("data_received", on_data_received)
    await room.connect(endpoint, token)
    log.success("Connected to LiveKit voice server!")

def getroom():
    return room

def on_data_received(packet):
    print("Received:", packet.data.decode("utf-8"))

async def startmic(device=None):
    """"""
    global mic_source, mic_track, mic_stream, mic_task, mic_publication

    if room is None or not room.isconnected():
        raise RuntimeError("Not connected to a voice channel!")

    if mic_stream is not None:
        return

    import sounddevice as sd

    mic_source = rtc.AudioSource(48000, 1)
    mic_track = rtc.LocalAudioTrack.create_audio_track("microphone", mic_source)

    options = rtc.TrackPublishOptions()
    options.source = rtc.TrackSource.SOURCE_MICROPHONE

    mic_publication = await room.local_participant.publish_track(mic_track, options)

    loop = asyncio.get_running_loop()
    queue = asyncio.Queue(maxsize=50)

    def callback(indata, frames, time_info, status):
        audio = bytes(indata)

        def enqueue():
            try:
                queue.put_nowait(audio)
            except asyncio.QueueFull:
                pass

        loop.call_soon_threadsafe(enqueue)

    mic_stream = sd.RawInputStream(device=device,samplerate=48000,channels=1,dtype="int16",blocksize=480,callback=callback)

    mic_stream.start()

    async def send_audio():
        while True:
            audio = await queue.get()

            frame = rtc.AudioFrame(data=audio,sample_rate=48000,num_channels=1,samples_per_channel=480)

            await mic_source.capture_frame(frame)

    mic_task = asyncio.create_task(send_audio())
    log.success("Microphone transmitting!")

async def stopmic():
    global mic_source, mic_track, mic_stream, mic_task, mic_publication

    if mic_stream is not None:
        mic_stream.stop()
        mic_stream.close()

    if mic_task is not None:
        mic_task.cancel()
        try:
            await mic_task
        except asyncio.CancelledError:
            pass

    if mic_publication is not None and room is not None and room.isconnected():
        await room.local_participant.unpublish_track(mic_publication.sid)

    mic_source = None
    mic_track = None
    mic_stream = None
    mic_task = None
    mic_publication = None