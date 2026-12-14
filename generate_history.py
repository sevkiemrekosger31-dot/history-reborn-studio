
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

    selected = select_topics(history, count=int(os.getenv("SCRIPTS_PER_RUN", "2")), client=client)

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
