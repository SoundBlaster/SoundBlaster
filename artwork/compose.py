"""Run python3 artwork/compose.py after editing wave.svg. Use --check to verify the four outputs."""

import argparse
from pathlib import Path
from textwrap import indent
from xml.etree import ElementTree as ET


ARTWORK = Path(__file__).resolve().parent
ASSETS = ARTWORK.parent / "assets"
PANELS = ("name", "specgraph", "specpm", "hypercode")
START = "  <!-- Begin wave from artwork/wave.svg -->"
END = "  <!-- End wave -->"


def compose():
    # Keep the outlined text and icon paths byte-for-byte intact.
    source = (ARTWORK / "wave.svg").read_text()
    canvas = ET.fromstring(source)
    layer = source[source.index('  <g id="wave"'):source.rindex("</g>") + 4]
    changes = {}
    x = 0
    for name in PANELS:
        path = ASSETS / f"{name}.svg"
        original = path.read_text()
        panel = ET.fromstring(original)
        if panel.get("height") != canvas.get("height"):
            raise ValueError(f"Height mismatch in {path}")
        if original.count(START) != 1 or original.count(END) != 1:
            raise ValueError(f"Expected one wave layer in {path}")
        before, rest = original.split(START)
        _, after = rest.split(END)
        # Each SVG viewport clips the same full-width drawing at its own offset.
        window = f'<g transform="translate({-x} 0)">\n{indent(layer, "  ")}\n  </g>'
        rendered = f"{before}{START}\n  {window}\n{END}{after}"
        ET.fromstring(rendered)
        if original != rendered:
            changes[path] = rendered
        x += int(panel.attrib["width"])
    if x != int(canvas.attrib["width"]):
        raise ValueError("Panel widths must add up to the wave canvas width")
    return changes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Report stale panels without updating files")
    args = parser.parse_args()
    changes = compose()
    if args.check and changes:
        parser.error("Regenerate " + ", ".join(p.name for p in changes))
    for path, content in changes.items():
        path.write_text(content)
        print(f"Updated {path.name}")
