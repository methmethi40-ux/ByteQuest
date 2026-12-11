
import reflex as rx

from byteQuest.components import (
    navbar,
    footer,
    section_heading,
    quest_card,
)
from byteQuest.state import AppState
from byteQuest.data.tracks import TRACKS, TRACK_ORDER


def track_content(track: dict) -> rx.Component:
    accent = track.get("accent", "#a78bfa")

    return rx.vstack(
        rx.hstack(
            rx.box(
                rx.icon(
                    track.get("icon", "code"),
                    color=accent,
                    size=32,
                ),
                background="#ffffff0d",
                padding="16px",
                border_radius="14px",
            ),
            rx.spacer(),
            rx.text(
                track.get("difficulty", "Beginner").upper(),
                color=accent,
                background="#1e293b",
                padding="6px 14px",
                border_radius="20px",
                font_size="0.75em",
                font_weight="bold",
            ),
            width="100%",
            align="center",
        ),
        rx.heading(
            track["title"],
            size="7",
            font_family="Space Grotesk, sans-serif",
            color="#f8fafc",
        ),
        rx.text(
            track["description"],
            color="#94a3b8",
            font_size="1.05em",
            max_width="700px",
            line_height="1.8",
        ),
        rx.text(
            f"Estimated time: {track.get('estimated_time', 'N/A')}   "
            f"Total XP: {track.get('xp_reward', 0)}",
            color="#94a3b8",
            font_size="0.9em",
            margin_top="0.5em",
        ),
        section_heading("Quests", "book-open", accent),
        rx.vstack(
            *[
                quest_card(quest, track["slug"], accent)
                for quest in track.get("quests", [])
            ],
            width="100%",
            spacing="4",
        ),
        align="start",
        spacing="4",
        width="100%",
        padding_x=["1em", "2em"],
        padding_y="2em",
    )


def track_page() -> rx.Component:
    track_conditions = [
        rx.cond(
            AppState.url_track_slug == slug,
            track_content(TRACKS[slug]),
            rx.fragment(),
        )
        for slug in TRACK_ORDER
        if slug in TRACKS
    ]

    return rx.box(
        navbar(),
        rx.vstack(
            rx.hstack(
                rx.link(
                    rx.hstack(
                        rx.icon("arrow-left", size=18),
                        rx.text("Back to Tracks", size="2"),
                        spacing="2",
                        align="center",
                    ),
                    href="/tracks",
                    underline="none",
                    color="#cbd5e1",
                ),
                rx.spacer(),
                width="100%",
                padding_x=["1em", "2em"],
                padding_y="1em",
            ),
            section_heading("Learning Track", "layers"),
            rx.cond(
                AppState.url_track_slug != "",
                rx.fragment(*track_conditions),
                track_content(TRACKS["python"]),
            ),
            width="100%",
            max_width="1200px",
            margin="0 auto",
            padding_bottom="4em",
        ),
        footer(),
        background="#0b1120",
        min_height="100vh",
        width="100%",
    )
