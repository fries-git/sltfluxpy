import requests
from . import config

advancedlog = config.advanced_logging

def getemojidata(emoji_id):
    authorization = config.authorization
    token = config.token
    api = config.api
    response = requests.get(f"{api}/emojis/{emoji_id}/metadata", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})    
    return(response.json())

def getchanneldata(channel_id):
    authorization = config.authorization
    token = config.token
    api = config.api
    response = requests.get(f"{api}/channels/{channel_id}", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response.json())

def getguildchannels(guild_id):
    authorization = config.authorization
    token = config.token
    api = config.api
    response = requests.get(f"{api}/guilds/{guild_id}/channels", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(sorted(response.json(), key=lambda channel: channel["position"]))

def getguilds():
    authorization = config.authorization
    token = config.token
    api = config.api
    response = requests.get(f"{api}/users/@me/guilds", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response.json())

def generateguildlist():
    token = config.token
    api = config.api
    return {
        "op": 14,
        "d": {
            "subscriptions": {
                "0": {
                    "active": True,
                    "sync": True,
                    "typing": False
                },
                **{
                    str(guild["id"]): {
                        "active": True,
                        "sync": True,
                        "typing": False
                    }
                    for guild in getguilds()
                }
            }
        }
    }

def getgateway():
    authorization = config.authorization
    token = config.token
    api = config.api
    response = requests.get(f"{api}/gateway/bot",headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"})
    return (response.json())