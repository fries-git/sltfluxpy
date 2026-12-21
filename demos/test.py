
import os
import asyncio
from dotenv import load_dotenv
from sltfluxpy import *

load_dotenv()

doadvancedlogging(True)
config.settoken(os.getenv("DISCORDTOKEN"))

discordapi()
channel_id = 1573862911355650083

async def connect():
    async for data in gateway.discordgatewayconnect(intents="user"):
        event = data.get("t")
        payload = data.get("d")

        if event == "MESSAGE_CREATE":
            print(f"{payload['author']['username']} - {payload['content']}")

asyncio.run(connect())