import reflex as rx
from byteQuest.components import navbar, footer, section_heading


def about() -> rx.Component:
    return rx.box(
        navbar(),
        rx.vstack(
            rx.vstack(
                rx.heading(
                    "About ByteQuest",
                    size="7",
                    font_family="Space Grotesk, sans-serif",
                    color="#f8fafc",
                ),
                rx.text(
                    "A place to learn programming by doing.",
                    color="#94a3b8",
                ),
                align="start",
                spacing="2",
                width="100%",
                padding_x=["1em", "2em"],
                padding_y="2em",
            ),
            # Creator intro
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
                            "Methuka Koralage",
                            size="6",
                            font_family="Space Grotesk, sans-serif",
                            color="#f8fafc",
                        ),
                        rx.text(
                            "Creator of ByteQuest",
                            color="#a78bfa",
                            font_weight="bold",
                            font_size="0.95em",
                        ),
                        rx.text(
                            "A young developer and programming enthusiast who believes "
                            "that learning to code should be interactive, accessible, and fun.",
                            color="#94a3b8",
                            font_size="0.95em",
                            line_height="1.7",
                            max_width="600px",
                        ),
                        align="start",
                        spacing="2",
                    ),
                    width="100%",
                    align="center",
                ),
                background_color="#151f32",
                border="1px solid #293449",
                border_radius="16px",
                padding="2em",
                width="100%",
                margin_y="1em",
                padding_x=["1em", "2em"],
            ),
            # Mission
            rx.vstack(
                section_heading("Why ByteQuest Exists", "sparkles", "#a78bfa"),
                rx.text(
                    "ByteQuest was created to make programming easier to learn. Instead of "
                    "passively watching videos, you learn by completing quests, writing code, "
                    "and checking your knowledge along the way. Every lesson is designed to be "
                    "beginner-friendly, with clear explanations, practical examples, and "
                    "honest warnings about common mistakes.",
                    color="#e2e8f0",
                    font_size="1em",
                    line_height="1.8",
                    max_width="700px",
                ),
                align="start",
                spacing="4",
                width="100%",
                padding_x=["1em", "2em"],
                padding_bottom="2em",
            ),
            # What you can learn
            rx.vstack(
                section_heading("Subjects You Can Explore", "code", "#22d3ee"),
                rx.grid(
                    rx.foreach(
                        ["Python", "HTML", "CSS", "JavaScript", "C", "C++", "Java", "Rust"],
                        lambda s: rx.box(
                            rx.icon("code", color="#a78bfa", size=18),
                            rx.text(s, color="#f8fafc", font_size="0.95em"),
                            align="center",
                            spacing="2",
                            background_color="#151f32",
                            border="1px solid #293449",
                            border_radius="10px",
                            padding="0.75em 1em",
                            width="100",
                        ),
                    ),
                    columns=rx.breakpoints(initial="2", sm="4", lg="4"),
                    spacing="3",
                    width="100%",
                ),
                rx.text(
                    "And more, including SQL, Git and GitHub, Data Structures and Algorithms, "
                    "Machine Learning, PyTorch, NumPy, Web Development, Game Development, "
                    "Backend Development, React, and Computer Science Fundamentals.",
                    color="#94a3b8",
                    font_size="0.9em",
                    margin_top="0.5em",
                ),
                align="start",
                spacing="4",
                width="100%",
                padding_x=["1em", "2em"],
                padding_bottom="2em",
            ),
            # Vision
            rx.vstack(
                section_heading("The Vision", "target", "#34d399"),
                rx.text(
                    "The goal is to build a real educational platform where anyone can start "
                    "from scratch, track their progress, earn XP and achievements, and return "
                    "later to continue exactly where they left off. Interactive learning is at "
                    "the heart of ByteQuest, because the best way to learn programming is by "
                    "writing code.",
                    color="#e2e8f0",
                    font_size="1em",
                    line_height="1.8",
                    max_width="700px",
                ),
                align="start",
                spacing="4",
                width="100%",
                padding_x=["1em", "2em"],
                padding_bottom="2em",
            ),
            width="100%",
            max_width="1000px",
            margin="0 auto",
        ),
        footer(),
        background="#0b1120",
        min_height="100vh",
        width="100%",
        color="white",
    )
