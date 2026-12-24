import requests
from . import config

from urllib.parse import quote
advancedlog = config.advanced_logging

def sendmessage(channel_id, content):
    """Takes channel id and content, sends content to the channel."""
    api = config.api
    authorization = config.authorization
    response = requests.post(f"{api}/channels/{channel_id}/messages", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"}, json={"content":content})
    return(response.json())

def editmessage(channel_id, message_id, content):
    """Takes a channel id, message id, and content string, and edits the message into the content string."""
    api = config.api
    authorization = config.authorization
    response = requests.patch(f"{api}/channels/{channel_id}/messages/{message_id}", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"}, json={"content":content})
    return(response.json())

def deletemessage(channel_id, message_id):
    """Takes a channel id and message id and deletes the message."""
    api = config.api
    authorization = config.authorization
    response = requests.delete(f"{api}/channels/{channel_id}/messages/{message_id}", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(True)

def getmessage(channel_id, message_id):
    """Takes channel id and message id and returns the message object."""
    api = config.api
    authorization = config.authorization
    response = requests.get(f"{api}/channels/{channel_id}/messages/{message_id}", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response.json())

def startdmverbose(userid):
    """Returns the full object."""
    api = config.api
    authorization = config.authorization
    response = requests.post(f"{api}/users/@me/channels", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"}, json={"recipient_id": userid})
    return(response.json())

def startdm(userid):
    """Returns just the new channel id."""
    api = config.api
    authorization = config.authorization
    response = requests.post(f"{api}/users/@me/channels", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"}, json={"recipient_id": userid})
    return(response.json()["id"])

def react(channel_id, message_id, emoji):
    """Takes an emoji and reacts to it. (simply the character which on windows you can get by WIN + .)"""
    api = config.api
    authorization = config.authorization
    emoji = quote(emoji, safe="")
    response = requests.put(f"{api}/channels/{channel_id}/messages/{message_id}/reactions/{emoji}/@me", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response)

def unreact(channel_id, message_id, emoji):
    """Takes an emoji and removes an existing reaction with it. (simply the character which on windows you can get by WIN + .)"""
    api = config.api
    authorization = config.authorization
    emoji = quote(emoji, safe="")
    response = requests.delete(f"{api}/channels/{channel_id}/messages/{message_id}/reactions/{emoji}/@me", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response)

def replytomessage(channel_id, content, message_id):
    """Replies to a message"""
    api = config.api
    authorization = config.authorization
    response = requests.post(f"{api}/channels/{channel_id}/messages", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"}, json={"content":content, "message_reference": {"message_id": message_id}})
    return(response.json())

def getmessages(channel_id, count):
    """Gets n messages from a channel with full data."""
    api = config.api
    authorization = config.authorization
    response = requests.get(f"{api}/channels/{channel_id}/messages",headers={"Authorization": authorization,"Origin": "https://web.fluxer.app"},params={"limit": count})
    return response.json()

def getmessagesbeforeid(channel_id, count, before_id):
    """Returns n messages before specified ID in order as an array with full data."""
    api = config.api
    authorization = config.authorization
    response = requests.get(f"{api}/channels/{channel_id}/messages",headers={"Authorization": authorization,"Origin": "https://web.fluxer.app"},params={"before": before_id, "limit": count})
    return response.json()

def embedsimple(title=None, description=None, color=None, footer=None):
    """Generates an embed for the sendembed function."""
    embed = {}

    if title is not None:
        embed["title"] = title

    if description is not None:
        embed["description"] = description

    if color is not None:
        embed["color"] = color

    if footer is not None:
        embed["footer"] = {"text": footer}
        
    return [embed]

def sendembed(channel_id, embed):
    """Takes embedsimple() and sends it to the specified channel."""
    api = config.api
    authorization = config.authorization
    response = requests.post(f"{api}/channels/{channel_id}/messages", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"}, json={"embeds":embed})
    if advancedlog:
        print (response.json())
    return(response.json())

def forwardmessage(tochannelid, fromguildid, fromchannelid, messageid):
    """Takes tochannelid, fromguildid, fromchannelid, messageid, and forwards the message from fromguildid, from fromchannelid, with the id of messageid, and forwards it to tochannelid."""
    api = config.api
    authorization = config.authorization
    msg = {"message_reference": {"message_id": str(messageid),"channel_id": str(fromchannelid),"guild_id": str(fromguildid),"type": 1}}
    response = requests.post(f"{api}/channels/{tochannelid}/messages", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"}, json=msg)
    if advancedlog:
        print (response.json())
    return(response.json())