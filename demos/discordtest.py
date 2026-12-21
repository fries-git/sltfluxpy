from sltfluxpy import *
import asyncio
from dotenv import load_dotenv
import os

load_dotenv()

config.setbottoken(os.getenv("DISCORDBOT"))
discordapi()

async def main():
    async for event in discordgatewayconnect(intents=513):
        print(event)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nStopping voice client...")