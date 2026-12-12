import requests
from datetime import datetime, timedelta, timezone
import base64
from . import config
from .log import *

advancedlog = config.advanced_logging

def makewebhook(channel_id, name):
    authorization = config.authorization
    token = config.token
    api = config.api
    response = requests.post(f"{api}/channels/{channel_id}/webhooks",headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"},json={"name": name})
    return(response.json())

def listchannelwebhooks(channel_id):
    token = config.token
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/channels/{channel_id}/webhooks",headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"})
    return(response.json())

def posttowebhook(channel_id, name):
    token = config.token
    authorization = config.authorization
    api = config.api
    response = requests.post(f"{api}/channels/{channel_id}/webhooks",headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"},json={"name": name})
    return(response.json())