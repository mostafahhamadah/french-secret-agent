"""
Custom UI styling, crisp SVG trophy renderer (15 collectible trophies),
Top Agent HUD, celebratory feedback, and instant native French neural MP3 playback.
"""

from __future__ import annotations

import html
import streamlit as st

from audio_manager import get_audio_bytes
from data import TROPHIES
from storage import get_agent_rank


def inject_custom_css() -> None:
    st.markdown(
        """
        <style>
        .block-container {
            padding-top: 1.1rem;
            padding-bottom: 2.5rem;
            max-width: 1140px;
        }
        .agent-hud {
            background: linear-gradient(135deg, #0F172A 0%, #312E81 55%, #1D4ED8 100%);
            color: #FFFFFF;
            padding: 1rem 1.4rem;
            border-radius: 16px;
            margin-bottom: 1.1rem;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.22);
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
        }
        .hud-title {
            font-size: 1.35rem;
            font-weight: 800;
            letter-spacing: 0.2px;
            margin: 0;
        }
        .hud-sub {
            font-size: 0.9rem;
            color: #CBD5E1;
            margin-top: 2px;
        }
        .hud-pills {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            align-items: center;
        }
        .hud-pill {
            background: rgba(255, 255, 255, 0.14);
            border: 1px solid rgba(255, 255, 255, 0.25);
            padding: 0.42rem 0.9rem;
            border-radius: 999px;
            font-weight: 700;
            font-size: 0.92rem;
            color: #FFFFFF;
        }
        .hud-pill-gold {
            background: linear-gradient(135deg, #F59E0B, #FBBF24);
            color: #0F172A;
            border: none;
        }
        .coach-box {
            background: #FEF3C7;
            border-left: 6px solid #F59E0B;
            padding: 0.9rem 1.15rem;
            border-radius: 10px;
            color: #78350F;
            margin-bottom: 1rem;
            font-size: 0.98rem;
        }
        .game-box {
            background: #ECFDF5;
            border-left: 6px solid #10B981;
            padding: 0.95rem 1.2rem;
            border-radius: 10px;
            color: #064E3B;
            margin-bottom: 1rem;
        }
        .rule-card {
            background: #F8FAFC;
            border: 2px solid #E2E8F0;
            border-radius: 14px;
            padding: 1rem 1.15rem;
            margin-bottom: 0.8rem;
            height: 100%;
        }
        .id-card {
            background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 100%);
            color: #FFFFFF;
            border: 3px solid #FBBF24;
            border-radius: 18px;
            padding: 1.3rem 1.5rem;
            box-shadow: 0 10px 25px rgba(15, 23, 42, 0.28);
            margin: 0.6rem 0 1rem 0;
        }
        .id-card-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 2px dashed rgba(251, 191, 36, 0.6);
            padding-bottom: 0.55rem;
            margin-bottom: 0.85rem;
        }
        .id-badge-tag {
            background: #FBBF24;
            color: #0F172A;
            font-weight: 800;
            font-size: 0.76rem;
            padding: 0.22rem 0.65rem;
            border-radius: 999px;
            letter-spacing: 0.8px;
        }
        .id-line {
            font-size: 1.05rem;
            margin: 0.42rem 0;
        }
        .id-highlight {
            color: #FDE047;
            font-weight: 800;
        }
        .flashcard-box {
            background: linear-gradient(145deg, #FFFFFF, #F1F5F9);
            border: 3px solid #3B82F6;
            border-radius: 20px;
            padding: 2rem 1.5rem;
            text-align: center;
            box-shadow: 0 10px 24px rgba(59, 130, 246, 0.14);
            min-height: 205px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            margin-bottom: 0.9rem;
        }
        .flashcard-back {
            background: linear-gradient(145deg, #ECFDF5, #D1FAE5);
            border-color: #10B981;
        }
        .flashcard-french {
            font-size: 2rem;
            font-weight: 800;
            color: #1E293B;
            margin-bottom: 0.35rem;
        }
        .flashcard-english {
            font-size: 1.65rem;
            font-weight: 800;
            color: #065F46;
            margin-bottom: 0.35rem;
        }
        .flashcard-say {
            font-size: 1.05rem;
            color: #475569;
            font-weight: 600;
        }
        .trophy-card {
            border-radius: 16px;
            padding: 1rem;
            text-align: center;
            margin-bottom: 1rem;
            min-height: 255px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            align-items: center;
        }
        .trophy-unlocked {
            background: linear-gradient(180deg, #FFFFFF 0%, #FEFCE8 100%);
            border: 2px solid #F59E0B;
            box-shadow: 0 6px 18px rgba(245, 158, 11, 0.18);
        }
        .trophy-locked {
            background: #F1F5F9;
            border: 2px dashed #CBD5E1;
            opacity: 0.78;
        }
        .trophy-title {
            font-weight: 800;
            font-size: 1.02rem;
            color: #0F172A;
            margin-top: 0.35rem;
        }
        .trophy-cat {
            font-size: 0.72rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.7px;
            padding: 0.15rem 0.55rem;
            border-radius: 999px;
            background: #E2E8F0;
            color: #334155;
            margin-bottom: 0.25rem;
        }
        .trophy-desc {
            font-size: 0.85rem;
            color: #475569;
            margin-top: 0.25rem;
        }
        .colour-swatch {
            border-radius: 12px;
            padding: 0.75rem 0.9rem;
            font-weight: 800;
            text-align: center;
            border: 2px solid rgba(0, 0, 0, 0.14);
            margin-bottom: 0.35rem;
        }
        .exam-colour-box {
            width: 110px;
            height: 52px;
            border-radius: 10px;
            border: 3px solid #1E293B;
            display: inline-block;
            vertical-align: middle;
            margin-right: 12px;
            box-shadow: 0 3px 8px rgba(0,0,0,0.15);
        }
        .puzzle-tray {
            background: #EFF6FF;
            border: 2px dashed #3B82F6;
            border-radius: 12px;
            padding: 0.75rem 1rem;
            min-height: 52px;
            font-size: 1.18rem;
            font-weight: 800;
            color: #1E3A8A;
            margin-bottom: 0.55rem;
        }
        .stretch-banner {
            background: linear-gradient(135deg, #10B981, #059669);
            color: #FFFFFF;
            padding: 0.9rem 1.2rem;
            border-radius: 14px;
            margin: 0.8rem 0;
            font-weight: 700;
        }
        .wordbank-pill {
            display: inline-block;
            background: #EEF2FF;
            color: #312E81;
            border: 1.5px solid #818CF8;
            border-radius: 999px;
            padding: 0.22rem 0.75rem;
            font-weight: 700;
            margin: 0.2rem;
            font-size: 0.92rem;
        }
        .wordbank-used {
            background: #F1F5F9;
            color: #94A3B8;
            border-color: #CBD5E1;
            text-decoration: line-through;
        }
        /* Keep compact native audio player unobtrusive */
        audio {
            height: 32px;
            width: 100%;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_agent_hud(state: dict) -> None:
    rank_name, rank_emoji, _, _ = get_agent_rank(state["points"])
    name = html.escape(state.get("agent_name") or "Agent")
    trophies_count = len(state.get("trophies", {}))
    total_trophies = len(TROPHIES)
    streak = state.get("streak", 0)
    streak_txt = f"🔥 {streak}x Streak" if streak > 0 else "⚡ Start a Streak!"

    st.markdown(
        f"""
        <div class="agent-hud">
            <div>
                <div class="hud-title">🕵️‍♂️ French Secret Agent HQ — {name}</div>
                <div class="hud-sub">{rank_emoji} Rank: <b>{rank_name}</b> • Year 4 Mid-Year Exam Prep (5 Official Papers)</div>
            </div>
            <div class="hud-pills">
                <span class="hud-pill hud-pill-gold">⭐ {state['points']} PTS</span>
                <span class="hud-pill">{streak_txt}</span>
                <span class="hud-pill">🏆 {trophies_count} / {total_trophies} Trophies</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def trophy_svg(icon: str, tier: str, unlocked: bool) -> str:
    palettes = {
        "bronze": ("#CD7F32", "#A0522D", "#F4A460"),
        "silver": ("#CBD5E1", "#64748B", "#F8FAFC"),
        "gold": ("#F59E0B", "#B45309", "#FEF08A"),
        "diamond": ("#38BDF8", "#0284C7", "#E0F2FE"),
        "emerald": ("#10B981", "#047857", "#A7F3D0"),
        "purple": ("#8B5CF6", "#5B21B6", "#DDD6FE"),
        "sapphire": ("#3B82F6", "#1D4ED8", "#BFDBFE"),
        "flame": ("#F97316", "#C2410C", "#FED7AA"),
        "rainbow": ("#EC4899", "#7C3AED", "#FDE047"),
    }
    if not unlocked:
        main, dark, light = ("#CBD5E1", "#94A3B8", "#E2E8F0")
    else:
        main, dark, light = palettes.get(tier, palettes["gold"])

    if icon == "cup":
        inner = f"""
        <path d="M28 18 H72 V38 C72 54 62 64 50 64 C38 64 28 54 28 38 Z" fill="{main}" stroke="{dark}" stroke-width="3"/>
        <path d="M28 24 H16 C16 40 22 48 30 48" fill="none" stroke="{dark}" stroke-width="4" stroke-linecap="round"/>
        <path d="M72 24 H84 C84 40 78 48 70 48" fill="none" stroke="{dark}" stroke-width="4" stroke-linecap="round"/>
        <rect x="44" y="64" width="12" height="14" fill="{dark}"/>
        <rect x="30" y="78" width="40" height="9" rx="3" fill="{main}" stroke="{dark}" stroke-width="2.5"/>
        <polygon points="50,27 53,35 61,35 55,40 57,48 50,43 43,48 45,40 39,35 47,35" fill="{light}"/>
        """
    elif icon in ("crown", "legend"):
        inner = f"""
        <polygon points="16,66 22,28 38,44 50,20 62,44 78,28 84,66" fill="{main}" stroke="{dark}" stroke-width="3" stroke-linejoin="round"/>
        <rect x="18" y="66" width="64" height="12" rx="4" fill="{dark}"/>
        <circle cx="50" cy="20" r="5" fill="{light}" stroke="{dark}" stroke-width="2"/>
        <circle cx="22" cy="28" r="4" fill="{light}" stroke="{dark}" stroke-width="2"/>
        <circle cx="78" cy="28" r="4" fill="{light}" stroke="{dark}" stroke-width="2"/>
        <polygon points="50,42 56,52 50,62 44,52" fill="{light}"/>
        """
    elif icon == "shield":
        inner = f"""
        <path d="M50 14 L80 26 V50 C80 68 66 80 50 86 C34 80 20 68 20 50 V26 Z" fill="{main}" stroke="{dark}" stroke-width="3.5"/>
        <polygon points="50,30 55,43 68,43 58,51 62,64 50,56 38,64 42,51 32,43 45,43" fill="{light}"/>
        """
    elif icon == "badge":
        inner = f"""
        <rect x="20" y="22" width="60" height="56" rx="10" fill="{main}" stroke="{dark}" stroke-width="3.5"/>
        <circle cx="38" cy="44" r="9" fill="{light}"/>
        <rect x="52" y="37" width="20" height="5" rx="2" fill="{light}"/>
        <rect x="52" y="47" width="16" height="5" rx="2" fill="{light}"/>
        <rect x="28" y="60" width="44" height="6" rx="3" fill="{dark}"/>
        """
    elif icon == "ninja":
        inner = f"""
        <circle cx="50" cy="50" r="32" fill="{main}" stroke="{dark}" stroke-width="3.5"/>
        <rect x="20" y="38" width="60" height="18" rx="6" fill="#1E293B"/>
        <circle cx="39" cy="47" r="4.5" fill="{light}"/>
        <circle cx="61" cy="47" r="4.5" fill="{light}"/>
        <path d="M36 22 L50 14 L64 22" fill="none" stroke="{light}" stroke-width="4" stroke-linecap="round"/>
        """
    elif icon == "puzzle":
        inner = f"""
        <rect x="22" y="22" width="56" height="56" rx="12" fill="{main}" stroke="{dark}" stroke-width="3.5"/>
        <circle cx="50" cy="22" r="9" fill="{main}" stroke="{dark}" stroke-width="3"/>
        <circle cx="78" cy="50" r="9" fill="{main}" stroke="{dark}" stroke-width="3"/>
        <text x="50" y="59" text-anchor="middle" font-size="26" font-weight="900" fill="{light}">FR</text>
        """
    elif icon == "flame":
        inner = f"""
        <path d="M50 14 C64 30 76 42 74 60 C72 76 62 86 50 86 C38 86 28 76 26 60 C24 44 36 32 42 24 C42 34 46 36 50 14 Z" fill="{main}" stroke="{dark}" stroke-width="3"/>
        <path d="M50 42 C58 52 62 60 60 70 C58 78 54 81 50 81 C46 81 42 78 40 70 C38 60 44 52 50 42 Z" fill="{light}"/>
        """
    elif icon == "bolt":
        inner = f"""
        <circle cx="50" cy="50" r="34" fill="{main}" stroke="{dark}" stroke-width="3.5"/>
        <polygon points="54,22 32,54 48,54 44,78 68,46 52,46" fill="{light}" stroke="{dark}" stroke-width="2" stroke-linejoin="round"/>
        """
    else:
        inner = f"""
        <polygon points="50,14 60,36 84,39 66,56 71,80 50,68 29,80 34,56 16,39 40,36" fill="{main}" stroke="{dark}" stroke-width="3.5" stroke-linejoin="round"/>
        <circle cx="50" cy="50" r="10" fill="{light}"/>
        """

    return f'<svg width="86" height="86" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'


@st.fragment
def french_speak_button(text: str, button_label: str = "🔊 Hear French", key_suffix: str = "") -> None:
    """
    Smooth, zero-iframe native French neural audio player!
    Uses @st.fragment so clicking plays the cached native French MP3 immediately
    without reloading the rest of the page.
    """
    btn_key = f"speak_{key_suffix}_{abs(hash(text)) % 100000}"
    if st.button(button_label, key=btn_key, use_container_width=True):
        mp3 = get_audio_bytes(text)
        if mp3:
            st.audio(mp3, format="audio/mpeg", autoplay=True)
        else:
            st.caption("Audio unavailable")


def celebrate_trophies(newly_unlocked: list[dict]) -> None:
    if not newly_unlocked:
        return
    st.balloons()
    for trophy in newly_unlocked:
        st.toast(f"🏆 NEW TROPHY UNLOCKED: {trophy['name']} (+25 bonus pts!)", icon="🏆")
        st.success(f"🎉 **NEW TROPHY UNLOCKED: {trophy['name']}!** — {trophy['description']} (+25 bonus pts!)")
