"""Clamp each font's head.yMin/yMax to its hhea ascent/descent.

Kodi sizes a font's glyph cell, and places the baseline of top-aligned text,
from max(bbox, ascender) (GUIFontTTF::Load). Source Han Sans ships two
vertical-writing glyphs that stretch head.yMax/yMin to 1809/-1049, which
makes the cell about twice as tall as Noto Sans and draws text about 0.7em
too low, so it overlaps whatever sits below it. Clamping to the hhea line
box (1160/-288) brings the cell back in line with Noto. Only `head` changes.

Usage: python3 tools/fix_font_bbox.py fonts/SourceHanSansJP-*.ttf
Needs fontTools (pip install fonttools).
"""
import os
import sys

from fontTools.ttLib import TTFont

for path in sys.argv[1:]:
    font = TTFont(path, lazy=True, recalcBBoxes=False, recalcTimestamp=False)
    head, hhea = font["head"], font["hhea"]
    old = (head.yMin, head.yMax)
    head.yMin, head.yMax = hhea.descent, hhea.ascent
    font.save(path + ".tmp")  # lazy fonts can't overwrite themselves
    font.close()
    os.replace(path + ".tmp", path)
    print(f"{path}: yMin/yMax {old} -> {(head.yMin, head.yMax)}")
