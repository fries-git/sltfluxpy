import os
from dotenv import load_dotenv
from sltfluxpy import *

load_dotenv()

doadvancedlogging(True)
config.setbottoken(os.getenv("DISCORDBOT"))

discordapi()
channel_id = 1573862911355650083

if not listchannelwebhooks(channel_id):
    print("Made webhook!")
    makewebhook(channel_id, "test")

webhook = listchannelwebhooks(channel_id)[0]
print(posttowebhook(webhook["id"], webhook["token"], "fries", "hello!"))