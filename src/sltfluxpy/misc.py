from rich.console import Console
from rich.markdown import Markdown
from pathlib import Path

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