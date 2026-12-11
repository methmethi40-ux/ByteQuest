import reflex as rx
from byteQuest.components import navbar, footer, track_card, section_heading
from byteQuest.state import AppState
from byteQuest.data.tracks import TRACKS, TRACK_ORDER


def hero() -> rx.Component:
    return rx.vstack(
        rx.heading(
            "Choose Your Learning Track",
            font_family="Space Grotesk, sans-serif",
            font_size=["2em", "2.5em", "3em"],
            color="#f8fafc",
        ),
        rx.text(
            "Choose a path, complete quests, and level up your coding skills.",
            color="#94a3b8",
            font_size="1.05em",
            max_width="600px",
            line_height="1.7",
        ),
        align="start",
        spacing="3",
        padding_x=["1em", "2em"],
        padding_y="3em",
        width="100%",
    )


def tracks() -> rx.Component:
    return rx.box(
        navbar(),
        rx.vstack(
            hero(),
            section_heading("All Tracks", "layers"),
            rx.grid(
                *[
                    track_card(TRACKS[slug], slug)
                    for slug in TRACK_ORDER
                ],
                columns=rx.breakpoints(initial="1", sm="2", lg="3"),
                spacing="4",
                width="100%",
            ),
            width="100%",
            padding_x=["1em", "2em"],
            padding_bottom="4em",
        ),
        footer(),
        background="#0b1120",
        min_height="100vh",
        width="100%",
    )
