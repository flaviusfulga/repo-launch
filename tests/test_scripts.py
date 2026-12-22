import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "skills" / "repo-launch" / "scripts"
sys.path.insert(0, str(ROOT))

import prefill_url  # noqa: E402
import social_preview  # noqa: E402


def test_prefill_url_round_trips(tmp_path):
    content = "name: ci\non: [push]\njobs:\n  t:\n    run: echo ${{ matrix.x }} & done\n"
    url = prefill_url.build("me", "repo", ".github/workflows/ci.yml", content)
    q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    assert q["filename"] == [".github/workflows/ci.yml"]
    assert q["value"] == [content]
    assert url.startswith("https://github.com/me/repo/new/main?")


def test_prefill_url_rejects_huge_files(tmp_path, capsys):
    f = tmp_path / "big.txt"
    f.write_text("x" * 20000)
    assert prefill_url.main(["me", "repo", "big.txt", "--source", str(f)]) == 1


def test_social_preview_size(tmp_path):
    out = tmp_path / "p.png"
    social_preview.main(["--name", "demo", "--tagline", "Hello", "--line", "$ demo run",
                         "--line", "+ok", "--line", "!bad", "--out", str(out)])
    from PIL import Image
    assert Image.open(out).size == (1280, 640)
