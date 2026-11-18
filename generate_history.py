
import os
import re
import json
import hashlib
import time
from pathlib import Path
from datetime import datetime, timezone

import anthropic

# HISTORY REBORN STUDIO
# US Historical Documentary Shorts
# Two original scripts per day

OUTPUT = Path("output")
OUTPUT.mkdir(parents=True, exist_ok=True)

HISTORY_FILE = Path("topic_history.json")

TOPICS = [
    ("Ancient Rome", "AD 100", "A working-class person's daily life"),
    ("Pompeii", "AD 79", "Daily life before the eruption"),
    ("Ancient Egypt", "c. 1250 BCE", "A farmer's daily routine"),
    ("Ancient Egypt", "c. 2500 BCE", "Life near the pyramid construction sites"),
    ("Ancient Athens", "430 BCE", "Life during the Peloponnesian War"),
    ("Ancient Sparta", "400 BCE", "The upbringing of Spartan boys"),
    ("Ancient China", "Han dynasty", "Life on a farming estate"),
    ("Ancient Mesopotamia", "c. 1800 BCE", "Life in a busy city"),
    ("Ancient Carthage", "3rd century BCE", "Life around the harbor"),
    ("Maya Civilization", "Classic period", "Life in a Maya city"),
    ("Viking Age Norway", "900 CE", "Life in a coastal settlement"),
    ("Viking Age England", "9th century", "Life during Viking raids"),
    ("Medieval England", "1348", "Life during the Black Death"),
    ("Medieval France", "13th century", "Life in a village"),
    ("Medieval Europe", "12th century", "Life inside a castle"),
    ("Medieval London", "1300", "Life in a crowded city"),
    ("Medieval Japan", "13th century", "A samurai household"),
    ("Feudal Japan", "1600", "Life in a castle town"),
    ("Ottoman Istanbul", "1550", "Life in the imperial capital"),
    ("Ottoman Empire", "16th century", "Life in a busy marketplace"),
    ("Renaissance Florence", "1500", "An artisan's working day"),
    ("Venice", "1600", "Life along the canals"),
    ("Aztec Tenochtitlan", "1518", "Life in the great market"),
    ("Inca Empire", "15th century", "Life in an Andean community"),
    ("London", "1666", "The Great Fire of London"),
    ("Colonial Boston", "1770", "Life in a colonial port"),
    ("American Revolution", "1777", "A Continental soldier's daily life"),
    ("Paris", "1789", "Life during the French Revolution"),
    ("Napoleonic Europe", "1812", "Life of an infantry soldier"),
    ("Industrial Manchester", "1840", "Life in a textile mill"),
    ("Victorian London", "1850", "A working-class family's life"),
    ("California Gold Rush", "1849", "Life in a mining settlement"),
    ("American Frontier", "1870", "Life on a homestead"),
    ("American Civil War", "1863", "Life in a military camp"),
    ("New York City", "1890", "Life in a tenement building"),
    ("Chicago", "1893", "The World's Columbian Exposition"),
    ("Paris", "1889", "The Eiffel Tower's opening year"),
    ("Titanic", "1912", "Life aboard the ship before the sinking"),
    ("World War I", "1916", "Life in the trenches"),
    ("New York City", "1920", "Life during the Jazz Age"),
    ("United States", "1933", "Life during the Great Depression"),
    ("Dust Bowl", "1935", "Life of a farming family"),
    ("London", "1940", "Civilian life during the Blitz"),
    ("World War II", "1944", "Life of an Allied infantryman"),
    ("Berlin", "1945", "Civilian life at the end of the war"),
    ("Postwar America", "1955", "Everyday suburban life"),
    ("Cold War Berlin", "1961", "Life during the Berlin Wall construction"),
    ("Apollo 11", "1969", "Mission control during the moon landing"),
    ("New York City", "1900", "Life of a newly arrived immigrant"),
    ("Ellis Island", "1907", "The immigrant arrival process"),
    ("San Francisco", "1906", "The earthquake and its aftermath"),
    ("Constantinople", "1453", "Civilian life during the siege"),
    ("Baghdad", "9th century", "Scholarly life in the Abbasid era"),
    ("Mongol Empire", "13th century", "Life along a trade route"),
    ("Silk Road", "8th century", "A merchant caravan's journey"),
    ("Ancient Alexandria", "1st century BCE", "Life in a Mediterranean port"),
    ("Ancient Rome", "AD 64", "The Great Fire of Rome"),
    ("Herculaneum", "AD 79", "Life before Vesuvius erupted"),
    ("Medieval Cairo", "14th century", "Daily life in the city"),
    ("Hanseatic Lübeck", "1400", "Life in a trading port"),
]

SYSTEM_PROMPT = """
You write original immersive historical documentary scripts
for History Reborn Studio, targeting American viewers.

STYLE:
- Natural American English.
- Realistic historical reconstruction.
- Blend second-person POV with cinematic documentary narration.
- Make viewers emotionally connect with ordinary people.
- Describe historically grounded daily experiences.
- Strong opening hook and memorable ending.
- No fantasy, supernatural events or invented historical facts.
- No fictional quotes presented as authentic.
- Do not claim to have researched sources.
- Avoid modern concepts in historical scenes.
- Avoid copying documentaries, books, or other scripts.

LENGTH:
- Target 135 to 170 spoken words.
- Intended video duration: 45 to 90 seconds.
- Actual duration must be measured after TTS generation.

VISUALS:
- Exactly 8 different prompts.
- Photorealistic historical reconstruction.
- Vertical 9:16.
- Realistic architecture, clothing, tools and environment.
- No modern objects, text, logos or watermarks.
- No painting, cartoon or illustration styles.
- Do not invent identifiable historical figures.

ACCURACY:
- Separate historical claims from imagined details.
- Include uncertainty where historical evidence is limited.
- Do not fabricate sources or URLs.
- Every claim requires independent verification.
- Fictional composite characters must be clearly disclosed.

Return ONLY valid JSON with:
title
narration
historical_claims
dramatized_details
visual_prompts
disclaimer
"""

def load_history():
    if not HISTORY_FILE.exists():
        return {"used_topics": []}

    data = json.loads(
        HISTORY_FILE.read_text(encoding="utf-8")
    )
    return data


def topic_id(topic):
    return hashlib.sha256(
        json.dumps(topic).encode("utf-8")
    ).hexdigest()[:16]


def select_topics(history, count=2):
    used = set(history.get("used_topics", []))

    available = [
        t for t in TOPICS
        if topic_id(t) not in used
    ]

    if len(available) < count:
        raise RuntimeError(
            "Topic pool exhausted. Add new verified topics "
            "before continuing."
        )

    # Deterministic ordering for repeatable runs.
    return available[:count]


def generate_script(client, topic):
    location, period, focus = topic

    prompt = f"""
Create an immersive historical documentary.

Location or event: {location}
Historical period: {period}
Perspective: {focus}

Write an original 135-170 word narration.
Provide eight historically plausible visual prompts.

Make the viewer feel present in that period.
Avoid unsupported precise details.
The narration must be suitable for a US audience.
"""

    # Retry truncated or malformed model JSON without losing the first script.
    data = None
    last_error = None
    for attempt in range(1, 5):
        response = client.messages.create(
            model=os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-6"),
            max_tokens=8000,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt +
                       "\nReturn compact, complete, strictly valid JSON. "
                       "No markdown fences. Keep the 8 visual prompts concise."}],
        )
        raw = "\n".join(
            block.text for block in response.content if block.type == "text"
        ).strip()
        raw = re.sub(r"^```(?:json)?\s*", "", raw)
        raw = re.sub(r"\s*```$", "", raw)
        try:
            data = json.loads(raw)
            if not isinstance(data, dict):
                raise ValueError("Model response must be a JSON object")
            break
        except (json.JSONDecodeError, ValueError) as exc:
            last_error = exc
            print(f"Invalid JSON on attempt {attempt}/4; "
                  f"stop_reason={response.stop_reason}; error={exc}", flush=True)
            if attempt < 4:
                time.sleep(attempt * 2)
    if data is None:
        raise RuntimeError("Claude did not return valid JSON after 4 attempts") from last_error

    required = [
        "title", "narration", "historical_claims",
        "dramatized_details", "visual_prompts",
        "disclaimer"
    ]

    for field in required:
        if field not in data:
            raise ValueError(f"Missing field: {field}")

    if not isinstance(data["narration"], str):
        raise ValueError("Narration must be text")

    words = len(data["narration"].split())

    if not 120 <= words <= 190:
        raise ValueError(
            f"Invalid narration length: {words}"
        )

    if (
        not isinstance(data["visual_prompts"], list)
        or len(data["visual_prompts"]) != 8
    ):
        raise ValueError("Exactly 8 visuals required")

    for field in ["historical_claims", "dramatized_details"]:
        if not isinstance(data[field], list):
            raise ValueError(f"{field} must be a list")

    data["historical_period"] = period
    data["historical_location"] = location
    data["topic_focus"] = focus

    # Never automatically approve historical facts.
    data["human_fact_checked"] = False
    data["verified_sources"] = []
    data["status"] = "PENDING_FACT_CHECK"

    return data


def main():
    api_key = os.getenv("ANTHROPIC_API_KEY")

    if not api_key:
        raise RuntimeError("Missing ANTHROPIC_API_KEY")

    client = anthropic.Anthropic(api_key=api_key)
    history = load_history()

    selected = select_topics(history, count=int(os.getenv("SCRIPTS_PER_RUN", "2")))

    today = datetime.now(
        timezone.utc
    ).strftime("%Y-%m-%d")

    day_dir = OUTPUT / today
    day_dir.mkdir(parents=True, exist_ok=True)

    generated = []

    for index, topic in enumerate(selected, start=1):
        print(f"Generating script {index}/{len(selected)}: {topic}")

        script = generate_script(client, topic)

        filename = day_dir / f"history_{index}.json"

        filename.write_text(
            json.dumps(
                script,
                indent=2,
                ensure_ascii=False
            ),
            encoding="utf-8"
        )

        generated.append(topic_id(topic))

        print("Saved:", filename)
        print("Title:", script["title"])

    history.setdefault("used_topics", []).extend(generated)

    HISTORY_FILE.write_text(
        json.dumps(history, indent=2),
        encoding="utf-8"
    )

    print(f"SUCCESS: {len(selected)} historical scripts generated.")
    print("STATUS: PENDING HISTORICAL REVIEW")
    print("No videos have been published.")


if __name__ == "__main__":
    main()
