"""Shared UI components for ByteQuest."""

import reflex as rx
from byteQuest.state import AppState


ACCENT_PRIMARY = "#a78bfa"
ACCENT_CYAN = "#22d3ee"
ACCENT_GREEN = "#34d399"
ACCENT_YELLOW = "#fbbf24"
BG_CARD = "#151f32"
BG_BORDER = "#293449"
BG_HOVER = "#1b2940"
TEXT_DIM = "#94a3b8"
TEXT_LIGHT = "#cbd5e1"


def navbar() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.link(
                rx.hstack(
                    rx.icon("terminal", color=ACCENT_PRIMARY, size=25),
                    rx.text(
                        "ByteQuest",
                        font_family="Space Grotesk, sans-serif",
                        font_size="2em",
                        font_weight="bold",
                        color=ACCENT_PRIMARY,
                    ),
                    spacing="2",
                    align="center",
                ),
                href="/",
                underline="none",
            ),
            rx.spacer(),
            rx.hstack(
                rx.link(
                    rx.hstack(
                        rx.icon("house", size=16),
                        rx.text("Home", size="2"),
                        spacing="2",
                        align="center",
                    ),
                    href="/",
                    underline="none",
                    color=TEXT_LIGHT,
                    _hover={"color": ACCENT_PRIMARY},
                ),
                rx.link(
                    rx.hstack(
                        rx.icon("book-open", size=16),
                        rx.text("Tracks", size="2"),
                        spacing="2",
                        align="center",
                    ),
                    href="/tracks",
                    underline="none",
                    color=TEXT_LIGHT,
                    _hover={"color": ACCENT_PRIMARY},
                ),
                rx.link(
                    rx.hstack(
                        rx.icon("users", size=16),
                        rx.text("About", size="2"),
                        spacing="2",
                        align="center",
                    ),
                    href="/about",
                    underline="none",
                    color=TEXT_LIGHT,
                    _hover={"color": ACCENT_PRIMARY},
                ),
                rx.cond(
                    AppState.is_authenticated,
                    rx.hstack(
                        rx.link(
                            rx.hstack(
                                rx.icon("layout-dashboard", size=16),
                                rx.text("Dashboard", size="2"),
                                spacing="2",
                                align="center",
                            ),
                            href="/dashboard",
                            underline="none",
                            color=TEXT_LIGHT,
                            _hover={"color": ACCENT_PRIMARY},
                        ),
                        rx.link(
                            rx.hstack(
                                rx.icon("log-out", size=16),
                                rx.text("Logout", size="2"),
                                spacing="2",
                                align="center",
                            ),
                            href="/",
                            underline="none",
                            color=TEXT_LIGHT,
                            _hover={"color": ACCENT_PRIMARY},
                            on_click=AppState.logout,
                        ),
                        spacing="5",
                        align="center",
                    ),
                    rx.link(
                        rx.button(
                            rx.hstack(
                                rx.icon("log-in", size=16),
                                rx.text("Login", size="2"),
                                spacing="2",
                            ),
                            color="#0b1120",
                            background_color=ACCENT_PRIMARY,
                            border_radius="10px",
                            font_weight="bold",
                            _hover={
                                "background_color": "#c4b5fd",
                                "transform": "translateY(-2px)",
                            },
                        ),
                        href="/login",
                        underline="none",
                    ),
                ),
                spacing="5",
                align="center",
            ),
            width="100%",
            padding="1.1em 2em",
            align="center",
        ),
        rx.divider(color=BG_BORDER, width="100%"),
        width="100%",
        spacing="0",
    )


def footer() -> rx.Component:
    return rx.vstack(
        rx.divider(color=BG_BORDER, width="100%"),
        rx.hstack(
            rx.hstack(
                rx.icon("terminal", color=ACCENT_PRIMARY, size=20),
                rx.text(
                    "ByteQuest",
                    font_family="Space Grotesk, sans-serif",
                    font_weight="bold",
                    color=ACCENT_PRIMARY,
                ),
                spacing="2",
                align="center",
            ),
            rx.spacer(),
            rx.hstack(
                rx.link("Home", href="/", color=TEXT_DIM, _hover={"color": ACCENT_PRIMARY}),
                rx.link("Tracks", href="/tracks", color=TEXT_DIM, _hover={"color": ACCENT_PRIMARY}),
                rx.link("About", href="/about", color=TEXT_DIM, _hover={"color": ACCENT_PRIMARY}),
                rx.cond(
                    AppState.is_authenticated,
                    rx.link("Dashboard", href="/dashboard", color=TEXT_DIM, _hover={"color": ACCENT_PRIMARY}),
                    rx.link("Login", href="/login", color=TEXT_DIM, _hover={"color": ACCENT_PRIMARY}),
                ),
                spacing="6",
                align="center",
            ),
            width="100%",
            padding_x=["1em", "2em"],
        ),
        rx.text(
            f"Created by Methuka Koralage.  Learning programming, one quest at a time.",
            color=TEXT_DIM,
            font_size="0.8em",
            text_align="center",
            padding_y="1.5em",
        ),
        width="100",
        align="center",
    )


def track_card(track: dict, index: int) -> rx.Component:
    accent = track.get("accent", ACCENT_PRIMARY)
    return rx.link(
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.box(
                        rx.icon(track.get("icon", "code"), color=accent, size=27),
                        background=BG_BORDER,
                        padding="12px",
                        border_radius="12px",
                    ),
                    rx.spacer(),
                    rx.text(
                        track.get("difficulty", "Beginner").upper(),
                        color=accent,
                        background="#1e293b",
                        padding="5px 12px",
                        border_radius="20px",
                        font_size="0.7em",
                        font_weight="bold",
                    ),
                    width="100%",
                    align="center",
                ),
                rx.heading(
                    track["title"],
                    color="#f8fafc",
                    font_size="1.4em",
                ),
                rx.text(
                    track["description"],
                    color=TEXT_DIM,
                    line_height="1.7",
                    min_height="90px",
                    font_size="0.9em",
                ),
                rx.divider(color="#334155"),
                rx.hstack(
                    rx.hstack(
                        rx.icon("book-open", color=TEXT_DIM, size=16),
                        rx.text(
                            f"{len(track.get('quests', []))} quests",
                            color=TEXT_DIM,
                            font_size="0.85em",
                        ),
                        spacing="1",
                        align="center",
                    ),
                    rx.spacer(),
                    rx.hstack(
                        rx.icon("zap", color=ACCENT_YELLOW, size=16),
                        rx.text(
                            f"{sum(q.get('xp', 0) for q in track.get('quests', []))} XP",
                            color=ACCENT_YELLOW,
                            font_size="0.85em",
                            font_weight="bold",
                        ),
                        spacing="1",
                        align="center",
                    ),
                    width="100%",
                ),
                rx.hstack(
                    rx.text(
                        "Start Track",
                        color=accent,
                        font_weight="bold",
                    ),
                    rx.icon("arrow-right", color=accent, size=17),
                    align="center",
                    spacing="2",
                    padding_top="0.5em",
                ),
                width="100%",
                spacing="3",
            ),
            background=BG_CARD,
            border="1px solid " + BG_BORDER,
            border_radius="16px",
            padding="1.5em",
            width="100%",
            height="100%",
            transition="all 0.2s ease",
            _hover={
                "border_color": accent,
                "transform": "translateY(-5px)",
                "background": BG_HOVER,
                "box_shadow": "0 8px 25px #00000033",
            },
        ),
        href=f"/tracks/{track['slug']}",
        underline="none",
        width="100%",
        on_click=AppState.set_track(track["slug"]),
    )


def quest_card(quest: dict, track_slug: str, accent: str) -> rx.Component:
    return rx.link(
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.icon(quest.get("icon", "code"), color=accent, size=25),
                    rx.spacer(),
                    rx.text(
                        quest.get("difficulty", "Beginner").upper(),
                        color=accent,
                        background_color="#1e293b",
                        padding="5px 12px",
                        border_radius="20px",
                        font_size="0.7em",
                        font_weight="bold",
                    ),
                    width="100%",
                    align="center",
                ),
                rx.heading(
                    quest["title"],
                    color="#f8fafc",
                    font_size=["1.2em", "1.4em"],
                ),
                rx.text(
                    quest["description"],
                    color=TEXT_DIM,
                    line_height="1.6",
                    min_height="60px",
                    font_size="0.9em",
                ),
                rx.divider(color="#334155", width="100%"),
                rx.hstack(
                    rx.hstack(
                        rx.icon("zap", color=ACCENT_YELLOW, size=16),
                        rx.text(
                            quest["xp"],
                            " XP",
                            color=ACCENT_YELLOW,
                            font_weight="bold",
                        ),
                        align="center",
                        spacing="1",
                    ),
                    rx.spacer(),
                    rx.hstack(
                        rx.text(
                            "Start Quest",
                            color=accent,
                            font_weight="bold",
                            font_size="0.85em",
                        ),
                        rx.icon("arrow-right", color=accent, size=16),
                        align="center",
                        spacing="1",
                    ),
                    width="100%",
                    align="center",
                ),
                width="100%",
                spacing="3",
            ),
            background_color=BG_CARD,
            border="1px solid " + BG_BORDER,
            border_radius="16px",
            padding=["1.1em", "1.5em"],
            width="100%",
            height="100%",
            transition="all 0.2s ease",
            _hover={
                "border_color": accent,
                "transform": "translateY(-5px)",
                "background_color": BG_HOVER,
                "box_shadow": "0 8px 25px #00000033",
            },
        ),
        href=f"/tracks/{track_slug}/quests/{quest['slug']}",
        underline="none",
        width="100%",
        on_click=AppState.select_quest(track_slug, quest["slug"]),
    )


def stat_card(label: str, value: str, icon: str, accent: str) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.icon(icon, color=accent, size=22),
                rx.spacer(),
                rx.text(
                    label,
                    color=TEXT_DIM,
                    font_size="0.8em",
                    font_weight="bold",
                ),
                width="100%",
                align="center",
            ),
            rx.heading(
                value,
                color="#f8fafc",
                font_size="1.8em",
                font_weight="bold",
            ),
            align="start",
            spacing="2",
        ),
        background_color=BG_CARD,
        border="1px solid " + BG_BORDER,
        border_radius="16px",
        padding="1.25em",
        width="100",
        transition="all 0.2s ease",
        _hover={
            "border_color": accent,
            "background_color": BG_HOVER,
            "transform": "translateY(-3px)",
        },
    )


def section_heading(title: str, icon: str, accent: str = ACCENT_PRIMARY) -> rx.Component:
    return rx.hstack(
        rx.icon(icon, color=accent, size=22),
        rx.heading(
            title,
            color="#f8fafc",
            font_family="Space Grotesk, sans-serif",
            size="6",
        ),
        align="center",
        spacing="2",
        width="100",
    )


def empty_state(icon: str, title: str, description: str, accent: str = TEXT_DIM) -> rx.Component:
    return rx.vstack(
        rx.icon(icon, color=accent, size=48),
        rx.heading(title, color="#f8fafc", font_size="1.5em"),
        rx.text(description, color=TEXT_DIM, text_align="center", max_width="400px"),
        align="center",
        spacing="4",
        padding_y="6em",
        width="100",
    )


def badge(name: str, description: str, icon: str) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.icon(icon, color=ACCENT_YELLOW, size=24),
            rx.text(name, color="#f8fafc", font_weight="bold", font_size="0.95em", text_align="center"),
            rx.text(description, color=TEXT_DIM, font_size="0.75em", text_align="center", max_width="120px"),
            align="center",
            spacing="2",
        ),
        background_color=BG_CARD,
        border="1px solid " + BG_BORDER,
        border_radius="16px",
        padding="1em",
        width="100",
    )
