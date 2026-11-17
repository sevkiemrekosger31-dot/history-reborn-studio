
import os
import json
import re
from pathlib import Path

import anthropic

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

TOPICS = [
    {
        "title": "A Day in Ancient Rome",
        "year": "AD 100",
        "place": "Rome, Roman Empire",
        "focus": "An ordinary working-class person's daily life",
    },
    {
        "title": "Pompeii's Final Hours",
        "year": "AD 79",
        "place": "Pompeii, Roman Empire",
        "focus": "Daily life before the eruption of Mount Vesuvius",
    },
    {
        "title": "Life in Victorian London",
        "year": "1850",
        "place": "London, England",
        "focus": "The everyday experiences of working-class residents",
    },
]

SYSTEM_PROMPT = """
You are a historical researcher and cinematic documentary writer
for History Reborn Studio, a US-focused YouTube channel.

Write immersive, emotionally compelling American English narration.

NON-NEGOTIABLE RULES:
1. Historical accuracy is more important than drama.
2. Never invent historical events, dates, quotations, or named people.
3. Never present imagined dialogue as a historical quotation.
4. Distinguish documented facts from plausible dramatization.
5. Avoid anachronisms, stereotypes, and sweeping generalizations.
6. Do not copy existing documentary scripts or articles.
7. Write original narration, not a paraphrase of one source.
8. Make viewers feel what ordinary life may have been like.
9. Combine second-person immersion with documentary narration.
10. Avoid supernatural, fantastical, or impossible events.
11. Target 65-80 seconds of spoken narration.
12. Use approximately 140-175 spoken words.
13. Do not include subscribe requests or clickbait.
14. Do not invent citations or source URLs.

Return ONLY valid JSON with these keys:
title: compelling English YouTube title
narration: complete English voiceover text
historical_claims: list of factual claims needing verification
dramatized_details: list of imagined or reconstructed details
visual_prompts: list of 8 distinct English image prompts
disclaimer: short historical reconstruction disclosure

Visual prompts must:
- Describe historically plausible clothing and architecture.
- Use cinematic realism and vertical 9:16 composition.
- Avoid modern objects and fictional historical details.
- Vary the scene composition and camera perspective.
"""

def generate(topic):
    client = anthropic.Anthropic(
        api_key=os.environ["ANTHROPIC_API_KEY"]
    )

    prompt = (
        f"Topic: {topic['title']}\n"
        f"Date: {topic['year']}\n"
        f"Location: {topic['place']}\n"
        f"Focus: {topic['focus']}\n\n"
        "Produce one original, immersive historical documentary "
        "script and eight scene descriptions. "
        "Do not claim to have verified external sources."
    )

    response = client.messages.create(
        model=os.getenv(
            "ANTHROPIC_MODEL",
            "claude-sonnet-4-5"
        ),
        max_tokens=3500,
        temperature=0.4,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": prompt}],
    )

    raw = "\n".join(
        block.text
        for block in response.content
        if block.type == "text"
    ).strip()

    raw = re.sub(r"^```(?:json)?\s*", "", raw)
    raw = re.sub(r"\s*```$", "", raw)

    data = json.loads(raw)

    required = [
        "title", "narration", "historical_claims",
        "dramatized_details", "visual_prompts", "disclaimer"
    ]

    for key in required:
        if key not in data:
            raise ValueError(f"Missing field: {key}")

    words = len(data["narration"].split())

    if not 120 <= words <= 190:
        raise ValueError(
            f"Narration length outside target: {words} words"
        )

    if len(data["visual_prompts"]) != 8:
        raise ValueError("Exactly 8 visual prompts required")

    return data


if __name__ == "__main__":
    topic_index = int(os.getenv("TOPIC_INDEX", "0"))
    topic = TOPICS[topic_index % len(TOPICS)]

    result = generate(topic)

    output_path = OUTPUT_DIR / "history_script.json"
    output_path.write_text(
        json.dumps(result, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print("Script generated:", result["title"])
    print("Word count:", len(result["narration"].split()))
    print("Saved to:", output_path)
    print("STATUS: PENDING HISTORICAL FACT CHECK")
