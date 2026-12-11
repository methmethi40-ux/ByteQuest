
import reflex as rx

from byteQuest.components import navbar, footer, section_heading
from byteQuest.state import AppState
from byteQuest.data.tracks import TRACKS, TRACK_ORDER

ACCENT_GREEN = "#34d399"



def lesson_link(
    track_slug: str,
    quest_slug: str,
    lesson: dict,
    accent: str,
) -> rx.Component:
    key = f"{track_slug}-{quest_slug}-{lesson['slug']}"
    is_done = AppState.completed_lessons.contains(key)

    return rx.link(
        rx.box(
            rx.hstack(
                rx.cond(
                    is_done,
                    rx.icon("check-circle", color=ACCENT_GREEN, size=18),
                    rx.icon("play", color=accent, size=18),
                ),
                rx.heading(
                    lesson["title"],
                    color=rx.cond(is_done, "#f8fafc", "#e2e8f0"),
                    font_size="1.05em",
                ),
                rx.spacer(),
                rx.cond(
                    is_done,
                    rx.text(
                        "Completed",
                        color=ACCENT_GREEN,
                        font_size="0.8em",
                        font_weight="bold",
                    ),
                    rx.text(
                        "Start Lesson",
                        color=accent,
                        font_size="0.85em",
                        font_weight="bold",
                    ),
                ),
                width="100%",
                align="center",
            ),
            background_color=rx.cond(
                is_done,
                "#1e293b",
                "#151f32",
            ),
            border=rx.cond(
                is_done,
                "1px solid #34d39933",
                "1px solid #293449",
            ),
            border_radius="12px",
            padding="1em 1.25em",
            width="100%",
            transition="all 0.2s ease",
            _hover={
                "border_color": accent,
                "transform": "translateY(-2px)",
                "background_color": "#1b2940",
            },
        ),
        href=f"/lessons/{track_slug}/{quest_slug}/{lesson['slug']}",
        underline="none",
        width="100%",
        on_click=AppState.select_lesson(
            track_slug,
            quest_slug,
            lesson["slug"],
        ),
    )


def quest_content(track: dict, quest: dict) -> rx.Component:
    accent = quest.get("accent", track.get("accent", "#a78bfa"))
    lessons = quest.get("lessons", [])

    return rx.vstack(
        rx.hstack(
            rx.icon(
                quest.get("icon", "code"),
                color=accent,
                size=30,
            ),
            rx.heading(
                quest["title"],
                size="7",
                font_family="Space Grotesk, sans-serif",
                color="#f8fafc",
            ),
            align="center",
            spacing="3",
        ),
        rx.text(
            quest["description"],
            color="#94a3b8",
            font_size="1.05em",
            max_width="700px",
            line_height="1.8",
        ),
        rx.hstack(
            rx.icon("zap", color="#fbbf24", size=16),
            rx.text(
                f"{quest['xp']} XP   "
                f"{len(lessons)} lesson"
                f"{'' if len(lessons) == 1 else 's'}",
                color="#fbbf24",
                font_size="0.9em",
                font_weight="bold",
            ),
            spacing="1",
            align="center",
            margin_top="0.5em",
        ),
        section_heading("Lessons", "graduation-cap", accent),
        rx.vstack(
            *[
                lesson_link(
                    track["slug"],
                    quest["slug"],
                    lesson,
                    accent,
                )
                for lesson in lessons
            ],
            width="100%",
            spacing="3",
        ),
        align="start",
        spacing="4",
        width="100%",
    )


def quest_page() -> rx.Component:
    quest_conditions = []

    for track_slug in TRACK_ORDER:
        if track_slug not in TRACKS:
            continue

        track = TRACKS[track_slug]

        for quest in track.get("quests", []):
            quest_conditions.append(
                rx.cond(
                    (AppState.url_track_slug == track_slug)
                    & (AppState.url_quest_slug == quest["slug"]),
                    quest_content(track, quest),
                    rx.fragment(),
                )
            )

    return rx.box(
        navbar(),
        rx.vstack(
            rx.hstack(
                rx.link(
                    rx.hstack(
                        rx.icon("arrow-left", size=18),
                        rx.text("Back to Track", size="2"),
                        spacing="2",
                        align="center",
                    ),
                    href=f"/tracks/{AppState.url_track_slug}",
                    underline="none",
                    color="#cbd5e1",
                ),
                rx.spacer(),
                width="100%",
                padding_x=["1em", "2em"],
                padding_y="1em",
            ),
            section_heading("Quest", "book-open"),
            rx.fragment(*quest_conditions),
            width="100%",
            max_width="800px",
            margin="0 auto",
            padding_bottom="4em",
        ),
        footer(),
        background="#0b1120",
        min_height="100vh",
        width="100%",
    )
