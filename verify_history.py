
import json
import os
import sys
from pathlib import Path

import anthropic

MODEL = os.getenv("CLAUDE_VERIFY_MODEL", "claude-sonnet-4-5")


def verify_history(file_path):
    path = Path(file_path)
    data = json.loads(path.read_text(encoding="utf-8"))

    title = data.get("title", "")
    narration = data.get("narration", "")
    claims = data.get("historical_claims", [])

    if not title or not narration:
        raise ValueError("Title or narration is missing")

    if not isinstance(claims, list) or not claims:
        raise ValueError("Historical claims are missing")

    client = anthropic.Anthropic()

    prompt = f"""
You are a careful historical documentary editor.

Review this English YouTube Shorts script using your
historical knowledge.

Do not browse websites, download PDFs, or invent sources.

Check:
1. Historical dates, places, people and events.
2. Anachronisms and misleading claims.
3. Contradictions between narration and claims.
4. Whether fictional scenes are presented as documented facts.
5. Whether uncertain details need more cautious wording.

Do not claim 100 percent historical certainty.
Do not invent evidence or citations.

Return ONLY valid JSON:
{{
  "approved": true,
  "confidence": "high",
  "issues": [],
  "explanation": "Brief explanation"
}}

Set approved to false whenever there is a material
historical problem or important uncertainty.
Use confidence values high, medium, or low.
Approve only when confidence is high and issues is empty.

TITLE:
{title}

NARRATION:
{narration}

HISTORICAL CLAIMS:
{json.dumps(claims, ensure_ascii=False)}
"""

    response = client.messages.create(
        model=MODEL,
        max_tokens=1500,
        temperature=0,
        messages=[
            {"role": "user", "content": prompt}
        ],
    )

    raw = "".join(
        block.text
        for block in response.content
        if block.type == "text"
    ).strip()

    if raw.startswith("```"):
        raw = raw.split("\n", 1)[-1]
        raw = raw.rsplit("```", 1)[0].strip()

    result = json.loads(raw)

    passed = (
        result.get("approved") is True
        and result.get("confidence") == "high"
        and result.get("issues") == []
    )

    data["automated_validation"] = {
        "status": "AUTO_VERIFIED" if passed else "NEEDS_REVIEW",
        "method": "claude_knowledge_review",
        "historical_facts_independently_verified": False,
        "confidence": result.get("confidence"),
        "issues": result.get("issues", []),
        "explanation": result.get("explanation", ""),
    }

    data["status"] = (
        "AUTO_VERIFIED" if passed else "NEEDS_REVIEW"
    )

    path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(json.dumps(
        data["automated_validation"],
        ensure_ascii=False,
        indent=2,
    ))

    if not passed:
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(
            "Usage: python verify_history.py script.json"
        )

    verify_history(sys.argv[1])
