from sltfluxpy import *
import os
from dotenv import load_dotenv
import expletives as ex

load_dotenv()

doadvancedlogging(True)
config.setbottoken(os.getenv("BOTTOKEN"))
logchannel = os.getenv("LOG")

async def connect():
    async for data in gateway.gatewayconnect(generateguildlist()):
        event = data.get("t")
        payload = data.get("d")

        if event == "MESSAGE_DELETE":
            try:
                content = payload["content"]
                if content == None:
                    content = "Image attached was not saved."
                
                if ex.find_expletives(content):
                    channel_id = payload["channel_id"]
                    author_id = payload["author_id"]
                    sendmessage(logchannel, f"Message Deleted: {author_id} - {content}\nIn <#{channel_id}>")

            except Exception:
                print("error")

if __name__ == "__main__":
    asyncio.run(connect())