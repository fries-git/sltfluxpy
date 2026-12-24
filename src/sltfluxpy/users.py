import requests
from datetime import datetime, timedelta, timezone
import base64
from . import config
from .log import *

advancedlog = config.advanced_logging

def changestatus(status, expirehours):
    """Sets your status to (status) for (expirehours) hours."""
    authorization = config.authorization
    api = config.api
    expires_at = (datetime.now(timezone.utc) + timedelta(hours=expirehours)).isoformat(timespec="milliseconds").replace("+00:00", "Z")
    response = requests.patch(f"{api}/users/@me/settings",headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"},json={"custom_status": {"text": status,"expires_at": expires_at}},timeout=10)
    return(response.json())

def changedisplay(name):
    """Takes in a name and changes your display name, aka global name"""
    authorization = config.authorization
    api = config.api
    response = requests.patch(f"{api}/users/@me",headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"},json={"global_name": name},timeout=10)
    return(response.json())

def changebio(bio):
    """Takes the bio input and sets your name to it."""
    authorization = config.authorization
    api = config.api
    response = requests.patch(f"{api}/users/@me",headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"},json={"bio": bio},timeout=10)
    return(response.json())
        
def changeaccentcolor(hexcolor):
    """Takes a hex color input and changes your profile color to it."""
    authorization = config.authorization
    api = config.api
    color = int(hexcolor.replace("#", ""), 16)
    response = requests.patch(f"{api}/users/@me",headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"},json={"accent_color": color},timeout=10)
    return(response.json())

def changepronouns(pronouns):
    """Sets your pronouns to the inputted string."""
    authorization = config.authorization
    api = config.api
    response = requests.patch(f"{api}/users/@me",headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"},json={"pronouns": pronouns},timeout=10)
    return(response.json())

def getuser(id):
    """Gets user information from an id."""
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/users/{id}",headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"})
    return(response.json())

def getuserpfp(id):
    """Gets the link to a users' pfp from their id."""
    api = config.api
    authorization = config.authorization
    response = requests.get(f"{api}/users/{id}",headers={"Authorization": authorization, "Content-Type": "application/json","Origin": "https://web.fluxer.app"})
    response = response.json()
    success(response)
    response = response["avatar"]
    return(f"https://fluxerusercontent.com/avatars/{id}/{response}.png")

def changepfp(url):
    """Sets your pfp to an image url."""
    authorization = config.authorization
    api = config.api
    try:
        image = requests.get(url)
        image.raise_for_status()
    except:
        return("Image Fetch Error")

    mimetype = image.headers.get("Content-Type", "").split(";")[0]
    if not mimetype.startswith("image/"):
        return("URL did not return an image")

    image_data = base64.b64encode(image.content).decode("utf-8")
    response = requests.patch(f"{api}/users/@me",headers={"Authorization": authorization,"Content-Type": "application/json"},json={"avatar": f"data:{mimetype};base64,{image_data}"})

    return response

def getnote(userid):
    """Gets the note for a given user id."""
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/users/@me/notes/{userid}",headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"})
    return(response.json())

def setnote(userid, content):
    """Sets the note for a given user id."""
    authorization = config.authorization
    api = config.api
    response = requests.put(f"{api}/users/@me/notes/{userid}",json={"note":content},headers={"Authorization": authorization,"Content-Type": "application/json","Origin": "https://web.fluxer.app"})
    return(True)

def getcurrentuser():
    """Gets the data about the current user."""
    authorization = config.authorization
    api = config.api
    response = requests.get(f"{api}/users/@me",headers={"Authorization": authorization, "Content-Type": "application/json","Origin": "https://web.fluxer.app"})
    return(response.json())

def getcurrentusername():
    """Gets the username of the current user."""
    return(getcurrentuser()["username"])