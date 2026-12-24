import asyncio
from websockets.asyncio.client import connect
import json
import sltfluxpy.log as log
from . import config
from livekit import rtc

advancedlog = config.advanced_logging
websocket = None

async def gatewayconnect(subscriptions):
    """Must pass in generateguildlist() into this function."""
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


                
                yield message
                queue.task_done()

        finally:
            websocket = None
            heartbeat_task.cancel()
            receiver_task.cancel()

async def lazyrequest(websocket, message):
    await websocket.send(json.dumps(message))

async def discordgatewayconnect(intents=513):
    """Usually recommended you pass in the string 'all' into this function. Otherwise you can do intents via numbers (google it) like: int | int | int..."""
    if intents == "all":
        intents = 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 | 2048 | 4096 | 8192 | 16384 | 32768 | 65536 | 1048576 | 2097152 | 16777216 | 33554432
    if intents == "user":
        intents = None
    token = config.token
    gatewayapi = "wss://gateway.discord.gg/?v=10&encoding=json"

    async with connect(gatewayapi, max_size=10 * 1024 * 1024) as discord_ws:
        log.success("Connected to Discord gateway!")

        queue = asyncio.Queue()
        sequence = None
        heartbeat_task = None

        async def receiver():
            async for message in discord_ws:
                await queue.put(json.loads(message))

        async def heartbeat(interval):
            await asyncio.sleep(interval / 1000)
            while True:
                await discord_ws.send(json.dumps({"op": 1,"d": sequence}))
                await asyncio.sleep(interval / 1000)

        receiver_task = asyncio.create_task(receiver())

        try:
            identified = False

            while True:
                message = await queue.get()

                op = message.get("op")
                event = message.get("t")

                if message.get("s") is not None:
                    sequence = message["s"]

                if op == 10 and not identified:
                    interval = message["d"]["heartbeat_interval"]

                    heartbeat_task = asyncio.create_task(heartbeat(interval))
                    if intents:
                        authobj = {"op": 2,"d": {"token": token,"intents": intents,"properties": {"os": "Linux","browser": "sltfluxpy","device": "desktop"}}}
                    else:
                        authobj = {"op": 2,"d": {"token": token,"properties": {"os": "Linux","browser": "Firefox","device": "desktop"}}}

                    await discord_ws.send(json.dumps(authobj))
                    identified = True

                elif op == 1:await discord_ws.send(json.dumps({"op": 1,"d": sequence}))

                elif event == "READY":
                    log.success("Discord gateway ready!")

                yield message
                queue.task_done()

        finally:
            if heartbeat_task:
                heartbeat_task.cancel()

            receiver_task.cancel()

# Sound removed while discord compatability added.