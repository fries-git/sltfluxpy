room = None
mic_source = None
mic_track = None
mic_stream = None
mic_task = None
mic_publication = None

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

                elif event == "VOICE_SERVER_UPDATE":
                    data = message.get("d", {})
                    await connectvc(data["endpoint"], data["token"])

                elif event == "VOICE_STATE_UPDATE":
                    pass

                elif event == "GATEWAY_ERROR":
                    print("GATEWAY ERROR:", message.get("d", message))