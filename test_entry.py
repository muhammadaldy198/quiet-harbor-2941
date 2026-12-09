import subprocess
import sys
from pathlib import Path

import main

LINE = "Sorry I'm late - my calendar stamped 9:41 as attended."


def test_line_meets_gate():
    assert main.LINE == LINE
    assert 1 <= len(LINE) <= 140
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    # funny/pivot word is last word (period after it is punctuation only)
    assert LINE.rstrip(".").split()[-1] == "attended"


def test_main_writes_only_gate_file(tmp_path):
    out = tmp_path / "entry.txt"
    main.write(out)
    data = out.read_text(encoding="utf-8")
    assert data == LINE
    assert len(data) == 54


def test_script_writes_output_entry():
    entry = Path("/output/entry.txt")
    entry.parent.mkdir(parents=True, exist_ok=True)
    if entry.exists():
        entry.unlink()
    r = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert entry.read_text(encoding="utf-8") == LINE


if __name__ == "__main__":
    test_line_meets_gate()
    import tempfile

    with tempfile.TemporaryDirectory() as d:
        test_main_writes_only_gate_file(Path(d))
    test_script_writes_output_entry()
    print("OK test_entry")
