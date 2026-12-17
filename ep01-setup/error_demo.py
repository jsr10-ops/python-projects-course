from pathlib import Path

folder = Path("messy")
for item in folder.iterdir():
    print(item.name)
