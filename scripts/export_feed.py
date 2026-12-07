"""Export the Python fresher feed as a static JSON file for the frontend."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
# Direct script execution puts scripts/ on the import path.
sys.path.insert(0, str(ROOT))
from jobfeed.feed import fresher_feed, load


def main():
    source = ROOT / "data" / "jobs.json"
    destination = ROOT / "frontend" / "public" / "jobs.json"
    fields = ("id", "title", "company", "city", "experience", "posted_on", "url")
    try:
        jobs = load(source)
        if not isinstance(jobs, list):
            raise ValueError("expected a JSON array of jobs")
        for index, job in enumerate(jobs, start=1):
            if not isinstance(job, dict):
                raise ValueError(f"record {index} must be an object")
            for field in fields:
                if not isinstance(job.get(field), str):
                    raise ValueError(f"record {index} requires a string field {field!r}")
        feed = fresher_feed(jobs)
        content = json.dumps(feed, indent=2, ensure_ascii=False, allow_nan=False)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(content + "\n", encoding="utf-8", newline="\n")
    except (OSError, ValueError) as exc:
        print(f"Feed export failed ({source} -> {destination}): {exc}", file=sys.stderr)
        return 1

    print(f"Read {len(jobs)} raw records. Exported {len(feed)} jobs to frontend/public/jobs.json.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
