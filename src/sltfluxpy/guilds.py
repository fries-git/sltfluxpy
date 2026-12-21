import requests
from . import config
from datetime import datetime, timedelta, timezone

def guilduser(guild_id, user_id):
    token = config.token
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/guilds/{guild_id}/members/{user_id}", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response.json())

def timeoutmember(guild_id, user_id, hours, reason):
    token = config.token
    api = config.api
    authorization = config.authorization
    timestamp = (datetime.now(timezone.utc) + timedelta(hours=hours)).isoformat().replace("+00:00", "Z")
    js = {"communication_disabled_until": timestamp,"timeout_reason": reason}
    response = requests.patch(f"{api}/guilds/{guild_id}/members/{user_id}", json=js, headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response.json())

def permabanmember(guild_id, user_id, reason):
    token = config.token
    api = config.api
    authorization = config.authorization
    js = {"reason": reason}
    response = requests.put(f"{api}/guilds/{guild_id}/bans/{user_id}", json=js, headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response.json())

def guildinfo(guild_id):
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/guilds/{guild_id}", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response.json())

def guildname(guild_id):
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/guilds/{guild_id}", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(str(response.json()["name"]))

def guildownerid(guild_id):
    return(guildinfo(guild_id)["owner_id"])