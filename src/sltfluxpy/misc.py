from rich.console import Console
from rich.markdown import Markdown
from pathlib import Path
import sounddevice as sd

def github():
    """Prints a little github message."""
    print("><> Come support and fork the project at: https://github.com/fries-git/sltfluxpy <><")

def printmd(file):
    """Prints a markdown file, largely a test."""
    console = Console()
    filepath = Path(__file__).parent / file

    with open(filepath, encoding="utf-8") as readme:
        markdown = Markdown(readme.read())

    console.print(markdown)

def who():
    """Who (what when where why how)"""
    printmd("who.md")

def why():
    """Why (what when where who how)"""
    printmd("why.md")

def listmics():
    """Fuck you fries why is this still here."""
    return [(i, device["name"]) for i, device in enumerate(sd.query_devices())if device["max_input_channels"] > 0]