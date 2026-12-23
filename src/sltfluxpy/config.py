token = None
global api
api = "https://fluxer.com/api/v1"
global gatewayapi
gatewayapi = "wss://gateway.fluxer.app?v=1&encoding=json"
advanced_logging = False
bot = False
authorization = token

from .log import *
from .instance import wellknown

def discordapi():
    global api
    global gatewayapi
    api = "https://discord.com/api/v9"
    gatewayapi = "wss://gateway.discord.gg/?v=10&encoding=json"

def fluxerapi():
    global api
    global gatewayapi
    api = "https://fluxer.com/api/v1"
    gatewayapi = "wss://gateway.fluxer.app?v=1&encoding=json"

def automaticapi(instanceurl):
    data = wellknown(instanceurl)
    endpoints = data["endpoints"]
    global api, gatewayapi

    api = f"{endpoints['api_public']}/v1"
    gatewayapi = f"{endpoints["gateway"]}?v=1&encoding=json"

    if advanced_logging:
        success(f"API found as: {api}")
        success(f"Gateway found as: {gatewayapi}")

def settoken(tokenin):
    global token
    global authorization
    token = tokenin
    authorization = token

def setbottoken(tokenin):
    global token
    global bot
    global authorization
    bot = True
    token = tokenin
    authorization = f"Bot {token}"

def setapi(apiin):
    global api
    api = apiin

def setgateway(apiin):
    global gatewayapi
    gatewayapi = apiin

def doadvancedlogging(boolean):
    """Warning: Generally an unsafe function meant only for debugging. If you do not know what you are doing, DO NOT USE! It can "leak" passwords, captcha tokens, etc. directly to the console."""
    if isinstance(boolean, bool):
        global advanced_logging
        advanced_logging = boolean
        if boolean:
            success("Advanced Debug Mode Activated")
        if not boolean:
            error("Advanced Debug Mode Deactivated")
    else:
        return("Non-boolean passed")