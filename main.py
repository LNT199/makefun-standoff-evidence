"""Export a wordless western standoff on a living-room rug.

A lone sock confronts a robot vacuum as evidence spills from the
vacuum's popped dust compartment.
"""

from pathlib import Path
from shutil import copyfile

try:
    source = Path(__file__).resolve().with_name("entry.jpg")
    destination = Path("/output/entry.png")
    destination.parent.mkdir(exist_ok=True)
    copyfile(source, destination)
except OSError as error:
    print(f"Copy failed: {error}")
else:
    print("Entry copied.")
