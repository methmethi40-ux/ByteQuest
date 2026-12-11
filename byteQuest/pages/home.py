import reflex as rx
from byteQuest.components import navbar, footer, stat_card, section_heading
from byteQuest.state import AppState


def hero() -> rx.Component:
    return rx.vstack(
        rx.text(
            "YOUR CODING JOURNEY STARTS HERE",
            color="#22d3ee",
            font_size="0.8em",
            font_weight="bold",
            letter_spacing="3px",
        ),
        rx.heading(
            "Master Coding Through\nInteractive Quests",
            size="8",
            font_family="Space Grotesk, sans-serif",
            text_align="center",
            color="#f8fafc",
            max_width="850px",
        ),
        rx.text(
            "Practice programming through hands-on challenges. Learn by doing, level up your skills, and become a better developer.",
            color="#94a3b8",
            font_size="1.1em",
            text_align="center",
            max_width="650px",
            line_height="1.8",
        ),
        rx.hstack(
            rx.link(
                rx.button(
                    rx.hstack(
                        rx.icon("rocket", size=18),
                        rx.text("Start Your First Quest"),
                        spacing="2",
                    ),
                    size="3",
                    color="#0b1120",
                    background_color="#a78bfa",
                    border_radius="10px",
                    font_weight="bold",
                    padding="1.5em",
                    _hover={
                        "background_color": "#c4b5fd",
                        "transform": "translateY(-3px)",
                        "box_shadow": "0 8px 25px #a78bfa33",
                    },
                    cursor="pointer",
                ),
                href="/tracks",
                underline="none",
            ),
            rx.link(
                rx.button(
                    rx.hstack(
                        rx.icon("compass", size=18),
                        rx.text("Explore Tracks"),
                        spacing="2",
                    ),
                    size="3",
                    variant="outline",
                    color="#22d3ee",
                    border="1px solid #22d3ee",
                    border_radius="10px",
                    padding="1.5em",
                    _hover={
                        "background_color": "#22d3ee15",
                        "transform": "translateY(-3px)",
                    },
                    cursor="pointer",
                ),
                href="/tracks",
                underline="none",
            ),
            spacing="4",
            align="center",
            justify="center",
            wrap="wrap",
        ),
        spacing="5",
        align="center",
        padding="6em 2em",
        width="100%",
    )


def index() -> rx.Component:
    return rx.box(
        navbar(),
        rx.vstack(
            hero(),
            width="100%",
            max_width="1200px",
            margin="0 auto",
            spacing="3",
            padding_bottom="4em",
        ),
        footer(),
        min_height="100vh",
        width="100%",
        background_color="#0b1120",
        color="white",
    )
