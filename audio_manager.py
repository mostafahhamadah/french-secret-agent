"""
Native French Neural Audio Manager (fr-FR-DeniseNeural via edge-tts).
Pre-generates and caches crystal-clear MP3 files in ./audio_cache/ so every single
French word and phrase plays reliably offline with real native French pronunciation.
"""

from __future__ import annotations

import asyncio
import hashlib
from pathlib import Path

AUDIO_DIR = Path(__file__).parent / "audio_cache"
VOICE = "fr-FR-DeniseNeural"
RATE = "-10%"  # Slightly slower & super clear for a 9-year-old learner


def _clean_text(text: str) -> str:
    cleaned = text.replace("____", "...").replace(" / ", ", ").strip()
    return cleaned


def audio_path_for(text: str) -> Path:
    cleaned = _clean_text(text)
    key = hashlib.md5(f"{VOICE}|{RATE}|{cleaned}".encode("utf-8")).hexdigest()
    return AUDIO_DIR / f"{key}.mp3"


async def _generate_one(text: str) -> Path:
    import edge_tts

    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    path = audio_path_for(text)
    if path.exists() and path.stat().st_size > 200:
        return path
    cleaned = _clean_text(text)
    communicate = edge_tts.Communicate(cleaned, voice=VOICE, rate=RATE)
    await communicate.save(str(path))
    return path


def get_audio_bytes(text: str) -> bytes | None:
    """Return cached MP3 bytes for a French word/phrase, generating on demand if needed."""
    path = audio_path_for(text)
    if path.exists() and path.stat().st_size > 200:
        return path.read_bytes()
    try:
        asyncio.run(_generate_one(text))
        if path.exists() and path.stat().st_size > 200:
            return path.read_bytes()
    except Exception:
        return None
    return None


def collect_all_curriculum_phrases() -> list[str]:
    """Collect every French word/phrase used across Missions, Flashcards, Puzzles, and Games."""
    from data import FLASHCARD_DECKS, MISSIONS, SENTENCE_PUZZLES, TRAP_ZONES

    phrases: set[str] = set()

    for m in MISSIONS:
        for item in m["vocab"]:
            if "tts" in item:
                phrases.add(item["tts"])
            if "french" in item:
                phrases.add(item["french"])
        if m["id"] == "m2":
            for _, ans in m["active_game"]["scenes"]:
                phrases.add(ans)

    phrases.add("lundi, mardi, mercredi, jeudi, vendredi, samedi, dimanche")

    for cards in FLASHCARD_DECKS.values():
        for c in cards:
            phrases.add(c["front"])

    for p in SENTENCE_PUZZLES:
        phrases.add(" ".join(p["correct"]))

    for item in TRAP_ZONES["zone1_hats"]:
        phrases.add(item["correct"])

    return sorted(phrases)


async def pregenerate_all() -> tuple[int, int]:
    phrases = collect_all_curriculum_phrases()
    ok = 0
    failed = 0
    # Generate in small batches to be fast and polite to the service
    sem = asyncio.Semaphore(6)

    async def worker(p: str) -> bool:
        async with sem:
            try:
                await _generate_one(p)
                return True
            except Exception as exc:
                print(f"Failed for {p!r}: {exc}")
                return False

    results = await asyncio.gather(*(worker(p) for p in phrases))
    for r in results:
        if r:
            ok += 1
        else:
            failed += 1
    return ok, failed


if __name__ == "__main__":
    ok, failed = asyncio.run(pregenerate_all())
    print(f"Pre-generated French neural audio: {ok} succeeded, {failed} failed (saved in {AUDIO_DIR})")
