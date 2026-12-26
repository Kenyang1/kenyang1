"""Restyle the generated Pac-Man SVG without altering gameplay or contribution data."""
import re
import sys
from pathlib import Path
import xml.etree.ElementTree as ET

palette = {
    '#ffffff': '#100d0e',
    '#ebedf0': '#2a2118',
    '#9be9a8': '#8a5720',
    '#40c463': '#bf842c',
    '#30a14e': '#ffc35f',
    '#216e39': '#ffedb5',
    '#57606a': '#e3ba75',
    '#000000': '#2a1b0e',
    '#80808064': '#b37b3764',
}
pattern = re.compile('|'.join(map(re.escape, sorted(palette, key=len, reverse=True))) + r'(?![0-9a-fA-F])', re.I)
def recolor(source):
    raw = Path(source).read_text(encoding='utf-8')
    output = pattern.sub(lambda m: palette[m.group().lower()], raw)
    # Verify same XML structure and all SMIL timing attributes.
    before, after = ET.fromstring(raw), ET.fromstring(output)
    assert len(list(before.iter())) == len(list(after.iter()))
    for a,b in zip(before.iter(),after.iter()):
        assert a.tag == b.tag
        for key,value in a.attrib.items():
            if key not in ('fill','stroke','values','style'):
                assert b.attrib.get(key)==value, (a.tag,key)
    return output

if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path('dist/pacman-contribution-graph.svg')
    target = Path(sys.argv[2]) if len(sys.argv)>2 else path.with_name('pacman-contribution-graph-hologram.svg')
    target.write_text(recolor(path),encoding='utf-8')
