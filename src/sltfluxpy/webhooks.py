import requests
from datetime import datetime, timedelta, timezone
import base64
from . import config
from .log import *

advancedlog = config.advanced_logging

def makewebhook(channel_id, name):
    """Creates a webhook in the channel id specified with the name specified."""
    authorization = config.authorization
    api = config.api
    response = requests.post(f"{api}/channels/{channel_id}/webhooks",headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"},json={"name": name})
    return(response.json())

def listchannelwebhooks(channel_id):
    """Takes channel id, lists all webhooks in the channel."""
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/channels/{channel_id}/webhooks",headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"})
    return(response.json())

def posttowebhook(webhookid, webhooktoken, username, content):
    """Posts to a webhook."""
    api = config.api
    requests.post(f"{api}/webhooks/{webhookid}/{webhooktoken}",headers={"Content-Type": "application/json"},json={"username": username, "content": content})
    return(True) 