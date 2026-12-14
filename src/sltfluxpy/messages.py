import requests
from . import config

advancedlog = config.advanced_logging

def sendmessage(channel_id, content):
    token = config.token
    api = config.api
    authorization = config.authorization
    response = requests.post(f"{api}/channels/{channel_id}/messages", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"}, json={"content":content})
    return(response.json())

def editmessage(channel_id, message_id, content):
    token = config.token
    api = config.api
    authorization = config.authorization
    response = requests.patch(f"{api}/channels/{channel_id}/messages/{message_id}", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"}, json={"content":content})
    return(response.json())

def deletemessage(channel_id, message_id):
    token = config.token
    api = config.api
    authorization = config.authorization
    response = requests.delete(f"{api}/channels/{channel_id}/messages/{message_id}", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return("Message deleted.")

def getmessage(channel_id, message_id):
    token = config.token
    api = config.api
    authorization = config.authorization
    response = requests.get(f"{api}/channels/{channel_id}/messages/{message_id}", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response.json())

def react(channel_id, message_id, emoji):
    token = config.token
    api = config.api
    authorization = config.authorization
    response = requests.delete(f"{api}/channels/{channel_id}/messages/{message_id}/reactions/{emoji}/@me", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response)

def replytomessage(channel_id, content, message_id):
    token = config.token
    api = config.api
    authorization = config.authorization
    response = requests.post(f"{api}/channels/{channel_id}/messages", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"}, json={"content":content, "message_id":message_id})
    return(response.json())

def getmessages(channel_id, count):
    token = config.token
    api = config.api
    authorization = config.authorization
    response = requests.get(f"{api}/channels/{channel_id}/messages",headers={"Authorization": authorization,"Origin": "https://web.fluxer.app"},params={"limit": count})
    return response.json()

def getmessagesbeforeid(channel_id, count, before_id):
    token = config.token
    api = config.api
    authorization = config.authorization
    response = requests.get(f"{api}/channels/{channel_id}/messages",headers={"Authorization": authorization,"Origin": "https://web.fluxer.app"},params={"before": before_id, "limit": count})
    return response.json()

def embedsimple(title=None, description=None, color=None, footer=None):
    embed = {}

    if title is not None:
        embed["title"] = title

    if description is not None:
        embed["description"] = description

    if color is not None:
        embed["color"] = color

    if footer is not None:
        embed["footer"] = {
            "text": footer
        }

    return [embed]

def sendembed(channel_id, embed):
    token = config.token
    api = config.api
    authorization = config.authorization
    response = requests.post(f"{api}/channels/{channel_id}/messages", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"}, json={"embeds":embed})
    if advancedlog:
        print (response.json())
    return(response.json()) 