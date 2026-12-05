"""
Persistent progress storage, points & streak engine, and 15-trophy unlocking system.
Tracks all 6 Missions, Trap Drill, Flashcards, Sentence Puzzles, and all 5 Official
40-Mark Examination Papers (plus Score Tracker dates & percentages).
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any

from data import TROPHIES

PROGRESS_FILE = Path(__file__).parent / "agent_progress.json"
TROPHY_MAP = {t["id"]: t for t in TROPHIES}


def default_state() -> dict[str, Any]:
    return {
        "agent_name": "Agent",
        "agent_age": "neuf",
        "birthday_day": "5",
        "birthday_month": "mai",
        "feeling_today": "Ça va très bien",
        "exam_date": "",
        "id_card_saved": False,
        "points": 0,
        "streak": 0,
        "best_streak": 0,
        "solved_items": [],
        "mission_stars": {f"m{i}": 0 for i in range(1, 7)},
        "trap_best_score": 0,
        "trap_done": False,
        "flashcards_mastered": [],
        "puzzles_solved": [],
        # Track all 5 Official Papers (paper1..paper5): {best, total, pct, passed, date}
        "papers": {},
        "trophies": {},  # trophy_id -> date string
        "recent_log": [],
    }


def load_progress() -> dict[str, Any]:
    state = default_state()
    if PROGRESS_FILE.exists():
        try:
            saved = json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
            if isinstance(saved, dict):
                state.update(saved)
        except Exception:
            pass
    for i in range(1, 7):
        state["mission_stars"].setdefault(f"m{i}", 0)
    state.setdefault("papers", {})
    return state


def save_progress(state: dict[str, Any]) -> None:
    try:
        PROGRESS_FILE.write_text(
            json.dumps(state, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
    except Exception:
        pass


def reset_progress() -> dict[str, Any]:
    state = default_state()
    save_progress(state)
    return state


def reset_trophies_only(state: dict[str, Any]) -> dict[str, Any]:
    """Clear all unlocked trophies & achievements while keeping Agent ID Card and points."""
    state["trophies"] = {}
    state["streak"] = 0
    state["best_streak"] = 0
    _append_log(state, "🔄 Achievements & Trophies reset by Coach")
    save_progress(state)
    return state


def get_agent_rank(points: int) -> tuple[str, str, int, int]:
    tiers = [
        ("Rookie Cadet", "🕵️", 0, 100),
        ("Bronze Agent", "🥉", 100, 250),
        ("Silver Spy", "🥈", 250, 500),
        ("Gold Operative", "🥇", 500, 800),
        ("Diamond Master Agent", "💎", 800, 1200),
        ("Grand French Legend", "👑", 1200, 1200),
    ]
    for name, emoji, floor, nxt in tiers:
        if points < nxt or nxt == 1200:
            return name, emoji, floor, nxt
    return tiers[-1]


def _append_log(state: dict[str, Any], message: str) -> None:
    stamp = datetime.now().strftime("%H:%M")
    state["recent_log"].insert(0, f"[{stamp}] {message}")
    state["recent_log"] = state["recent_log"][:14]


def unlock_trophy(state: dict[str, Any], trophy_id: str) -> dict[str, Any] | None:
    if trophy_id in TROPHY_MAP and trophy_id not in state["trophies"]:
        state["trophies"][trophy_id] = datetime.now().strftime("%Y-%m-%d %H:%M")
        trophy = TROPHY_MAP[trophy_id]
        state["points"] += 25
        _append_log(state, f"🏆 Unlocked {trophy['name']} (+25 bonus pts!)")
        save_progress(state)
        return trophy
    return None


def record_correct_answer(
    state: dict[str, Any],
    item_id: str,
    base_points: int = 10,
    label: str = "Correct answer",
) -> tuple[int, int, list[dict[str, Any]]]:
    newly_unlocked: list[dict[str, Any]] = []
    state["streak"] += 1
    if state["streak"] > state["best_streak"]:
        state["best_streak"] = state["streak"]

    already_solved = item_id in state["solved_items"]
    if already_solved:
        awarded = 2
    else:
        streak_bonus = 5 if state["streak"] >= 3 else 0
        awarded = base_points + streak_bonus
        state["solved_items"].append(item_id)

    state["points"] += awarded
    _append_log(state, f"✅ {label} (+{awarded} pts)")

    if state["streak"] >= 5:
        t = unlock_trophy(state, "streak_fire")
        if t:
            newly_unlocked.append(t)
    if state["streak"] >= 10:
        t = unlock_trophy(state, "streak_legend")
        if t:
            newly_unlocked.append(t)

    save_progress(state)
    return awarded, state["streak"], newly_unlocked


def record_wrong_answer(state: dict[str, Any]) -> None:
    state["streak"] = 0
    save_progress(state)


def check_and_unlock_achievement_trophies(state: dict[str, Any]) -> list[dict[str, Any]]:
    newly: list[dict[str, Any]] = []

    if state.get("id_card_saved"):
        t = unlock_trophy(state, "official_id")
        if t:
            newly.append(t)

    if state["mission_stars"].get("m6", 0) >= 2:
        t = unlock_trophy(state, "colour_champion")
        if t:
            newly.append(t)

    if all(state["mission_stars"].get(f"m{i}", 0) >= 1 for i in range(1, 7)):
        t = unlock_trophy(state, "mission_commander")
        if t:
            newly.append(t)

    if state.get("trap_best_score", 0) >= 6:
        t = unlock_trophy(state, "ninja_master")
        if t:
            newly.append(t)

    if len(state.get("puzzles_solved", [])) >= 7:
        t = unlock_trophy(state, "puzzle_architect")
        if t:
            newly.append(t)

    if len(state.get("flashcards_mastered", [])) >= 15:
        t = unlock_trophy(state, "flashcard_hero")
        if t:
            newly.append(t)

    papers = state.get("papers", {})
    passed_count = sum(1 for p in papers.values() if p.get("passed"))
    if passed_count >= 3:
        t = unlock_trophy(state, "grand_legend")
        if t:
            newly.append(t)

    if all(papers.get(f"paper{i}", {}).get("passed") for i in range(1, 6)):
        t = unlock_trophy(state, "five_paper_champion")
        if t:
            newly.append(t)

    save_progress(state)
    return newly


def record_paper_result(
    state: dict[str, Any],
    paper_id: str,
    paper_title: str,
    score: int,
    total: int = 40,
) -> tuple[str, bool, list[dict[str, Any]]]:
    """Record a 40-mark Examination Paper result and unlock all earned trophies."""
    pct = round((score / total) * 100)
    passed = pct >= 55
    today = datetime.now().strftime("%d/%m")
    newly: list[dict[str, Any]] = []

    prev = state["papers"].get(paper_id)
    if prev is None or score >= prev.get("best", 0):
        state["papers"][paper_id] = {
            "best": score,
            "total": total,
            "pct": pct,
            "passed": passed or (prev.get("passed", False) if prev else False),
            "date": today,
        }
    else:
        state["papers"][paper_id]["date"] = today

    if score >= 36:
        rank_label = "💎 MASTER SECRET AGENT (Ready to crush the real exam!)"
    elif score >= 30:
        rank_label = "🥇 GOLD AGENT (Awesome work—review just the 2 or 3 missed words!)"
    elif score >= 22:
        rank_label = "🥈 SILVER AGENT (Great progress—play one more round of Flashcards!)"
    else:
        rank_label = "🥉 BRONZE AGENT IN TRAINING (Review the Missions & try again—you've got this!)"

    if pct >= 55:
        t = unlock_trophy(state, "bronze_agent")
        if t:
            newly.append(t)
    if pct >= 70:
        t = unlock_trophy(state, "silver_spy")
        if t:
            newly.append(t)
    if pct >= 85:
        t = unlock_trophy(state, "gold_operative")
        if t:
            newly.append(t)
    if score >= 36:
        t = unlock_trophy(state, "diamond_master")
        if t:
            newly.append(t)
    if score == total:
        t = unlock_trophy(state, "perfect_ace")
        if t:
            newly.append(t)

    _append_log(state, f"📝 {paper_title}: {score}/{total} ({pct}%)")
    newly.extend(check_and_unlock_achievement_trophies(state))
    save_progress(state)
    return rank_label, passed, newly
