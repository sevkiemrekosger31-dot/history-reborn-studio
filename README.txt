HISTORY REBORN STUDIO — PRIVATE VIDEO TEST

Upload these into your existing history-reborn-studio GitHub repository:
- make_history_video.py (root)
- .github/workflows/video-test.yml
- approved/history_script.json

Keep existing generate_history.py, requirements.txt and history.yml unchanged.

IMPORTANT: approved/history_script.json starts with human_fact_checked=false and verified_sources=[].
The test deliberately refuses to spend money or generate video until you independently
verify the factual claims and visual prompts, fix errors, add real source URLs, and set
human_fact_checked=true. This is a manual approval flag, not automatic fact-checking.

Set OPENAI_API_KEY in GitHub Actions Secrets. In Actions, run History Reborn - Video Test.
After success, download history-reborn-private-test from the Artifacts section.
No YouTube upload occurs. Images and TTS incur API costs.

This pipeline creates eight still-image scenes with cuts, not animated AI footage.
Caption text is measured to fit a conservative width and stays away from the bottom
and right-side UI, but final mobile preview is still required.
