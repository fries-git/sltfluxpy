import requests
from . import config

advancedlog = config.advanced_logging

def getemojidata(emoji_id):
    """Gets all the data about an emoji from it's id."""
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/emojis/{emoji_id}/metadata", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})    
    return(response.json())

def getchanneldata(channel_id):
    """Gets all the data about a channel from it's id."""
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/channels/{channel_id}", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response.json())

def getguildchannels(guild_id):
    """Gets all the channels in a guild from guild ID, sorted by position."""
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/guilds/{guild_id}/channels", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(sorted(response.json(), key=lambda channel: channel["position"]))

def getguilds():
    """Gets all the guilds a user is in. (Sorted alphabetically)"""
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/users/@me/guilds", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response.json())

def generateguildlist():
    """Used in the gateway function. Put in the input of gatewayconnect()"""
    return {"op": 14, "d": {"subscriptions": {"0": {"active": True, "sync": True, "typing": False}, **{str(guild["id"]): {"active": True, "sync": True, "typing": False} for guild in getguilds()}}}}

def getgateway():
    """Erm um uh *gulp* i dont remember i think it returns gateway information"""
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/gateway/bot",headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"})
    return (response.json())