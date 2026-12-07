import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

from jobfeed.feed import fresher_feed, load


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def project(tmp_path):
    # Exercise the real CLI without overwriting the project's input or export.
    for name in ("scripts/export_feed.py", "jobfeed/__init__.py", "jobfeed/feed.py", "data/jobs.json"):
        target = tmp_path / "project" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, target)
    return tmp_path / "project"


def run_export(project):
    return subprocess.run(
        [sys.executable, project / "scripts/export_feed.py"],
        cwd=project.parent, capture_output=True, text=True,
    )


def test_cli_exports_matching_feed_from_another_directory(project):
    source = project / "data/jobs.json"
    jobs = load(source)
    jobs[0]["description"] = "Développeur à Pune"
    source.write_text(json.dumps(jobs, ensure_ascii=False), encoding="utf-8")
    expected = fresher_feed(jobs)
    result = run_export(project)
    assert result.returncode == 0, result.stderr
    assert f"Read {len(jobs)} raw records. Exported {len(expected)} jobs" in result.stdout
    output = project / "frontend/public/jobs.json"
    first = output.read_bytes()
    assert json.loads(first.decode("utf-8")) == expected
    assert run_export(project).returncode == 0
    assert output.read_bytes() == first


@pytest.mark.parametrize(("content", "message"), [
    (None, "No such file"),
    ("[", "Expecting value"),
    ("{}", "JSON array"),
    ("[null]", "record 1 must be an object"),
    ('[{"id": "1"}]', "string field 'title'"),
])
def test_cli_reports_invalid_input(project, content, message):
    source = project / "data/jobs.json"
    if content is None:
        source.unlink()
    else:
        source.write_text(content, encoding="utf-8")
    result = run_export(project)
    assert result.returncode != 0
    assert "Feed export failed" in result.stderr
    assert message in result.stderr
    assert not (project / "frontend/public/jobs.json").exists()
