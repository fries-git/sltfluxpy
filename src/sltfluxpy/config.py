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
    """Automatically sets proper API's for Discord. Discord only works fully with bots right now, gateway is yet to work for selfbotting. Which is something you totally shouldn't do *wink wink*."""
    global api
    global gatewayapi
    api = "https://discord.com/api/v9"
    gatewayapi = "wss://gateway.discord.gg/?v=10&encoding=json"

def fluxerapi():
    """Automatically sets proper API's for Fluxer."""
    global api
    global gatewayapi
    api = "https://fluxer.com/api/v1"
    gatewayapi = "wss://gateway.fluxer.app?v=1&encoding=json"

def automaticapi(instanceurl):
    """Automatically sets proper API's for a custom instance."""
    data = wellknown(instanceurl)
    endpoints = data["endpoints"]
    global api, gatewayapi

    api = f"{endpoints['api_public']}/v1"
    gatewayapi = f"{endpoints["gateway"]}?v=1&encoding=json"

    if advanced_logging:
        success(f"API found as: {api}")
        success(f"Gateway found as: {gatewayapi}")

def settoken(tokenin):
    """Used for setting the program to run as a user and setting token."""
    global token
    global authorization
    token = tokenin
    authorization = token

def setbottoken(tokenin):
    """Used for setting the program to run as a bot and setting token."""
    global token
    global bot
    global authorization
    bot = True
    token = tokenin
    authorization = f"Bot {token}"

def setapi(apiin):
    """Used for manually setting the rest API. I don't see a reason to use it but could be used for having a different gateway than rest api for a bot that reads from one instance sends to another?"""
    global api
    api = apiin

def setgateway(apiin):
    """Used for manually setting the gateway API. I don't see a reason to use it but could be used for having a different gateway than rest api for a bot that reads from one instance sends to another?"""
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