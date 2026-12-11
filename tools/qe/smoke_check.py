#!/usr/bin/env python3
"""Deterministic smoke QE for the current browser prototype.

This is intentionally a fast structural/syntax gate, not a substitute for
browser gameplay or visual review.
"""
from __future__ import annotations

import collections
import pathlib
import subprocess
import sys
import tempfile
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parents[1]
HTML_FILE = ROOT / "index.html"

class GameHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.canvases = []
        self.data_keys = set()
        self.inline_scripts = []
        self._script_depth = 0
        self._script_parts = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "canvas":
            self.canvases.append(attrs)
        if "data-key" in attrs:
            self.data_keys.add(attrs["data-key"])
        if tag == "script" and not attrs.get("src"):
            self._script_depth += 1
            self._script_parts = []

    def handle_endtag(self, tag):
        if tag == "script" and self._script_depth:
            self._script_depth -= 1
            self.inline_scripts.append("".join(self._script_parts))
            self._script_parts = []

    def handle_data(self, data):
        if self._script_depth:
            self._script_parts.append(data)

def check(condition, label, failures):
    print(("PASS" if condition else "FAIL") + "  " + label)
    if not condition:
        failures.append(label)

def main():
    failures = []
    check(HTML_FILE.is_file(), "index.html exists", failures)
    if not HTML_FILE.is_file():
        return 1
    source = HTML_FILE.read_text(encoding="utf-8")
    parser = GameHTMLParser()
    parser.feed(source)
    parser.close()

    counts = collections.Counter(parser.ids)
    duplicates = sorted(k for k, v in counts.items() if v > 1)
    check(not duplicates, "HTML element IDs are unique" + (f": {duplicates}" if duplicates else ""), failures)

    required_ids = {"game", "hp", "score", "stage", "atomic", "combo", "restart", "inputStatus"}
    missing_ids = sorted(required_ids - set(parser.ids))
    check(not missing_ids, "required game/HUD/control elements exist" + (f": {missing_ids}" if missing_ids else ""), failures)

    game_canvas = [c for c in parser.canvases if c.get("id") == "game"]
    canvas_ok = len(game_canvas) == 1 and game_canvas[0].get("width") == "960" and game_canvas[0].get("height") == "540"
    check(canvas_ok, "single 960x540 game canvas exists", failures)

    required_keys = {"a", "d", "w", "s", "j", "k", "e", "f"}
    missing_keys = sorted(required_keys - parser.data_keys)
    check(not missing_keys, "keyboard/touch action bindings exist" + (f": {missing_keys}" if missing_keys else ""), failures)

    scripts = [s for s in parser.inline_scripts if s.strip()]
    check(bool(scripts), "inline game JavaScript exists", failures)
    node = subprocess.run(["node", "--version"], capture_output=True, text=True)
    check(node.returncode == 0, "Node.js available for JavaScript syntax validation", failures)
    if node.returncode == 0:
        for i, js in enumerate(scripts, 1):
            with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as tmp:
                tmp.write(js)
                tmp.flush()
                result = subprocess.run(["node", "--check", tmp.name], capture_output=True, text=True)
            check(result.returncode == 0, f"inline JavaScript block {i} parses" + (f": {result.stderr.strip()}" if result.returncode else ""), failures)

    print(f"\nQE summary: {len(failures)} failure(s)")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
