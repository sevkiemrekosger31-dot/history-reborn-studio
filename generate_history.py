
import os
import json
import re
from pathlib import Path

import anthropic

# HISTORY REBORN STUDIO
# Historical documentary script generator

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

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

Create original, emotionally compelling historical documentary
narration in natural American English.

HISTORICAL ACCURACY RULES:

1. Historical accuracy is more important than dramatic effect.
2. Never invent historical events, dates, quotations, or named people.
3. Never present imagined dialogue as a historical quotation.
4. Distinguish documented facts from plausible dramatization.
5. Avoid anachronisms and sweeping historical generalizations.
6. Never copy existing documentary scripts or articles.
7. Write original narration rather than paraphrasing one source.
8. Make viewers feel what ordinary life may have been like.
9. Combine immersive second-person narration with documentary facts.
10. Avoid supernatural, fantastical, or impossible events.

STORYTELLING RULES:

1. Start with a powerful opening hook.
2. Immerse the viewer in the historical environment.
3. Describe historically plausible daily life.
4. Explain real historical context.
5. Create an emotional connection with ordinary people.
6. End with a meaningful historical reflection.
7. Avoid exaggerated clickbait.
8. Do not include subscribe requests.

VIDEO RULES:

1. Target 65-80 seconds of narration.
2. Write approximately 140-175 spoken English words.
3. The final audio must be between 45 and 90 seconds.
4. Use natural American English.
5. Create exactly eight distinct cinematic visual prompts.
6. Each visual prompt must specify vertical 9:16 composition.
7. Clothing, architecture and objects must match the period.
8. Do not include modern objects in historical scenes.

FACT CHECKING:

1. List historical claims requiring independent verification.
2. List plausible but dramatized details separately.
3. Do not invent citations or source URLs.
4. Do not claim external research was performed.

OUTPUT:

Return ONLY a valid JSON object with these keys:

"title": English YouTube title
"narration": Complete English voiceover
"historical_claims": Array of historical claims
"dramatized_details": Array of reconstructed details
"visual_prompts": Array of exactly eight image prompts
"disclaimer": Short historical reconstruction disclosure

Do not wrap the JSON in Markdown.
"""


def generate(topic):
    api_key = os.getenv("ANTHROPIC_API_KEY")

    if not api_key:
        raise RuntimeError(
            "ANTHROPIC_API_KEY is missing from GitHub Secrets."
        )

    client = anthropic.Anthropic(api_key=api_key)

    prompt = (
        f"Topic: {topic['title']}\n"
        f"Date: {topic['year']}\n"
        f"Location: {topic['place']}\n"
        f"Focus: {topic['focus']}\n\n"
        "Create one original, historically grounded, "
        "immersive documentary script and eight visual prompts. "
        "Do not claim to have verified external sources."
    )

    response = client.messages.create(
        model=os.getenv(
            "ANTHROPIC_MODEL",
            "claude-sonnet-4-5"
        ),
        max_tokens=3500,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
    )

    raw = "\n".join(
        block.text
        for block in response.content
        if block.type == "text"
    ).strip()

    # Remove optional Markdown code fences
    raw = re.sub(r"^```(?:json)?\s*", "", raw)
    raw = re.sub(r"\s*```$", "", raw)

    data = json.loads(raw)

    required = [
        "title",
        "narration",
        "historical_claims",
        "dramatized_details",
        "visual_prompts",
        "disclaimer",
    ]

    for key in required:
        if key not in data:
            raise ValueError(f"Missing JSON field: {key}")

    if not isinstance(data["narration"], str):
        raise ValueError("Narration must be text.")

    if not isinstance(data["historical_claims"], list):
        raise ValueError("Historical claims must be a list.")

    if not isinstance(data["dramatized_details"], list):
        raise ValueError("Dramatized details must be a list.")

    if not isinstance(data["visual_prompts"], list):
        raise ValueError("Visual prompts must be a list.")

    if len(data["visual_prompts"]) != 8:
        raise ValueError(
            "Exactly eight visual prompts are required."
        )

    words = len(data["narration"].split())

    if not 120 <= words <= 190:
        raise ValueError(
            f"Narration word count outside limits: {words}"
        )

    return data


if __name__ == "__main__":

    topic_index = int(os.getenv("TOPIC_INDEX", "0"))
    topic = TOPICS[topic_index % len(TOPICS)]

    print("HISTORY REBORN STUDIO")
    print("Selected topic:", topic["title"])

    result = generate(topic)

    output_path = OUTPUT_DIR / "history_script.json"

    output_path.write_text(
        json.dumps(
            result,
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    print("Script generated successfully.")
    print("Title:", result["title"])
    print(
        "Word count:",
        len(result["narration"].split())
    )
    print("Saved to:", output_path)
    print("STATUS: PENDING HISTORICAL FACT CHECK")
