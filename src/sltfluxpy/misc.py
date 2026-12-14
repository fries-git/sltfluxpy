from rich.console import Console
from rich.markdown import Markdown
from pathlib import Path
import sounddevice as sd

def github():
    print("><> Come support and fork the project at: https://github.com/fries-git/sltfluxpy <><")

def printmd(file):
    console = Console()
    filepath = Path(__file__).parent / file

    with open(filepath, encoding="utf-8") as readme:
        markdown = Markdown(readme.read())

    console.print(markdown)

def who():
    printmd("who.md")

def why():
    printmd("why.md")

def listmics():
    return [(i, device["name"]) for i, device in enumerate(sd.query_devices())if device["max_input_channels"] > 0]