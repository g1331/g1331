"""Style the generated SVGs without changing their statistics or language colors."""
from pathlib import Path
from xml.etree import ElementTree

palette = """
      .header { fill: #2e417b; font-size: 17px }
      .stat, .lang-name { fill: #34405b }
      .lang-name { font-size: 12px }
      .icon, .rank-text { fill: #b1394b }
      .rank-circle, .rank-circle-rim { stroke: #cb4454 }
      @media (prefers-color-scheme: dark) {
        .header { fill: #a5bbff }
        .stat, .lang-name { fill: #d4dcf1 }
        .icon, .rank-text { fill: #ff898b }
        .rank-circle, .rank-circle-rim { stroke: #ff898b }
      }
    """

for path in (Path("profile/sky/activity.svg"), Path("profile/sky/languages.svg")):
    svg = path.read_text(encoding="utf-8")
    if svg.count("</style>") != 1:
        raise ValueError(f"Unexpected stylesheet in {path}")
    if palette not in svg:
        prefix, suffix = svg.split("</style>")
        svg = prefix.rstrip() + palette + "</style>" + suffix
    ElementTree.fromstring(svg)
    path.write_text(svg, encoding="utf-8")
