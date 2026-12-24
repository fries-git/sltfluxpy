import requests

def wellknown(api):
    """Returns all the instance api endpoints."""
    response = requests.get(f"{api}/.well-known/fluxer")
    return response.json()

def status():
    """Returns the status of the main official instance."""
    response = requests.get("https://fluxerstatus.com/v3/summary.json")
    return response.json()