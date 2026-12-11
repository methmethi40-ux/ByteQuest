import reflex as rx
from byteQuest.components import (
    navbar, footer, stat_card, section_heading, empty_state, badge
)
from byteQuest.state import AppState
from byteQuest.data.tracks import TRACKS, TRACK_ORDER


def dashboard() -> rx.Component:
    return rx.box(
        navbar(),
        rx.vstack(
            rx.vstack(
                rx.heading(
                    rx.cond(
                        AppState.user_username != "",
                        "Welcome back, " + AppState.user_username,
                        "Welcome back, Learner",
                    ),
                    size="7",
                    font_family="Space Grotesk, sans-serif",
                    color="#f8fafc",
                ),
                rx.text(
                    "Here is your learning progress so far.",
                    color="#94a3b8",
                ),
                align="start",
                spacing="2",
                width="100%",
                padding_x=["1em", "2em"],
                padding_y="2em",
            ),
            # Stats
            rx.grid(
                stat_card("Level", AppState.user_level, "trending-up", "#a78bfa"),
                stat_card("Total XP", AppState.user_xp, "zap", "#fbbf24"),
                stat_card("Streak", AppState.user_streak, "flame", "#f472b6"),
                stat_card("Progress", AppState.progress_percent, "activity", "#22d3ee"),
                columns=rx.breakpoints(initial="1", sm="2", lg="4"),
                spacing="4",
                width="100%",
            ),
            rx.box(width="100%", padding_x=["1em", "2em"]),
            # Continue learning
            section_heading("Continue Learning", "play", "#a78bfa"),
            rx.cond(
                AppState.selected_quest != "",
                rx.vstack(
                    rx.heading(
                        "Resume your lesson",
                        color="#f8fafc",
                        size="5",
                    ),
                    rx.text(
                        "Pick up where you left off.",
                        color="#94a3b8",
                    ),
                    rx.button(
                        rx.hstack(
                            rx.icon("arrow-right", size=18),
                            rx.link("Continue", href="/tracks", size="2"),
                            spacing="2",
                            align="center",
                        ),
                        color="#0b1120",
                        background_color="#a78bfa",
                        border_radius="10px",
                        font_weight="bold",
                        padding="1em",
                        width="100",
                        _hover={"background_color": "#c4b5fd", "transform": "translateY(-2px)"},
                        on_click=AppState.check_auth,
                    ),
                    align="start",
                    spacing="3",
                    width="100%",
                ),
                empty_state(
                    "book-open",
                    "Start your first track",
                    "Browse the tracks page and select a topic to begin learning.",
                ),
            ),
            width="100%",
            padding_x=["1em", "2em"],
            padding_bottom="2em",
        ),
        footer(),
        background="#0b1120",
        min_height="100vh",
        width="100%",
    )
