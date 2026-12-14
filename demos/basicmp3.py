
import asyncio
import os
import numpy as np
import imageio_ffmpeg

from dotenv import load_dotenv
from livekit import rtc
from sltfluxpy import *

load_dotenv()

doadvancedlogging(True)
config.setbottoken(os.getenv("BOTTOKEN"))

GUILD_ID = 1550942247631982592
CHANNEL_ID = 1550942247631982596

MP3_FILE = "song.mp3"
VOLUME = 1.0

SAMPLE_RATE = 48000
CHANNELS = 1
FRAME_SAMPLES = 480
FRAME_BYTES = FRAME_SAMPLES * CHANNELS * 2
FRAME_DURATION = FRAME_SAMPLES / SAMPLE_RATE


def find_audio_file():
    script_dir = os.path.dirname(os.path.abspath(__file__))

    paths = [
        os.path.join(script_dir, MP3_FILE),
        os.path.abspath(MP3_FILE)
    ]

    for path in paths:
        if os.path.isfile(path):
            return path

    raise FileNotFoundError(
        f"Could not find {MP3_FILE}!\n"
        f"Searched:\n" + "\n".join(paths)
    )


async def play_audio(source):
    audio_path = find_audio_file()

    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

    print("Audio file:", audio_path)
    print("Starting FFmpeg...")

    process = await asyncio.create_subprocess_exec(
        ffmpeg,
        "-hide_banner",
        "-loglevel", "error",
        "-nostdin",
        "-i", audio_path,
        "-map", "0:a:0",
        "-vn",
        "-f", "s16le",
        "-acodec", "pcm_s16le",
        "-ar", str(SAMPLE_RATE),
        "-ac", str(CHANNELS),
        "pipe:1",
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE
    )

    print("Playing MP3!")

    frames_sent = 0
    loop = asyncio.get_running_loop()
    next_frame = loop.time()

    try:
        while True:
            try:
                chunk = await process.stdout.readexactly(FRAME_BYTES)
            except asyncio.IncompleteReadError as e:
                chunk = e.partial

                if not chunk:
                    break

                chunk = chunk[:len(chunk) - (len(chunk) % 2)]

                if not chunk:
                    break

                chunk = chunk.ljust(FRAME_BYTES, b"\x00")

            samples = np.frombuffer(
                chunk,
                dtype=np.int16
            ).copy()

            samples = np.clip(
                samples.astype(np.float32) * VOLUME,
                -32768,
                32767
            ).astype(np.int16)

            frame = rtc.AudioFrame(
                data=samples.tobytes(),
                sample_rate=SAMPLE_RATE,
                num_channels=CHANNELS,
                samples_per_channel=FRAME_SAMPLES
            )

            await source.capture_frame(frame)

            frames_sent += 1

            next_frame += FRAME_DURATION
            delay = next_frame - loop.time()

            if delay > 0:
                await asyncio.sleep(delay)
            else:
                next_frame = loop.time()

            if frames_sent % 100 == 0:
                print(
                    f"Sent {frames_sent} frames "
                    f"({frames_sent * FRAME_DURATION:.1f}s)"
                )

        await process.wait()

        stderr = await process.stderr.read()

        if process.returncode != 0:
            raise RuntimeError(
                f"FFmpeg exited with code {process.returncode}:\n"
                f"{stderr.decode(errors='replace')}"
            )

        if frames_sent == 0:
            raise RuntimeError(
                "FFmpeg produced no audio frames!\n"
                + stderr.decode(errors="replace")
            )

        print("Decoded audio:", frames_sent * FRAME_DURATION, "seconds")
        print("Waiting for LiveKit playback...")

        await source.wait_for_playout()

        print("Finished playing!")

    finally:
        if process.returncode is None:
            process.kill()
            await process.wait()


async def main():
    room = None
    source = None

    try:
        find_audio_file()

        async for data in gateway.gatewayconnect(generateguildlist()):
            event = data.get("t")

            if event == "READY":
                await gateway.joinvc(GUILD_ID, CHANNEL_ID)

            elif event == "VOICE_SERVER_UPDATE":
                room = gateway.getroom()

                source = rtc.AudioSource(
                    SAMPLE_RATE,
                    CHANNELS,
                    queue_size_ms=1000
                )

                track = rtc.LocalAudioTrack.create_audio_track(
                    "microphone",
                    source
                )

                options = rtc.TrackPublishOptions()
                options.source = rtc.TrackSource.SOURCE_MICROPHONE

                await room.local_participant.publish_track(
                    track,
                    options
                )

                print("Connected to voice!")

                await play_audio(source)

                await gateway.leavevc(GUILD_ID)
                break

    finally:
        if source is not None:
            await source.aclose()

        if room is not None and room.isconnected():
            await room.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
