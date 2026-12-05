"""
Year 4 French Mid-Year Examination Prep — French Secret Agent HQ
Ultra-smooth, interactive Streamlit app with:
  • Native Parisian French Neural Audio (87 pre-cached MP3s — zero broken browser TTS!)
  • @st.fragment interactive widgets (zero page jump / flicker!)
  • 6 Training Missions + Interactive Agent ID Card + Active Games
  • Trap Sheet & Rapid-Fire Drill
  • Flip Flashcards + Memory Match Game + Clickable Sentence Puzzle Strips
  • Complete 5-Paper Mid-Year Examination Booklet (40 Marks Each = 200 Exam Questions!)
  • Points, Streaks, Rank Progression & 15 Collectible Custom SVG Trophies
"""

from __future__ import annotations

import html
import random
import streamlit as st

from data import (
    COACH_RULES,
    EXAM_FORMATS,
    FLASHCARD_DECKS,
    FRENCH_MONTHS_LOWER,
    MISSIONS,
    SECRET_RULES,
    SENTENCE_PUZZLES,
    STUDY_PLAN,
    TRAP_DRILL_QUESTIONS,
    TRAP_ZONES,
    TROPHIES,
)
from exams_data import EXAM_PAPERS
from storage import (
    check_and_unlock_achievement_trophies,
    get_agent_rank,
    load_progress,
    record_correct_answer,
    record_paper_result,
    record_wrong_answer,
    reset_progress,
    reset_trophies_only,
    save_progress,
)
from ui_components import (
    celebrate_trophies,
    french_speak_button,
    inject_custom_css,
    render_agent_hud,
    trophy_svg,
)

st.set_page_config(
    page_title="French Secret Agent HQ — Year 4 Exam Prep",
    page_icon="🕵️‍♂️",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_custom_css()

if "progress" not in st.session_state:
    st.session_state.progress = load_progress()

state = st.session_state.progress


# ---------------------------------------------------------------------------
# Sidebar Navigation & Agent Status
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("## 🕵️‍♂️ Secret Agent Menu")
    page = st.radio(
        "Choose Your Destination:",
        [
            "🏠 HQ & Mission Tracker",
            "🎯 Training Missions (1–6)",
            "⚠️ Trap Sheet & Drill",
            "🃏 Flashcards, Match & Puzzles",
            "📝 5 Practice Exam Papers",
            "🏆 Trophy Room",
            "📋 Coach's Playbook",
        ],
        label_visibility="collapsed",
    )

    st.divider()
    coach_mode = st.toggle(
        "👨‍🏫 Coach Mode (Show Tips)",
        value=True,
        help="Turn ON to see English explanation scripts & coaching tips. Turn OFF for solo exam practice!",
    )

    rank_name, rank_emoji, floor, nxt = get_agent_rank(state["points"])
    st.markdown(f"### {rank_emoji} {rank_name}")
    if nxt > floor:
        pct_to_next = min(1.0, max(0.0, (state["points"] - floor) / (nxt - floor)))
        st.progress(pct_to_next, text=f"{state['points']} / {nxt} pts to next rank")
    else:
        st.progress(1.0, text=f"MAX RANK! ({state['points']} pts)")

    st.caption(f"🔥 Current Streak: **{state['streak']}** | Best: **{state['best_streak']}**")

    if state.get("recent_log"):
        with st.expander("⚡ Recent Wins", expanded=False):
            for entry in state["recent_log"][:6]:
                st.caption(entry)


render_agent_hud(state)


# ---------------------------------------------------------------------------
# Reusable Helpers & Smooth @st.fragment Components
# ---------------------------------------------------------------------------
def render_id_card_preview() -> None:
    name = html.escape(state.get("agent_name") or "___________")
    age = html.escape(state.get("agent_age") or "neuf")
    b_day = html.escape(str(state.get("birthday_day") or "5"))
    b_month = html.escape(state.get("birthday_month") or "mai")
    feeling = html.escape(state.get("feeling_today") or "Ça va très bien")
    st.markdown(
        f"""
        <div class="id-card">
            <div class="id-card-header">
                <span style="font-size:1.12rem;font-weight:800;">🪪 OFFICIAL FRENCH SECRET AGENT ID CARD</span>
                <span class="id-badge-tag">TOP SECRET • YEAR 4</span>
            </div>
            <div class="id-line">1. Bonjour ! Je m'appelle <span class="id-highlight">{name}</span>.</div>
            <div class="id-line">2. J'ai <span class="id-highlight">{age}</span> ans.</div>
            <div class="id-line">3. Mon anniversaire, c'est le <span class="id-highlight">{b_day} {b_month}</span>.</div>
            <div class="id-line">4. Aujourd'hui, <span class="id-highlight">{feeling}</span> !</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


@st.fragment
def render_mission_active_game(m: dict) -> None:
    if m["id"] == "m2":
        if "m2_scene_idx" not in st.session_state:
            st.session_state.m2_scene_idx = 0
            st.session_state.m2_reveal = False
        scenes = m["active_game"]["scenes"]
        scene_text, scene_ans = scenes[st.session_state.m2_scene_idx]
        st.info(f"### 🎬 Scene: {scene_text}")
        b1, b2 = st.columns(2)
        if b1.button("👀 Reveal French Greeting", use_container_width=True, key="m2_rev_btn"):
            st.session_state.m2_reveal = True
        if b2.button("🎲 Next Acting Scene", use_container_width=True, type="primary", key="m2_nxt_btn"):
            st.session_state.m2_scene_idx = (st.session_state.m2_scene_idx + 1) % len(scenes)
            st.session_state.m2_reveal = False
            st.rerun(scope="fragment")
        if st.session_state.m2_reveal:
            c1, c2 = st.columns([2, 1])
            c1.success(f"🇫🇷 **{scene_ans}**")
            with c2:
                french_speak_button(scene_ans, "🔊 Hear Greeting", f"m2_sc_{st.session_state.m2_scene_idx}")

    elif m["id"] == "m3":
        if "m3_flash_num" not in st.session_state:
            st.session_state.m3_flash_num = random.randint(0, 10)
            st.session_state.m3_reveal = False
        num_item = m["vocab"][st.session_state.m3_flash_num]
        st.markdown(f"<h1 style='text-align:center;font-size:4.2rem;margin:0;'>🔢 {num_item['digit']}</h1>", unsafe_allow_html=True)
        b1, b2 = st.columns(2)
        if b1.button("👀 Reveal French Number", use_container_width=True, key="m3_rev_btn"):
            st.session_state.m3_reveal = True
        if b2.button("⚡ Flash Another Number!", use_container_width=True, type="primary", key="m3_nxt_btn"):
            st.session_state.m3_flash_num = random.randint(0, 10)
            st.session_state.m3_reveal = False
            st.rerun(scope="fragment")
        if st.session_state.m3_reveal:
            c1, c2 = st.columns([2, 1])
            c1.success(f"🇫🇷 **{num_item['french']}** *(Say it: {num_item['pronunciation']})*")
            with c2:
                french_speak_button(num_item["french"], "🔊 Hear Number", f"m3_fl_{num_item['digit']}")

    elif m["id"] == "m4":
        c_top1, c_top2 = st.columns([3, 1.2])
        c_top1.markdown("**👏 Rhythm Chant:** `lundi` → `mardi` → `mercredi` → `jeudi` → `vendredi` → `samedi` → `dimanche`!")
        with c_top2:
            french_speak_button("lundi, mardi, mercredi, jeudi, vendredi, samedi, dimanche", "🔊 Hear All 7 Days", "m4_all")
        if "m4_freeze_idx" not in st.session_state:
            st.session_state.m4_freeze_idx = 2
            st.session_state.m4_reveal = False
        days = m["vocab"]
        cur = days[st.session_state.m4_freeze_idx]
        nxt_day = days[(st.session_state.m4_freeze_idx + 1) % 7]
        st.info(f"### 🧊 FREEZE! What day comes right AFTER **{cur['french']}** ({cur['english']})?")
        b1, b2 = st.columns(2)
        if b1.button("👀 Reveal Answer", use_container_width=True, key="m4_rev_btn"):
            st.session_state.m4_reveal = True
        if b2.button("🎲 New FREEZE Question", use_container_width=True, type="primary", key="m4_nxt_btn"):
            st.session_state.m4_freeze_idx = random.randint(0, 6)
            st.session_state.m4_reveal = False
            st.rerun(scope="fragment")
        if st.session_state.m4_reveal:
            c1, c2 = st.columns([2, 1])
            c1.success(f"🇫🇷 **{nxt_day['french']}** ({nxt_day['english']})")
            with c2:
                french_speak_button(nxt_day["french"], "🔊 Hear Day", f"m4_fr_{st.session_state.m4_freeze_idx}")

    elif m["id"] == "m5":
        clues = [
            ("🎃 Halloween", "octobre"),
            ("🎄 Christmas", "décembre"),
            ("🎆 New Year's", "janvier"),
            ("💘 Valentine's", "février"),
            ("🎂 Your Birthday", state.get("birthday_month", "mai")),
        ]
        cols = st.columns(len(clues))
        for idx, (label, ans) in enumerate(clues):
            with cols[idx]:
                with st.expander(label):
                    st.markdown(f"🇫🇷 **{ans}**")
                    french_speak_button(ans, "🔊 Hear", f"m5_clue_{idx}")

    elif m["id"] == "m6":
        if "m6_sprint_idx" not in st.session_state:
            st.session_state.m6_sprint_idx = 2
        c_item = m["vocab"][st.session_state.m6_sprint_idx]
        st.markdown(
            f"""
            <div class="colour-swatch" style="background:{c_item['hex']};color:{c_item['text_hex']};padding:1.3rem;">
                <div style="font-size:1.05rem;">🏃‍♂️ 5-SECOND COLOUR SPRINT! Touch something...</div>
                <div style="font-size:2.3rem;">{c_item['french'].upper()} !</div>
                <div style="font-size:0.98rem;">(Say it: {c_item['pronunciation']} • {c_item['english']})</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        c1, c2 = st.columns([2, 1])
        if c1.button("🎲 Spin Next Colour!", type="primary", use_container_width=True, key="m6_spin_btn"):
            st.session_state.m6_sprint_idx = random.randint(0, len(m["vocab"]) - 1)
            st.rerun(scope="fragment")
        with c2:
            french_speak_button(c_item["french"], "🔊 Hear Colour!", f"m6_sp_{st.session_state.m6_sprint_idx}")


@st.fragment
def render_mission_quiz(m: dict) -> None:
    st.markdown("#### ⚡ Quick Agent Check — Answer all 3 to earn Mission Stars (★ ★ ★) & Points!")
    quiz_correct_count = 0
    for q_idx, q in enumerate(m["quiz"]):
        st.markdown(f"**Q{q_idx + 1}. {q['q']}**")
        choice = st.radio(
            f"Choose answer for {q['id']}:",
            q["options"],
            index=None,
            key=f"radio_{q['id']}",
            label_visibility="collapsed",
            horizontal=True,
        )
        btn_col, fb_col = st.columns([1.2, 3])
        if btn_col.button("Check Answer ⭐", key=f"btn_{q['id']}"):
            if choice is None:
                fb_col.warning("Pick an answer first, Agent!")
            elif choice == q["answer"]:
                pts, streak, unlocked = record_correct_answer(
                    state, q["id"], base_points=10, label=f"Mission {m['number']} Q{q_idx + 1}"
                )
                st.session_state[f"res_{q['id']}"] = ("ok", f"✅ BOOM! Correct! **+{pts} pts** (🔥 {streak}x streak!)")
                st.toast(f"✅ Correct! +{pts} pts!", icon="⭐")
                if unlocked:
                    celebrate_trophies(unlocked)
            else:
                record_wrong_answer(state)
                st.session_state[f"res_{q['id']}"] = ("err", f"❌ Not quite! Hint: {q['hint']} — Try again!")

        res = st.session_state.get(f"res_{q['id']}")
        if res:
            if res[0] == "ok":
                fb_col.success(res[1])
            else:
                fb_col.error(res[1])

        if q["id"] in state["solved_items"]:
            quiz_correct_count += 1
        st.divider()

    if quiz_correct_count > state["mission_stars"].get(m["id"], 0):
        state["mission_stars"][m["id"]] = quiz_correct_count
        save_progress(state)
        newly = check_and_unlock_achievement_trophies(state)
        celebrate_trophies(newly)
        if quiz_correct_count == 3:
            st.balloons()
            st.success(f"🌟 **MISSION {m['number']} COMPLETE! 3/3 STARS EARNED!**")


@st.fragment
def render_flashcard_trainer() -> None:
    deck_names = list(FLASHCARD_DECKS.keys())
    chosen_deck = st.selectbox("Choose a Flashcard Deck:", deck_names, key="fc_deck_select")
    cards = FLASHCARD_DECKS[chosen_deck]

    if "fc_deck" not in st.session_state or st.session_state.fc_deck != chosen_deck:
        st.session_state.fc_deck = chosen_deck
        st.session_state.fc_idx = 0
        st.session_state.fc_flipped = False

    idx = st.session_state.fc_idx % len(cards)
    card = cards[idx]
    card_id = f"fc_{chosen_deck}_{idx}"
    is_mastered = card_id in state["flashcards_mastered"]

    st.progress(
        (idx + 1) / len(cards),
        text=f"Card {idx + 1} of {len(cards)} • Total Mastered: {len(state['flashcards_mastered'])} / 15 for Trophy",
    )

    if not st.session_state.fc_flipped:
        st.markdown(
            f"""
            <div class="flashcard-box">
                <div style="font-size:0.85rem;font-weight:700;color:#3B82F6;margin-bottom:0.5rem;">FRENCH FRONT {'✅ MASTERED' if is_mastered else ''}</div>
                <div class="flashcard-french">{html.escape(card['front'])}</div>
                <div style="font-size:0.9rem;color:#64748B;">Say it out loud (or click Hear French!), then Flip!</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <div class="flashcard-box flashcard-back">
                <div style="font-size:0.85rem;font-weight:700;color:#059669;margin-bottom:0.5rem;">ENGLISH MEANING & PRONUNCIATION</div>
                <div class="flashcard-english">{html.escape(card['back'])}</div>
                <div class="flashcard-say">🗣️ Say it: {html.escape(card['say'])}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        french_speak_button(card["front"], "🔊 Hear French", f"fc_tts_{chosen_deck}_{idx}")
    if c2.button("🔄 Flip Card", use_container_width=True, key="fc_flip_btn"):
        st.session_state.fc_flipped = not st.session_state.fc_flipped
        st.rerun(scope="fragment")
    if c3.button("✅ I Got It! (+10 pts)", type="primary", use_container_width=True, key="fc_got_btn"):
        if card_id not in state["flashcards_mastered"]:
            state["flashcards_mastered"].append(card_id)
        pts, streak, unlocked = record_correct_answer(
            state, card_id, base_points=10, label=f"Flashcard: {card['front']}"
        )
        unlocked.extend(check_and_unlock_achievement_trophies(state))
        st.toast(f"✅ Card Mastered! +{pts} pts (🔥 {streak}x)", icon="🃏")
        if unlocked:
            celebrate_trophies(unlocked)
        st.session_state.fc_idx = (idx + 1) % len(cards)
        st.session_state.fc_flipped = False
        st.rerun(scope="fragment")
    if c4.button("⏭️ Next Card", use_container_width=True, key="fc_nxt_btn"):
        st.session_state.fc_idx = (idx + 1) % len(cards)
        st.session_state.fc_flipped = False
        st.rerun(scope="fragment")


@st.fragment
def render_memory_match_game() -> None:
    st.caption("Flip 2 cards at a time to match the French word with its English meaning! Earn **+15 pts** per match!")
    pair_pools = {
        "Greetings & Intros": [
            ("Bonjour", "Hello"),
            ("Bonsoir", "Good evening"),
            ("Bonne nuit", "Good night"),
            ("À bientôt", "See you soon"),
            ("Au revoir", "Goodbye"),
            ("Salut", "Hi / Bye"),
        ],
        "Colours": [
            ("rouge", "RED"),
            ("bleu", "BLUE"),
            ("vert", "GREEN"),
            ("jaune", "YELLOW"),
            ("marron", "BROWN"),
            ("blanc", "WHITE"),
        ],
        "Numbers & Days": [
            ("sept", "7"),
            ("huit", "8"),
            ("neuf", "9"),
            ("lundi", "Monday"),
            ("jeudi", "Thursday"),
            ("dimanche", "Sunday"),
        ],
    }
    pool_name = st.selectbox("Choose Memory Match Theme:", list(pair_pools.keys()), key="mm_theme")

    if "mm_pool" not in st.session_state or st.session_state.mm_pool != pool_name:
        st.session_state.mm_pool = pool_name
        cards = []
        for pid, (fr, en) in enumerate(pair_pools[pool_name]):
            cards.append({"pair": pid, "label": f"🇫🇷 {fr}"})
            cards.append({"pair": pid, "label": f"🇬🇧 {en}"})
        random.shuffle(cards)
        st.session_state.mm_cards = cards
        st.session_state.mm_matched = set()
        st.session_state.mm_flipped = []

    if st.button("🔀 Shuffle New Board", key="mm_reset"):
        del st.session_state["mm_pool"]
        st.rerun(scope="fragment")

    cards = st.session_state.mm_cards
    matched = st.session_state.mm_matched
    flipped = st.session_state.mm_flipped

    if len(matched) == len(cards) // 2:
        st.balloons()
        st.success("🎉 **BOARD CLEARED! Amazing memory, Secret Agent!** Click 'Shuffle New Board' to play again!")

    for row in range(3):
        cols = st.columns(4)
        for col_i in range(4):
            idx = row * 4 + col_i
            c = cards[idx]
            is_done = c["pair"] in matched
            is_open = idx in flipped or is_done
            label = f"✅ {c['label']}" if is_done else (c["label"] if is_open else "🕵️ ?")
            if cols[col_i].button(label, key=f"mm_c_{idx}", disabled=is_open, use_container_width=True):
                if len(flipped) == 2:
                    st.session_state.mm_flipped = [idx]
                else:
                    st.session_state.mm_flipped.append(idx)
                    if len(st.session_state.mm_flipped) == 2:
                        i1, i2 = st.session_state.mm_flipped
                        if cards[i1]["pair"] == cards[i2]["pair"]:
                            st.session_state.mm_matched.add(cards[i1]["pair"])
                            st.session_state.mm_flipped = []
                            pts, streak, unlocked = record_correct_answer(
                                state,
                                f"mm_{pool_name}_{cards[i1]['pair']}",
                                base_points=15,
                                label=f"Memory Match ({pool_name})",
                            )
                            st.toast(f"🎯 MATCH! +{pts} pts (🔥 {streak}x)", icon="⚡")
                            if unlocked:
                                celebrate_trophies(unlocked)
                st.rerun(scope="fragment")


@st.fragment
def render_sentence_puzzles() -> None:
    solved_count = len(state.get("puzzles_solved", []))
    st.info(
        f"🧩 **Tap the shuffled word tiles in order!** Solved: **{solved_count} / 7** "
        "(Solve all 7 to unlock the **🧩 Sentence Puzzle Architect Trophy**!)"
    )

    puzzle_titles = [
        f"{'✅' if p['id'] in state['puzzles_solved'] else '⬜'} {p['title']} — \"{p['english']}\""
        for p in SENTENCE_PUZZLES
    ]
    p_idx = st.selectbox(
        "Choose a Sentence Puzzle:", range(len(SENTENCE_PUZZLES)), format_func=lambda i: puzzle_titles[i], key="pz_sel"
    )
    puzzle = SENTENCE_PUZZLES[p_idx]
    tray_key = f"tray_{puzzle['id']}"
    if tray_key not in st.session_state:
        st.session_state[tray_key] = []

    chosen_indices: list[int] = st.session_state[tray_key]
    assembled_words = [puzzle["shuffled"][i] for i in chosen_indices]
    assembled_str = " ".join(assembled_words) if assembled_words else "👆 Tap the French word tiles below..."

    c_en, c_aud = st.columns([3, 1.2])
    c_en.markdown(f"**English Meaning:** *{puzzle['english']}*")
    with c_aud:
        french_speak_button(" ".join(puzzle["correct"]), "🔊 Hear Hint", f"pz_aud_{puzzle['id']}")

    st.markdown(f'<div class="puzzle-tray">{html.escape(assembled_str)}</div>', unsafe_allow_html=True)

    tile_cols = st.columns(len(puzzle["shuffled"]))
    for t_idx, word in enumerate(puzzle["shuffled"]):
        if tile_cols[t_idx].button(
            word,
            key=f"tile_{puzzle['id']}_{t_idx}",
            disabled=(t_idx in chosen_indices),
            use_container_width=True,
        ):
            st.session_state[tray_key].append(t_idx)
            st.rerun(scope="fragment")

    act1, act2, act3 = st.columns(3)
    if act1.button("↩️ Undo Last Tile", use_container_width=True, key=f"pz_undo_{puzzle['id']}"):
        if st.session_state[tray_key]:
            st.session_state[tray_key].pop()
            st.rerun(scope="fragment")
    if act2.button("🔄 Reset Tiles", use_container_width=True, key=f"pz_rst_{puzzle['id']}"):
        st.session_state[tray_key] = []
        st.rerun(scope="fragment")
    if act3.button("✅ Check Sentence (+15 pts!)", type="primary", use_container_width=True, key=f"pz_chk_{puzzle['id']}"):
        if assembled_words == puzzle["correct"]:
            if puzzle["id"] not in state["puzzles_solved"]:
                state["puzzles_solved"].append(puzzle["id"])
            pts, streak, unlocked = record_correct_answer(
                state, f"puzzle_{puzzle['id']}", base_points=15, label=f"Solved {puzzle['title']}"
            )
            unlocked.extend(check_and_unlock_achievement_trophies(state))
            st.balloons()
            st.success(f"🎉 **PERFECT SENTENCE!** `{' '.join(puzzle['correct'])}` (**+{pts} pts** • 🔥 {streak}x!)")
            celebrate_trophies(unlocked)
        else:
            record_wrong_answer(state)
            st.error("❌ Almost! Capital letter goes first, and `?` or `.` goes at the end!")


@st.fragment
def render_exam_sentence_order_item(item: dict) -> None:
    """Smooth clickable word-tile builder for Exam Section 5 (no tedious accent typing!)."""
    tray_key = f"ex_tray_{item['id']}"
    if tray_key not in st.session_state:
        st.session_state[tray_key] = []

    chosen: list[int] = st.session_state[tray_key]
    words = [item["shuffled"][i] for i in chosen]
    display = " ".join(words) if words else "👆 Tap the French word tiles in order..."

    st.markdown(f"**{item['label']}** Put in order:")
    st.markdown(f'<div class="puzzle-tray">{html.escape(display)}</div>', unsafe_allow_html=True)

    cols = st.columns(len(item["shuffled"]) + 2)
    for t_idx, w in enumerate(item["shuffled"]):
        if cols[t_idx].button(w, key=f"extile_{item['id']}_{t_idx}", disabled=(t_idx in chosen), use_container_width=True):
            st.session_state[tray_key].append(t_idx)
            st.rerun(scope="fragment")
    if cols[-2].button("↩️", key=f"exundo_{item['id']}", help="Undo last word", use_container_width=True):
        if st.session_state[tray_key]:
            st.session_state[tray_key].pop()
            st.rerun(scope="fragment")
    if cols[-1].button("🔄", key=f"exrst_{item['id']}", help="Reset tiles", use_container_width=True):
        st.session_state[tray_key] = []
        st.rerun(scope="fragment")


def _grade_writing_item(item: dict, text: str) -> bool:
    t = text.strip().lower()
    if len(t) < 6:
        return False
    ctype = item["check_type"]
    if ctype == "name":
        return "je m'appelle" in t or "je m’appelle" in t
    if ctype == "age":
        return ("j'ai" in t or "j’ai" in t) and "ans" in t
    if ctype == "name_and_age":
        has_name = "m'appelle" in t or "m’appelle" in t
        has_age = ("j'ai" in t or "j’ai" in t) and "ans" in t
        return has_name and has_age
    if ctype == "feeling":
        return any(k in t for k in ["ça va", "ca va", "comme ci"])
    if ctype == "birthday":
        return "anniversaire" in t and any(m in t for m in FRENCH_MONTHS_LOWER)
    if ctype == "exact_keywords":
        return all(kw in t for kw in item.get("keywords", []))
    return False


# ---------------------------------------------------------------------------
# PAGE 1: HQ & MISSION TRACKER
# ---------------------------------------------------------------------------
if page == "🏠 HQ & Mission Tracker":
    st.subheader("🎯 Your Mission Checklist")
    st.caption("Complete each mission to earn stars (★ ★ ★), rack up points, and unlock all 15 Trophies!")

    col_left, col_right = st.columns([1.35, 1])

    with col_left:
        for m in MISSIONS:
            stars = state["mission_stars"].get(m["id"], 0)
            star_str = "★ " * stars + "☆ " * (3 - stars)
            status_icon = "✅" if stars > 0 else "⬜"
            st.markdown(f"{status_icon} **Mission {m['number']}: {m['title']}** *({m['subtitle']})* — `{star_str.strip()}`")

        trap_icon = "✅" if state.get("trap_done") else "⬜"
        st.markdown(f"{trap_icon} **Trap Sheet Review:** Accents & Ninja Silent Letters — Best Drill: `{state.get('trap_best_score', 0)} / 8`")

        cards_n = len(state.get("flashcards_mastered", []))
        puzz_n = len(state.get("puzzles_solved", []))
        cards_icon = "✅" if (cards_n >= 10 and puzz_n >= 4) else "⬜"
        st.markdown(f"{cards_icon} **Cards & Puzzles:** `{cards_n}` Flashcards mastered • `{puzz_n} / 7` Sentence Puzzles solved")

        papers_passed = sum(1 for p in state.get("papers", {}).values() if p.get("passed"))
        p_icon = "✅" if papers_passed >= 5 else ("🟡" if papers_passed > 0 else "⬜")
        st.markdown(f"{p_icon} **5 Official Practice Exam Papers:** `{papers_passed} / 5` Papers Passed")

    with col_right:
        render_id_card_preview()
        if not state.get("id_card_saved"):
            st.info("👉 Go to **🎯 Training Missions → Mission 1** to customize your Agent ID Card and earn your first Trophy!")

    st.divider()
    st.subheader("🔐 The 3 'Secret French Rules'")
    rule_cols = st.columns(3)
    for col, rule in zip(rule_cols, SECRET_RULES):
        with col:
            examples_html = "<br>".join(f"• <code>{html.escape(ex)}</code>" for ex in rule["examples"])
            st.markdown(
                f"""
                <div class="rule-card">
                    <div style="font-weight:800;font-size:1.05rem;color:#1E293B;margin-bottom:0.4rem;">{rule['title']}</div>
                    <div style="font-size:0.92rem;color:#334155;margin-bottom:0.5rem;">{rule['summary']}</div>
                    <div style="font-size:0.86rem;color:#0F172A;">{examples_html}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.divider()
    st.subheader("🗓️ 4-Day Zero-Stress Study Plan")
    plan_cols = st.columns(4)
    for col, day in zip(plan_cols, STUDY_PLAN):
        with col:
            st.markdown(f"**{day['day']}**")
            st.caption(day["burst1"])
            st.caption(day["burst2"])


# ---------------------------------------------------------------------------
# PAGE 2: TRAINING MISSIONS (1–6)
# ---------------------------------------------------------------------------
elif page == "🎯 Training Missions (1–6)":
    mission_labels = [f"{m['emoji']} Mission {m['number']}: {m['title']}" for m in MISSIONS]
    selected_idx = st.selectbox(
        "Select a Training Mission (Do 1 or 2 per 10–15 minute burst!):",
        range(len(MISSIONS)),
        format_func=lambda i: mission_labels[i],
    )
    m = MISSIONS[selected_idx]
    stars = state["mission_stars"].get(m["id"], 0)
    st.markdown(
        f"## {m['emoji']} Mission {m['number']}: {m['title']} — *{m['subtitle']}* &nbsp; `{'★ ' * stars + '☆ ' * (3 - stars)}`"
    )

    if coach_mode:
        st.markdown(
            f'<div class="coach-box"><b>👨‍🏫 How to Explain It in English:</b><br>{m["coach_explain"]}</div>',
            unsafe_allow_html=True,
        )

    tab_learn, tab_game, tab_quiz = st.tabs(
        ["1️⃣ Explain & Hear It (Native French Audio)", "2️⃣ Memory Tricks & 2-Min Game", "3️⃣ Quick Agent Check (+Points!)"]
    )

    with tab_learn:
        if m["id"] == "m1":
            for idx, item in enumerate(m["vocab"]):
                c1, c2, c3 = st.columns([2.1, 2.5, 1.2])
                with c1:
                    st.markdown(f"**{item['topic']}**")
                    st.markdown(f"🇫🇷 `{item['french']}`")
                    st.caption(f"🔍 Clue: {item['clue']}")
                with c2:
                    st.markdown(f"💬 **Answer:** `{item['answer']}`")
                    st.caption(f"🗣️ Say it: *{item['pronunciation']}*")
                with c3:
                    french_speak_button(item["tts"], "🔊 Hear French", f"m1_{idx}")
                st.divider()

        elif m["id"] == "m3":
            st.markdown("#### Chunk 1: Numbers 0 to 5")
            for idx, item in enumerate(m["vocab"][:6]):
                c1, c2, c3, c4 = st.columns([0.55, 1.3, 2.7, 1.2])
                c1.markdown(f"### `{item['digit']}`")
                c2.markdown(f"### **{item['french']}**")
                c3.markdown(f"🗣️ *{item['pronunciation']}* — {item['hook']}")
                with c4:
                    french_speak_button(item["french"], "🔊 Hear", f"m3_{idx}")
            st.divider()
            st.markdown("#### Chunk 2: Numbers 6 to 10")
            for idx, item in enumerate(m["vocab"][6:], start=6):
                c1, c2, c3, c4 = st.columns([0.55, 1.3, 2.7, 1.2])
                c1.markdown(f"### `{item['digit']}`")
                c2.markdown(f"### **{item['french']}**")
                c3.markdown(f"🗣️ *{item['pronunciation']}* — {item['hook']}")
                with c4:
                    french_speak_button(item["french"], "🔊 Hear", f"m3_{idx}")

        elif m["id"] == "m6":
            cols = st.columns(3)
            for idx, item in enumerate(m["vocab"]):
                with cols[idx % 3]:
                    st.markdown(
                        f"""
                        <div class="colour-swatch" style="background:{item['hex']};color:{item['text_hex']};">
                            <div style="font-size:1.3rem;">{item['french']}</div>
                            <div style="font-size:0.88rem;opacity:0.92;">{item['english']} • <i>{item['pronunciation']}</i></div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
                    st.caption(item["hook"])
                    french_speak_button(item["french"], f"🔊 {item['french']}", f"m6_{idx}")

        else:
            for idx, item in enumerate(m["vocab"]):
                boss_tag = " ⭐ **BOSS SPELLER**" if item.get("boss") else ""
                c1, c2, c3, c4 = st.columns([1.6, 1.3, 2.6, 1.2])
                c1.markdown(f"### **{item['french']}**{boss_tag}")
                c2.markdown(f"**{item['english']}**")
                c3.markdown(f"🗣️ *{item['pronunciation']}*  \n💡 {item['hook']}")
                with c4:
                    french_speak_button(item["french"], "🔊 Hear", f"{m['id']}_{idx}")
                st.divider()

    with tab_game:
        st.markdown("#### 🧠 Secret Agent Memory Tricks")
        for trick in m["memory_tricks"]:
            st.markdown(f"- {trick}")

        st.markdown(
            f'<div class="game-box"><b>🎮 {m["active_game"]["title"]}</b><br>{m["active_game"]["instructions"]}</div>',
            unsafe_allow_html=True,
        )

        if m["id"] == "m1":
            with st.form("agent_id_form"):
                c1, c2 = st.columns(2)
                new_name = c1.text_input("1. Je m'appelle (Your Name):", value=state.get("agent_name", ""))
                new_age = c2.text_input("2. J'ai ___ ans (Hint: neuf = 9!):", value=state.get("agent_age", "neuf"))
                c3, c4, c5 = st.columns(3)
                new_bday = c3.text_input("3a. Birthday Day (number):", value=str(state.get("birthday_day", "5")))
                current_m = state.get("birthday_month", "mai")
                m_idx = FRENCH_MONTHS_LOWER.index(current_m) if current_m in FRENCH_MONTHS_LOWER else 4
                new_bmonth = c4.selectbox("3b. Birthday Month (French):", FRENCH_MONTHS_LOWER, index=m_idx)
                feelings = ["Ça va très bien", "Ça va bien", "Comme ci, comme ça", "Ça va mal"]
                cur_f = state.get("feeling_today", feelings[0])
                f_idx = feelings.index(cur_f) if cur_f in feelings else 0
                new_feeling = c5.selectbox("4. Aujourd'hui (today):", feelings, index=f_idx)
                submitted_id = st.form_submit_button("💾 Save Official Agent ID Card (+20 pts!)", type="primary")

            if submitted_id:
                state["agent_name"] = new_name.strip() or "Agent"
                state["agent_age"] = new_age.strip() or "neuf"
                state["birthday_day"] = new_bday.strip() or "5"
                state["birthday_month"] = new_bmonth
                state["feeling_today"] = new_feeling
                state["id_card_saved"] = True
                pts, _, unlocked = record_correct_answer(
                    state, "id_card_mission1", base_points=20, label="Saved Secret Agent ID Card"
                )
                unlocked.extend(check_and_unlock_achievement_trophies(state))
                st.toast(f"🪪 Agent ID Card Saved! +{pts} pts!", icon="⭐")
                celebrate_trophies(unlocked)
                st.rerun()

            render_id_card_preview()
        else:
            render_mission_active_game(m)

    with tab_quiz:
        render_mission_quiz(m)


# ---------------------------------------------------------------------------
# PAGE 3: TRAP SHEET & RAPID-FIRE DRILL
# ---------------------------------------------------------------------------
elif page == "⚠️ Trap Sheet & Drill":
    st.markdown("## ⚠️ The Spelling & Accent 'Trap Sheet'")
    st.caption("Do a quick 3-minute review right before taking an Exam Paper (and on exam morning!)")

    t1, t2 = st.tabs(["📖 3 Trap Zones Cheat Sheet", "🎯 Rapid-Fire Trap Drill (+Points & Trophy!)"])

    with t1:
        st.markdown("### 🎩 Trap Zone 1: Words Wearing 'Hats' (Accents)")
        for idx, item in enumerate(TRAP_ZONES["zone1_hats"]):
            c1, c2, c3, c4 = st.columns([1.4, 1.1, 2.6, 1.1])
            c1.markdown(f"**`{item['correct']}`**")
            c2.markdown(item["meaning"])
            c3.caption(item["watch"])
            with c4:
                french_speak_button(item["correct"], "🔊 Hear", f"trap_{idx}")

        st.divider()
        st.markdown("### 🔄 Trap Zone 2: Flipped Letters (English vs. French)")
        for item in TRAP_ZONES["zone2_flips"]:
            c1, c2, c3 = st.columns([2, 1.3, 2.7])
            c1.markdown(f"**`{item['correct']}`**")
            c2.markdown(f"~~{item['mistake']}~~")
            c3.caption(item["rule"])

        st.divider()
        st.markdown("### 🥷 Trap Zone 3: Ninja Silent Letters (Write Them, Don't Say Them!)")
        for item in TRAP_ZONES["zone3_ninjas"]:
            st.markdown(f"- **{item['topic']}:** `{item['words']}`")

    with t2:
        st.info("🎯 **Mission Goal:** Score **6 out of 8** or higher to unlock the **🥷 Ninja Letter & Hat Master Trophy**!")
        with st.form("trap_drill_form"):
            answers = {}
            for idx, q in enumerate(TRAP_DRILL_QUESTIONS):
                answers[q["id"]] = st.radio(
                    f"**{idx + 1}. {q['clue']}**",
                    q["options"],
                    index=None,
                    horizontal=True,
                    key=f"td_radio_{q['id']}",
                )
            submitted_td = st.form_submit_button("⚡ Check All Traps & Collect Points!", type="primary")

        if submitted_td:
            score = 0
            total_pts_earned = 0
            all_unlocked = []
            for q in TRAP_DRILL_QUESTIONS:
                ans = answers[q["id"]]
                if ans == q["answer"]:
                    score += 1
                    pts, _, unlocked = record_correct_answer(
                        state, q["id"], base_points=10, label=f"Trap Drill: {q['answer']}"
                    )
                    total_pts_earned += pts
                    all_unlocked.extend(unlocked)
                else:
                    record_wrong_answer(state)

            state["trap_done"] = True
            if score > state.get("trap_best_score", 0):
                state["trap_best_score"] = score
            save_progress(state)
            all_unlocked.extend(check_and_unlock_achievement_trophies(state))

            if score >= 6:
                st.success(f"🔥 **AWESOME! You scored {score} / 8!** (+{total_pts_earned} pts earned!)")
            else:
                st.warning(f"💪 **You scored {score} / 8** (+{total_pts_earned} pts). Review the Trap Zones and try again to hit 6/8!")

            with st.expander("🔍 See Trap Drill Breakdown", expanded=True):
                for q in TRAP_DRILL_QUESTIONS:
                    picked = answers[q["id"]]
                    if picked == q["answer"]:
                        st.markdown(f"✅ **{q['clue']}** → `{q['answer']}`")
                    else:
                        st.markdown(f"❌ **{q['clue']}** — You picked `{picked or 'nothing'}`, correct is **`{q['answer']}`**")

            celebrate_trophies(all_unlocked)


# ---------------------------------------------------------------------------
# PAGE 4: FLASHCARDS, MEMORY MATCH & SENTENCE PUZZLES
# ---------------------------------------------------------------------------
elif page == "🃏 Flashcards, Match & Puzzles":
    st.markdown("## 🃏 Hands-On Flashcards, Memory Match & Sentence Puzzles")
    tab_fc, tab_mm, tab_pz = st.tabs(
        ["🃏 Flip Flashcards (4 Decks)", "🧠 Memory Match Game", "🧩 Sentence Puzzle Strips (7 Puzzles)"]
    )
    with tab_fc:
        render_flashcard_trainer()
    with tab_mm:
        render_memory_match_game()
    with tab_pz:
        render_sentence_puzzles()


# ---------------------------------------------------------------------------
# PAGE 5: 5 COMPLETE 40-MARK EXAMINATION PAPERS
# ---------------------------------------------------------------------------
elif page == "📝 5 Practice Exam Papers":
    st.markdown("## 📝 Year 4 French Mid-Year Examination Booklet (5 Papers • 40 Marks Each)")

    # --- LIVE EXAMINATION SCORE TRACKER ---
    with st.expander("📊 Examination Score Tracker (Papers 1–5)", expanded=True):
        t_cols = st.columns(5)
        for col, p in zip(t_cols, EXAM_PAPERS):
            rec = state.get("papers", {}).get(p["id"])
            with col:
                if rec:
                    badge = "✅ PASSED" if rec["passed"] else "💪 RETRY"
                    st.metric(
                        label=f"Paper {p['number']}",
                        value=f"{rec['best']} / 40",
                        delta=f"{rec['pct']}% • {badge}",
                    )
                    st.caption(f"📅 {rec['date']} • {p['focus']}")
                else:
                    st.metric(label=f"Paper {p['number']}", value="— / 40", delta="Not taken")
                    st.caption(p["focus"])

    paper_idx = st.selectbox(
        "Choose an Examination Paper to Take:",
        range(len(EXAM_PAPERS)),
        format_func=lambda i: (
            f"{'✅' if state.get('papers', {}).get(EXAM_PAPERS[i]['id'], {}).get('passed') else '📝'} "
            f"{EXAM_PAPERS[i]['title']} (40 Marks)"
        ),
    )
    paper = EXAM_PAPERS[paper_idx]
    pid = paper["id"]

    st.markdown(f"### 📄 {paper['title']}")
    st.caption("All 7 official exam sections • Complete each tab at your own pace, then click **🏁 Grade Paper & Claim Trophy!**")

    sec_tabs = st.tabs(
        [
            "1️⃣ MC (8)",
            "2️⃣ T/F & Colours (6)",
            "3️⃣ Matching (7)",
            "4️⃣ Spelling (6)",
            "5️⃣ Ordering (5)",
            "6️⃣ Blanks (6)",
            "7️⃣ Writing (2)",
            "🏁 Grade & Trophy",
        ]
    )

    # --- SECTION 1: MULTIPLE CHOICE (8 marks) ---
    with sec_tabs[0]:
        st.markdown("#### Section 1: Multiple Choice (8 Marks)")
        for item in paper["sec1_mc"]:
            st.radio(
                f"**{item['q']}**",
                item["options"],
                index=None,
                horizontal=True,
                key=f"ans_{item['id']}",
            )

    # --- SECTION 2: TRUE OR FALSE — READING & VISUAL COLOUR CHECK (6 marks) ---
    with sec_tabs[1]:
        st.markdown("#### Section 2: True or False — Reading & Visual Check (6 Marks)")
        for idx, item in enumerate(paper["sec2_tf"], start=1):
            if "colour_hex" in item:
                st.markdown(
                    f"""
                    <div style="display:flex;align-items:center;margin:0.5rem 0;">
                        <span class="exam-colour-box" style="background:{item['colour_hex']};"></span>
                        <div>
                            <div style="font-weight:800;font-size:1.05rem;">{idx}. 🇫🇷 {html.escape(item['text'])}</div>
                            <div style="color:#475569;font-size:0.93rem;">🔎 Statement: {html.escape(item['statement'])}</div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(f"**{idx}.** 🇫🇷 {item['text']}  \n🔎 *Statement:* {item['statement']}")

            st.radio(
                f"TF {item['id']}",
                ["TRUE", "FALSE"],
                index=None,
                horizontal=True,
                key=f"ans_{item['id']}",
                label_visibility="collapsed",
            )
            st.divider()

    # --- SECTION 3: MATCHING (7 marks) ---
    with sec_tabs[2]:
        st.markdown("#### Section 3: Matching (7 Marks)")
        opts = ["-- Select English Translation --"] + paper["sec3_match"]["options"]
        for item in paper["sec3_match"]["items"]:
            c1, c2 = st.columns([1.4, 2])
            c1.markdown(f"**{item['french']}**")
            c2.selectbox(
                f"Match {item['id']}",
                opts,
                key=f"ans_{item['id']}",
                label_visibility="collapsed",
            )

    # --- SECTION 4: CIRCLE THE CORRECT SPELLING (6 marks) + STRETCH BREAK ---
    with sec_tabs[3]:
        st.markdown(
            """
            <div class="stretch-banner">
                🤸‍♂️ HALFWAY STRETCH BREAK! Stand up, shake out your hands, do 5 jumping jacks, sip some water, then smash Sections 4–7!
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("#### Section 4: Circle the Correct Spelling (6 Marks)")
        for item in paper["sec4_spell"]:
            st.radio(
                f"**{item['clue']}**",
                item["options"],
                index=None,
                horizontal=True,
                key=f"ans_{item['id']}",
            )

    # --- SECTION 5: SENTENCE ORDERING (5 marks — CLICKABLE WORD TILES!) ---
    with sec_tabs[4]:
        st.markdown("#### Section 5: Sentence Ordering (5 Marks — Tap the French Word Tiles!)")
        st.caption("No frustrating typing needed—just tap the shuffled French words in the right order!")
        for item in paper["sec5_order"]:
            render_exam_sentence_order_item(item)
            st.divider()

    # --- SECTION 6: FILL IN THE BLANKS (6 marks — LIVE WORD BANK!) ---
    with sec_tabs[5]:
        st.markdown("#### Section 6: Fill in the Blanks (6 Marks)")
        used_words = {
            st.session_state.get(f"ans_{it['id']}")
            for it in paper["sec6_blanks"]["items"]
            if st.session_state.get(f"ans_{it['id']}") in paper["sec6_blanks"]["word_bank"]
        }
        wb_html = "".join(
            f'<span class="wordbank-pill {"wordbank-used" if w in used_words else ""}">{html.escape(w)}</span>'
            for w in paper["sec6_blanks"]["word_bank"]
        )
        st.markdown(f"**WORD BANK (crosses out automatically as you pick!):**<br>{wb_html}", unsafe_allow_html=True)
        st.write("")
        wb_opts = ["-- Pick Word --"] + paper["sec6_blanks"]["word_bank"]
        for item in paper["sec6_blanks"]["items"]:
            c1, c2, c3 = st.columns([2, 1.5, 1.5])
            c1.markdown(f"**{item['before']}**")
            c2.selectbox(
                f"Blank {item['id']}",
                wb_opts,
                key=f"ans_{item['id']}",
                label_visibility="collapsed",
            )
            c3.markdown(f"**{item['after']}**")

    # --- SECTION 7: SHORT FRENCH WRITING (2 marks) ---
    with sec_tabs[6]:
        st.markdown("#### Section 7: Short French Writing (2 Marks)")
        st.info("💡 **Need a French Letter Hat?** Copy-paste any accent: `é`  `è`  `â`  `ô`  `û`  `ç`  `À`")
        for item in paper["sec7_writing"]:
            st.text_input(
                f"**{item['prompt']}**",
                placeholder=item["placeholder"],
                key=f"ans_{item['id']}",
            )

    # --- TAB 8: GRADE FULL PAPER & CLAIM TROPHY! ---
    with sec_tabs[7]:
        st.markdown(f"### 🏁 Ready to Grade {paper['title']}?")

        # Show live answered count so he doesn't accidentally leave a section blank
        n_s1 = sum(1 for it in paper["sec1_mc"] if st.session_state.get(f"ans_{it['id']}") is not None)
        n_s2 = sum(1 for it in paper["sec2_tf"] if st.session_state.get(f"ans_{it['id']}") is not None)
        n_s3 = sum(1 for it in paper["sec3_match"]["items"] if st.session_state.get(f"ans_{it['id']}") in paper["sec3_match"]["options"])
        n_s4 = sum(1 for it in paper["sec4_spell"] if st.session_state.get(f"ans_{it['id']}") is not None)
        n_s5 = sum(1 for it in paper["sec5_order"] if len(st.session_state.get(f"ex_tray_{it['id']}", [])) > 0)
        n_s6 = sum(1 for it in paper["sec6_blanks"]["items"] if st.session_state.get(f"ans_{it['id']}") in paper["sec6_blanks"]["word_bank"])
        n_s7 = sum(1 for it in paper["sec7_writing"] if bool((st.session_state.get(f"ans_{it['id']}") or "").strip()))

        total_answered = n_s1 + n_s2 + n_s3 + n_s4 + n_s5 + n_s6 + n_s7
        st.progress(total_answered / 40, text=f"Answered: {total_answered} / 40 questions across all 7 sections")
        st.caption(
            f"Sec 1: {n_s1}/8 • Sec 2: {n_s2}/6 • Sec 3: {n_s3}/7 • Sec 4: {n_s4}/6 • "
            f"Sec 5: {n_s5}/5 • Sec 6: {n_s6}/6 • Sec 7: {n_s7}/2"
        )

        if st.button(f"🏆 Grade Full Paper {paper['number']} & Claim My Points + Trophy!", type="primary", use_container_width=True):
            sec_scores = {"S1": 0, "S2": 0, "S3": 0, "S4": 0, "S5": 0, "S6": 0, "S7": 0}
            mistakes: list[str] = []
            pts_earned = 0
            unlocked_all: list[dict] = []

            # Sec 1
            for it in paper["sec1_mc"]:
                ans = st.session_state.get(f"ans_{it['id']}")
                if ans == it["answer"]:
                    sec_scores["S1"] += 1
                    p, _, u = record_correct_answer(state, it["id"], 8, f"Paper {paper['number']} S1")
                    pts_earned += p
                    unlocked_all.extend(u)
                else:
                    record_wrong_answer(state)
                    mistakes.append(f"**Sec 1 — {it['q']}** → Correct: `{it['answer']}` (You picked: `{ans or 'blank'}`)")

            # Sec 2
            for idx, it in enumerate(paper["sec2_tf"], start=1):
                ans = st.session_state.get(f"ans_{it['id']}")
                if ans == it["answer"]:
                    sec_scores["S2"] += 1
                    p, _, u = record_correct_answer(state, it["id"], 8, f"Paper {paper['number']} S2")
                    pts_earned += p
                    unlocked_all.extend(u)
                else:
                    record_wrong_answer(state)
                    mistakes.append(f"**Sec 2 Q{idx}** ({it['text']}) → Correct: `{it['answer']}` — *{it['note']}*")

            # Sec 3
            for it in paper["sec3_match"]["items"]:
                ans = st.session_state.get(f"ans_{it['id']}")
                if ans == it["answer"]:
                    sec_scores["S3"] += 1
                    p, _, u = record_correct_answer(state, it["id"], 8, f"Paper {paper['number']} S3")
                    pts_earned += p
                    unlocked_all.extend(u)
                else:
                    record_wrong_answer(state)
                    mistakes.append(f"**Sec 3 — {it['french']}** → Correct: `{it['answer']}`")

            # Sec 4
            for it in paper["sec4_spell"]:
                ans = st.session_state.get(f"ans_{it['id']}")
                if ans == it["answer"]:
                    sec_scores["S4"] += 1
                    p, _, u = record_correct_answer(state, it["id"], 10, f"Paper {paper['number']} S4")
                    pts_earned += p
                    unlocked_all.extend(u)
                else:
                    record_wrong_answer(state)
                    mistakes.append(f"**Sec 4 — {it['clue']}** → Correct spelling: `{it['answer']}`")

            # Sec 5
            for it in paper["sec5_order"]:
                chosen = st.session_state.get(f"ex_tray_{it['id']}", [])
                built = [it["shuffled"][i] for i in chosen]
                if built == it["correct"]:
                    sec_scores["S5"] += 1
                    p, _, u = record_correct_answer(state, it["id"], 12, f"Paper {paper['number']} S5")
                    pts_earned += p
                    unlocked_all.extend(u)
                else:
                    record_wrong_answer(state)
                    mistakes.append(f"**Sec 5 Q{it['label']}** → Correct order: `{' '.join(it['correct'])}`")

            # Sec 6
            for it in paper["sec6_blanks"]["items"]:
                ans = st.session_state.get(f"ans_{it['id']}")
                if ans == it["answer"]:
                    sec_scores["S6"] += 1
                    p, _, u = record_correct_answer(state, it["id"], 8, f"Paper {paper['number']} S6")
                    pts_earned += p
                    unlocked_all.extend(u)
                else:
                    record_wrong_answer(state)
                    mistakes.append(f"**Sec 6 — {it['before']} ___ {it['after']}** → Correct: `{it['answer']}`")

            # Sec 7
            for it in paper["sec7_writing"]:
                ans = st.session_state.get(f"ans_{it['id']}", "")
                if _grade_writing_item(it, ans):
                    sec_scores["S7"] += 1
                    p, _, u = record_correct_answer(state, it["id"], 15, f"Paper {paper['number']} S7")
                    pts_earned += p
                    unlocked_all.extend(u)
                else:
                    record_wrong_answer(state)
                    mistakes.append(f"**Sec 7 — {it['prompt']}** → Model answer: `{it['model']}`")

            total_score = sum(sec_scores.values())
            rank_label, passed, exam_trophies = record_paper_result(
                state, pid, paper["title"], total_score, paper["total_marks"]
            )
            unlocked_all.extend(exam_trophies)

            # Display official score breakdown
            m_cols = st.columns(8)
            m_cols[0].metric("Sec 1", f"{sec_scores['S1']}/8")
            m_cols[1].metric("Sec 2", f"{sec_scores['S2']}/6")
            m_cols[2].metric("Sec 3", f"{sec_scores['S3']}/7")
            m_cols[3].metric("Sec 4", f"{sec_scores['S4']}/6")
            m_cols[4].metric("Sec 5", f"{sec_scores['S5']}/5")
            m_cols[5].metric("Sec 6", f"{sec_scores['S6']}/6")
            m_cols[6].metric("Sec 7", f"{sec_scores['S7']}/2")
            m_cols[7].metric("TOTAL", f"{total_score}/40")

            if passed:
                st.balloons()
                st.success(f"🎉 **YOU PASSED PAPER {paper['number']}!** Score: **{total_score} / 40 ({round(total_score/40*100)}%)** • **+{pts_earned} Agent Points Earned!**")
                st.markdown(f"### 🏆 Rank: {rank_label}")
            else:
                st.warning(f"💪 **Good effort!** Score: **{total_score} / 40** (+{pts_earned} Agent pts). Score 22+ to pass and earn your Exam Trophy!")

            celebrate_trophies(unlocked_all)

            if mistakes:
                with st.expander(f"🔍 Review {len(mistakes)} Missed Question(s) Together", expanded=True):
                    for mk in mistakes:
                        st.markdown(f"- ❌ {mk}")
            else:
                st.success("🌟 **FLAWLESS 40 / 40! ZERO MISTAKES! YOU ARE A FRENCH LEGEND!**")


# ---------------------------------------------------------------------------
# PAGE 6: TROPHY ROOM (15 COLLECTIBLE TROPHIES!)
# ---------------------------------------------------------------------------
elif page == "🏆 Trophy Room":
    unlocked_count = len(state.get("trophies", {}))
    st.markdown(f"## 🏆 Secret Agent Trophy Room — {unlocked_count} / {len(TROPHIES)} Unlocked!")
    st.caption("Every unlocked trophy gives **+25 Bonus Points**! Collect Exam Rank Trophies, Mission Shields, Skill Trophies, and Ultimate Crowns!")
    st.progress(unlocked_count / len(TROPHIES))

    with st.expander("🔄 Reset Achievements / Start Fresh (Coach Controls)", expanded=False):
        st.caption("Use these controls to reset trophies so your brother can earn them again, or wipe all progress for a brand-new run.")
        c_r1, c_r2 = st.columns(2)
        with c_r1:
            confirm_t = st.checkbox("Confirm reset trophies only", key="confirm_reset_trophies_room")
            if st.button("🏆 Reset Achievements & Trophies Only", disabled=not confirm_t, use_container_width=True):
                st.session_state.progress = reset_trophies_only(state)
                st.toast("🏆 All achievements & trophies cleared!", icon="🔄")
                st.rerun()
        with c_r2:
            confirm_all = st.checkbox("Confirm full reset (everything)", key="confirm_reset_all_room")
            if st.button("🗑️ Reset ALL Progress, Points & Exams", disabled=not confirm_all, use_container_width=True):
                st.session_state.clear()
                st.session_state.progress = reset_progress()
                st.toast("🔄 Everything reset! Ready for a fresh run.", icon="🔄")
                st.rerun()

    cols = st.columns(3)
    for idx, t in enumerate(TROPHIES):
        is_unlocked = t["id"] in state.get("trophies", {})
        date_str = state["trophies"].get(t["id"], "")
        svg_html = trophy_svg(t["icon"], t["tier"], is_unlocked)
        card_cls = "trophy-unlocked" if is_unlocked else "trophy-locked"
        footer = (
            f"<div style='font-size:0.76rem;color:#B45309;font-weight:700;'>✅ Unlocked {date_str}</div>"
            if is_unlocked
            else f"<div style='font-size:0.78rem;color:#64748B;'>🔒 {html.escape(t['how_to_unlock'])}</div>"
        )

        with cols[idx % 3]:
            st.markdown(
                f"""
                <div class="trophy-card {card_cls}">
                    <span class="trophy-cat">{html.escape(t['category'])}</span>
                    <div>{svg_html}</div>
                    <div class="trophy-title">{html.escape(t['name'])}</div>
                    <div class="trophy-desc">{html.escape(t['description'])}</div>
                    {footer}
                </div>
                """,
                unsafe_allow_html=True,
            )


# ---------------------------------------------------------------------------
# PAGE 7: COACH'S PLAYBOOK
# ---------------------------------------------------------------------------
elif page == "📋 Coach's Playbook":
    st.markdown("## 📋 Coach's Playbook (For Big Brother / Sister)")
    st.caption("How to coach your 9-year-old brother so learning French feels like an exciting game—not a chore.")

    st.markdown("### ⚡ 5 Golden Rules for Super-Focus Study Sessions")
    for title, desc in COACH_RULES:
        st.markdown(f"- **{title}:** {desc}")

    st.divider()
    st.markdown("### 🎯 What 6 Question Types Will Be on His Real Exam?")
    for qtype, qdesc in EXAM_FORMATS:
        st.markdown(f"- **{qtype}:** {qdesc}")

    st.divider()
    st.markdown("### ☀️ Exam Morning Pep Talk (For the Big Day!)")
    st.success(
        'Keep exam morning calm and positive! Do a quick 2-minute flashcard warm-up on just 5 words he knows super well '
        'so he starts the day feeling confident and proud. Remind him: **"You\'ve got your Ninja Letters and Letter Hats locked in—go crush it, Secret Agent!"**'
    )

    st.divider()
    with st.expander("🔑 Coach's Quick Answer Key (All 5 Practice Papers — Keep Hidden During Tests!)"):
        for p in EXAM_PAPERS:
            st.markdown(f"#### {p['title']} (40 Marks)")
            s1 = " | ".join(f"{i+1}. {it['answer']}" for i, it in enumerate(p["sec1_mc"]))
            s2 = " | ".join(f"{i+1}. {it['answer']}" for i, it in enumerate(p["sec2_tf"]))
            s3 = " | ".join(f"{it['french']}→{it['answer']}" for it in p["sec3_match"]["items"])
            s4 = " | ".join(f"{it['clue']}→`{it['answer']}`" for it in p["sec4_spell"])
            s5 = " | ".join(f"{it['label']} `{' '.join(it['correct'])}`" for it in p["sec5_order"])
            s6 = " | ".join(f"{i+1}. `{it['answer']}`" for i, it in enumerate(p["sec6_blanks"]["items"]))
            st.markdown(f"- **Sec 1 (MC):** {s1}")
            st.markdown(f"- **Sec 2 (T/F):** {s2}")
            st.markdown(f"- **Sec 3 (Match):** {s3}")
            st.markdown(f"- **Sec 4 (Spell):** {s4}")
            st.markdown(f"- **Sec 5 (Order):** {s5}")
            st.markdown(f"- **Sec 6 (Blanks):** {s6}")
            st.divider()

    st.markdown("### ⚙️ Coach Controls")
    cc1, cc2 = st.columns(2)
    with cc1:
        if st.button("🏆 Reset Achievements & Trophies Only", type="secondary", use_container_width=True):
            st.session_state.progress = reset_trophies_only(state)
            st.toast("🏆 Achievements & trophies reset!", icon="🔄")
            st.rerun()
    with cc2:
        if st.button("🗑️ Reset ALL Progress, Points & Exams", type="secondary", use_container_width=True):
            st.session_state.clear()
            st.session_state.progress = reset_progress()
            st.toast("Progress reset! Ready for a fresh Secret Agent run.", icon="🔄")
            st.rerun()
