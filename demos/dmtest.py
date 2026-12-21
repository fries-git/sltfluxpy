import os
from dotenv import load_dotenv
from sltfluxpy import *

load_dotenv()

doadvancedlogging(True)
config.setbottoken(os.getenv("BOTTOKEN"))

print(guildinfo(1550942247631982592)["owner_id"])