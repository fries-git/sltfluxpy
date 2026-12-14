
import asyncio
import os
import sounddevice as sd

from dotenv import load_dotenv
from livekit import rtc
from sltfluxpy import *

load_dotenv()

doadvancedlogging(True)
config.settoken(os.getenv("TOKEN"))

GUILD_ID = 1550942247631982592
CHANNEL_ID = 1550942247631982596

SAMPLE_RATE = 48000
FRAME_SAMPLES = 480

devices = [(i, d) for i, d in enumerate(sd.query_devices())if d["max_input_channels"] > 0]

print("\nAvailable microphones:")
for i, d in devices:
    print(f"{i}: {d['name']}")

device = input("\nChoose microphone ID (Enter for default): ")
device = int(device) if device.strip() else None

async def main():
    async for data in gateway.gatewayconnect(generateguildlist()):
        if data.get("t") == "READY":
            print("Gateway ready!")
            await gateway.joinvc(GUILD_ID, CHANNEL_ID)

        elif data.get("t") == "VOICE_SERVER_UPDATE":
            room = gateway.getroom()

            if room is None or not room.isconnected():
                raise RuntimeError("LiveKit connection failed!")

            source = rtc.AudioSource(SAMPLE_RATE, 1)
            track = rtc.LocalAudioTrack.create_audio_track("microphone", source)

            options = rtc.TrackPublishOptions()
            options.source = rtc.TrackSource.SOURCE_MICROPHONE

            await room.local_participant.publish_track(track, options)

            print("Connected! Transmitting microphone...")

            async def send_audio(indata, frames, time, status):
                audio = bytes(indata)

                frame = rtc.AudioFrame(data=audio,sample_rate=SAMPLE_RATE,num_channels=1,samples_per_channel=FRAME_SAMPLES)

                asyncio.run_coroutine_threadsafe(source.capture_frame(frame),loop)

            loop = asyncio.get_running_loop()

            with sd.RawInputStream(device=device,samplerate=SAMPLE_RATE,channels=1,dtype="int16",blocksize=FRAME_SAMPLES,callback=send_audio):
                await asyncio.Event().wait()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nStopping voice client...")