
import json
from pathlib import Path
from urllib.parse import urlparse

REQUIRED_FIELDS = (
    "title",
    "narration",
    "historical_claims",
    "visual_prompts",
    "verified_sources",
)

def verify_history(path):
    path = Path(path)
    data = json.loads(path.read_text(encoding="utf-8"))
    errors = []

    for field in REQUIRED_FIELDS:
        if not data.get(field):
            errors.append(f"Missing field: {field}")

    claims = data.get("historical_claims", [])
    sources = data.get("verified_sources", [])
    prompts = data.get("visual_prompts", [])

    if not isinstance(claims, list) or not claims:
        errors.append("Historical claims must be a nonempty list.")

    if not isinstance(prompts, list) or len(prompts) != 8:
        errors.append("Exactly 8 visual prompts are required.")

    if not isinstance(sources, list) or not sources:
        errors.append("Sources are required.")
    else:
        for source in sources:
            if not isinstance(source, dict):
                errors.append("Source must contain title and URL.")
                continue

            url = source.get("url", "")
            parsed = urlparse(url)

            if (
                not source.get("title")
                or parsed.scheme not in ("http", "https")
                or not parsed.netloc
            ):
                errors.append("Invalid source title or URL.")

    data["automated_validation"] = {
        "schema_passed": not errors,
        "historical_facts_verified": False,
        "errors": errors,
    }

    data["status"] = (
        "PENDING_FACT_CHECK"
        if not errors
        else "VALIDATION_FAILED"
    )

    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(json.dumps(data["automated_validation"], indent=2))

    if errors:
        raise ValueError("Validation failed: " + "; ".join(errors))


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        raise SystemExit(
            "Usage: python verify_history.py path/to/script.json"
        )

    verify_history(sys.argv[1])
