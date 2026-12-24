import requests
import altcha as al
import base64
import json
from . import config
import time

advancedlogging = config.advanced_logging

def login(email, password):
    """(absolute shit dont use) Tries to get token from email + password."""
    try:
        api = config.api
        js = {"email": email,"password": password}
        response = requests.post(f"{api}/auth/login", headers={"Content-Type": "application/json", "Origin": "https://web.fluxer.app"}, json=js)
        resp = response.json()
        if advancedlogging:
            print(resp)
        resp = resp["altcha_challenge"]
        
        challenge = al.Challenge.from_dict(resp)
        if advancedlogging:
            print(challenge)
        solve = al.solve_challenge(challenge)

        token = base64.b64encode(json.dumps({"challenge": resp,"solution": {"counter": solve.counter,"derivedKey": solve.derived_key,"time": solve.time}}).encode()).decode()

        time.sleep(1)

        response = requests.post(f"{api}/auth/login", headers={"Content-Type": "application/json", "Origin": "https://web.fluxer.app", "X-Captcha-Token": token}, json=js)
        try:
            print(f"Token: {response.json()["token"]}")
            config.settoken(response.json()["token"])
            return (response.json())
        except Exception as e:
            if advancedlogging:
                print(str(e))
    except Exception as e:
        if advancedlogging:
            print(str(e))

def logoutmanual(token):
    """Invalidates a token."""
    api = config.api
    response = requests.post(f"{api}/auth/logout", headers={"Authorization": token, "Content-Type": "application/json", "Origin": "https://web.fluxer.app"})
    return(True)

def logout():
    """Invalidates current token."""
    authorization = config.authorization
    api = config.api
    response = requests.post(f"{api}/auth/logout", headers={"Authorization": authorization, "Content-Type": "application/json", "Origin": "https://web.fluxer.app"})
    return(True)