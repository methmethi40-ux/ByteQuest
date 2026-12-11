import reflex as rx
from byteQuest.components import navbar, footer, section_heading, stat_card, badge
from byteQuest.state import AppState


def account() -> rx.Component:
    return rx.box(
        navbar(),
        rx.vstack(
            rx.vstack(
                rx.heading(
                    "Account",
                    size="7",
                    font_family="Space Grotesk, sans-serif",
                    color="#f8fafc",
                ),
                rx.text(
                    "Manage your profile and view your achievements.",
                    color="#94a3b8",
                ),
                align="start",
                spacing="2",
                width="100%",
                padding_x=["1em", "2em"],
                padding_y="2em",
            ),
            # Profile card
            rx.box(
                rx.hstack(
                    rx.box(
                        rx.icon("user", color="#a78bfa", size=40),
                        background="#ffffff0d",
                        padding="16px",
                        border_radius="16px",
                    ),
                    rx.vstack(
                        rx.heading(
                            rx.cond(
                                AppState.user_username != "",
                                AppState.user_username,
                                "Learner",
                            ),
                            color="#f8fafc",
                            size="5",
                        ),
                        rx.text(
                            AppState.user_email,
                            color="#94a3b8",
                            font_size="0.9em",
                        ),
                        rx.text(
                            f"Level {AppState.user_level}   ·   {AppState.user_xp} XP",
                            color="#a78bfa",
                            font_size="0.85em",
                            font_weight="bold",
                        ),
                        align="start",
                        spacing="2",
                    ),
                    width="100%",
                    align="center",
                ),
                rx.divider(color="#293449"),
                rx.vstack(
                    rx.text("Bio", color="#94a3b8", font_size="0.8em", font_weight="bold"),
                        rx.text(
                            rx.cond(
                                AppState.user_bio != "",
                                AppState.user_bio,
                                "No bio yet.",
                            ),
                            color="#e2e8f0",
                            font_size="0.9em",
                        ),
                    align="start",
                    spacing="2",
                    width="100%",
                    padding_top="1em",
                ),
                background_color="#151f32",
                border="1px solid #293449",
                border_radius="16px",
                padding="1.5em",
                width="100%",
                padding_x=["1em", "2em"],
            ),
            # Stats
            rx.grid(
                stat_card("Level", str(AppState.user_level), "trending-up", "#a78bfa"),
                stat_card("Total XP", str(AppState.user_xp), "zap", "#fbbf24"),
                stat_card("Streak", f"{AppState.user_streak} days", "flame", "#f472b6"),
                stat_card("Progress", f"{AppState.progress_percent}%", "activity", "#22d3ee"),
                columns=rx.breakpoints(initial="1", sm="2", lg="4"),
                spacing="4",
                width="100%",
                padding_x=["1em", "2em"],
            ),
            # Achievements
            section_heading("Achievements", "award", "#fbbf24"),
            rx.vstack(
                rx.text(
                    "Complete quests and level up to unlock badges.",
                    color="#94a3b8",
                    font_size="0.9em",
                ),
                rx.grid(
                    badge("First Steps", "Complete 1 quest", "award"),
                    badge("Rising Star", "Complete 5 quests", "star"),
                    badge("Dedicated Learner", "Complete 10 quests", "zap"),
                    badge("Level 5 Reached", "Reach level 5", "trending-up"),
                    badge("On a Roll", "3-day streak", "flame"),
                    columns=rx.breakpoints(initial="1", sm="3", lg="5"),
                    spacing="4",
                    width="100%",
                ),
                width="100%",
                padding_x=["1em", "2em"],
                padding_bottom="2em",
            ),
        ),
        footer(),
        background="#0b1120",
        min_height="100vh",
        width="100%",
    )
