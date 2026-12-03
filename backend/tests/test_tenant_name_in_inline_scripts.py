"""A tenant's name is placed inside inline scripts on its public pages.

`json.dumps` does not escape `<`, so the name has to go through
`script_json`, which keeps the same JavaScript value while making sure
nothing in it can end the surrounding <script> block.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

BACKEND_ROOT = Path(__file__).resolve().parents[1]
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from studiosaas.workspaces import ensure_tenant_workspace, script_json  # noqa: E402

PROJECT_ROOT = BACKEND_ROOT.parent

NAMES = [
    "Let's Paint Studio",
    "画室 & 琴行 <Studio>",
    "a</script>b",
    "line break here",
]


@pytest.mark.parametrize("name", NAMES)
def test_script_json_keeps_the_value_and_cannot_close_a_script(name):
    encoded = script_json(name)
    assert json.loads(encoded) == name
    for unsafe in ("<", ">", "&", " ", " "):
        assert unsafe not in encoded


def test_every_public_page_puts_the_name_through_script_json(tmp_path):
    """Render the real templates with a name full of markup characters."""

    root = tmp_path / "app"
    (root / "tenants").mkdir(parents=True)
    (root / "tenant-template").symlink_to(PROJECT_ROOT / "tenant-template")
    name = "Studio</script><b>&"
    ensure_tenant_workspace(str(root), "name-check", name)
    pages = sorted((root / "tenants" / "name-check").glob("*.html"))
    assert pages, "no pages were rendered"
    carrying = 0
    for page in pages:
        text = page.read_text(encoding="utf-8")
        for line in text.splitlines():
            if "const TENANT_NAME =" in line:
                carrying += 1
                value = line.split("=", 1)[1].strip().rstrip(";")
                assert json.loads(value) == name
                assert "</" not in value
    assert carrying >= 3, f"expected the name in at least three inline scripts, found {carrying}"
