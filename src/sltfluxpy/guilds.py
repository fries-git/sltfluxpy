import requests
from . import config
from datetime import datetime, timedelta, timezone

def guilduser(guild_id, user_id):
    """Takes a guild id, and a user id, and returns all the user's data from that guild."""
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/guilds/{guild_id}/members/{user_id}", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response.json())

def timeoutmember(guild_id, user_id, hours, reason):
    """Takes a guild id, user id, hours as int, and reason, and times out a member for that long."""
    api = config.api
    authorization = config.authorization
    timestamp = (datetime.now(timezone.utc) + timedelta(hours=hours)).isoformat().replace("+00:00", "Z")
    js = {"communication_disabled_until": timestamp,"timeout_reason": reason}
    response = requests.patch(f"{api}/guilds/{guild_id}/members/{user_id}", json=js, headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response.json())

def permabanmember(guild_id, user_id, reason):
    """Takes a guild id, user id, and reason, and permabans the member."""
    api = config.api
    authorization = config.authorization
    js = {"reason": reason}
    response = requests.put(f"{api}/guilds/{guild_id}/bans/{user_id}", json=js, headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response.json())

def guildinfo(guild_id):
    """Takes a guild id and returns the guild info."""
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/guilds/{guild_id}", headers={"Authorization": authorization,"Content-Type": "application/json", "Origin":"https://web.fluxer.app"})
    return(response.json())

def guildname(guild_id):
    """Takes a guild id and returns the guilds name. A simpler way to get name than guildinfo."""
    return(guildinfo(guild_id)["name"])

def guildownerid(guild_id):
    """Takes a guild id and returns the guild owner's id. A simpler way to get the guild owner id than guildinfo."""
    return(guildinfo(guild_id)["owner_id"])