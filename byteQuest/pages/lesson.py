
import reflex as rx
from byteQuest.components import navbar, footer, section_heading
from byteQuest.state import AppState
from byteQuest.data.tracks import TRACKS, TRACK_ORDER

ACCENT_GREEN = "#34d399"


def code_block(code: str) -> rx.Component:
    return rx.box(
        rx.code(code),
        background_color="#0f172a",
        border="1px solid #293449",
        border_radius="12px",
        padding="1em",
        width="100%",
        font_family="ui-monospace, SFMono-Regular, Menlo, monospace",
        font_size="0.9em",
        line_height="1.6",
        color="#cbd5e1",
        overflow_x="auto",
        white_space="pre-wrap",
    )


def lesson_content(track: dict, quest: dict, lesson: dict) -> rx.Component:
    accent = track.get("accent", "#a78bfa")

    key = f"{track['slug']}-{quest['slug']}-{lesson['slug']}"

    is_done = AppState.completed_lessons.contains(key)

    lesson_xp = quest.get("xp", 0) // max(
        len(quest.get("lessons", [1])), 1
    )

    concepts = lesson.get("concepts", [])
    code_examples = lesson.get("code_examples", [])
    mistakes = lesson.get("common_mistakes", [])
    kc = lesson.get("knowledge_check", {})

    options = kc.get("options", [])
    correct_index = kc.get("correct", 0)

    # Key concepts
    concept_components = [
        rx.box(
            rx.hstack(
                rx.icon("check", color=accent, size=16),
                rx.text(c, color="#e2e8f0", font_size="0.95em"),
                spacing="2",
                align="center",
            ),
            background_color="#151f32",
            border="1px solid #293449",
            border_radius="10px",
            padding="0.75em 1em",
            width="100%",
        )
        for c in concepts
    ]

    # Code examples
    code_components = [
        rx.vstack(
            rx.text(
                ex.get("explanation", ""),
                color="#94a3b8",
                font_size="0.85em",
                margin_bottom="0.5em",
            ),
            code_block(ex["code"]),
            align="start",
            spacing="2",
            width="100%",
        )
        for ex in code_examples
    ]

    # Common mistakes
    mistake_components = [
        rx.box(
            rx.hstack(
                rx.icon("circle-alert", color="#f472b6", size=16),
                rx.text(m, color="#e2e8f0", font_size="0.95em"),
                spacing="2",
                align="center",
            ),
            background_color="#151f32",
            border="1px solid #293449",
            border_radius="10px",
            padding="0.75em 1em",
            width="100%",
        )
        for m in mistakes
    ]

    # Knowledge check options
       # Knowledge check options
    option_components = [
        rx.button(
            opt,
            width="100%",
            variant="outline",
            color=rx.cond(
                AppState.knowledge_answered,
                rx.cond(
                    index == correct_index,
                    "#34d399",
                    rx.cond(
                        index == AppState.knowledge_selected,
                        "#f472b6",
                        "#cbd5e1",
                    ),
                ),
                "#cbd5e1",
            ),
            border=rx.cond(
                AppState.knowledge_answered
                & (index == AppState.knowledge_selected),
                rx.cond(
                    AppState.knowledge_correct,
                    "1px solid #34d399",
                    "1px solid #f472b6",
                ),
                rx.cond(
                    AppState.knowledge_answered
                    & (index == correct_index),
                    "1px solid #34d399",
                    "1px solid #293449",
                ),
            ),
            border_radius="10px",
            padding="0.75em",
            _hover={
                "border_color": accent,
                "color": "#f8fafc",
            },
            is_disabled=AppState.knowledge_answered,
            on_click=AppState.check_knowledge(correct_index, index),
        )
        for index, opt in enumerate(options)
    ]

    return rx.vstack(
        # Lesson heading
        rx.hstack(
            rx.icon("book-open", color=accent, size=26),
            rx.heading(
                lesson["title"],
                size="7",
                font_family="Space Grotesk, sans-serif",
                color="#f8fafc",
            ),
            align="center",
            spacing="3",
        ),

        rx.text(
            f"{quest['title']}  ·  {track['title']}",
            color="#94a3b8",
            font_size="0.9em",
        ),

        rx.text(
            lesson.get("introduction", ""),
            color="#e2e8f0",
            font_size="1.05em",
            line_height="1.8",
            max_width="720px",
        ),

        # Key concepts
        section_heading("Key Concepts", "lightbulb", accent),

        rx.vstack(
            *concept_components,
            spacing="3",
            width="100%",
        ),

        # Code examples
        section_heading("Code Examples", "code", accent),

        rx.vstack(
            *code_components,
            spacing="4",
            width="100%",
        ),

        # Code editor
        section_heading("Code Editor", "terminal", accent),

        rx.text(
            lesson.get(
                "practice_instruction",
                "Write your code below and run it to test.",
            ),
            color="#94a3b8",
            font_size="0.9em",
            margin_bottom="0.75em",
        ),

        rx.box(
            rx.text_area(
                value=AppState.code_editor,
                placeholder="Type your code here...",
                on_change=AppState.update_code_editor,
                width="100%",
                id = "code-editor",
                height="200px",
                background_color="#0f172a",
                border="1px solid #293449",
                border_radius="12px",
                padding="1em",
                font_family="ui-monospace, SFMono-Regular, Menlo, monospace",
                font_size="0.9em",
                color="#cbd5e1",
                is_disabled=is_done,
            ),
            width="100%",
        ),

        # Editor buttons
        rx.hstack(
            rx.button(
                rx.hstack(
                    rx.icon("play", size=16),
                    rx.text("Run Code", size="2"),
                    spacing="2",
                    align="center",
                ),
                color="#0b1120",
                background_color=ACCENT_GREEN,
                border_radius="10px",
                font_weight="bold",
                padding="0.75em 1.5em",
                _hover={
                    "background_color": "#4ade80",
                    "transform": "translateY(-2px)",
                },
                is_disabled=is_done | AppState.code_running,
                on_click=AppState.run_code,
            ),

            rx.button(
                rx.hstack(
                    rx.icon("refresh-ccw", size=16),
                    rx.text("Reset", size="2"),
                    spacing="2",
                    align="center",
                ),
                color="#cbd5e1",
                background_color="#151f32",
                border="1px solid #293449",
                border_radius="10px",
                font_weight="bold",
                padding="0.75em 1.5em",
                _hover={
                    "border_color": accent,
                    "color": "#f8fafc",
                },
                on_click=lambda: AppState.update_code_editor(""),
            ),

            rx.spacer(),

            rx.cond(
                AppState.code_passed,
                rx.text(
                    "Tests passed!",
                    color="#34d399",
                    font_weight="bold",
                ),
                rx.box(),
            ),

            width="100%",
            spacing="3",
            margin_top="0.75em",
        ),

        # Code output
        rx.box(
            rx.text(
                AppState.code_output,
                color="#e2e8f0",
                font_size="0.85em",
                font_family="ui-monospace, SFMono-Regular, Menlo, monospace",
                white_space="pre-wrap",
            ),
            background_color="#0f172a",
            border="1px solid #293449",
            border_radius="12px",
            padding="1em",
            width="100%",
            margin_top="0.75em",
        ),

        # Practical example
        section_heading("Practical Example", "file-text", accent),

        rx.box(
            rx.text(
                lesson.get("practical_examples", ""),
                color="#e2e8f0",
                font_size="0.95em",
                line_height="1.7",
            ),
            background_color="#151f32",
            border="1px solid #293449",
            border_radius="12px",
            padding="1.25em",
            width="100%",
        ),

        # Common mistakes
        section_heading("Common Mistakes", "circle-alert", "#f472b6"),

        rx.vstack(
            *mistake_components,
            spacing="3",
            width="100%",
        ),

        # Knowledge check
        section_heading("Knowledge Check", "circle-help", accent),

        rx.vstack(
            rx.text(
                kc.get("question", "What did you learn?"),
                color="#f8fafc",
                font_size="1.1em",
                font_weight="bold",
            ),

            rx.vstack(
                *option_components,

                rx.cond(
                    AppState.knowledge_answered,
                    rx.box(
                        rx.text(
                            AppState.knowledge_feedback,
                            color=rx.cond(
                                AppState.knowledge_correct,
                                "#34d399",
                                "#f472b6",
                            ),
                            font_weight="bold",
                            font_size="0.95em",
                        ),
                        padding_top="1em",
                        width="100%",
                    ),
                    rx.box(),
                ),

                spacing="3",
                width="100%",
            ),

            align="start",
            spacing="4",
            width="100%",
        ),

        # Lesson completion
        rx.vstack(
            rx.cond(
                is_done,

                rx.box(
                    rx.hstack(
                        rx.icon(
                            "check-check",
                            color=ACCENT_GREEN,
                            size=24,
                        ),
                        rx.text(
                            f"Lesson completed! You earned {lesson_xp} XP.",
                            color=ACCENT_GREEN,
                            font_weight="bold",
                        ),
                        align="center",
                        spacing="2",
                    ),
                    background_color="#1e293b",
                    border="1px solid #34d39933",
                    border_radius="12px",
                    padding="1em",
                    width="100%",
                ),

                rx.button(
                    rx.hstack(
                        rx.icon("zap", size=18),
                        rx.text("Complete Lesson", size="2"),
                        spacing="2",
                        align="center",
                    ),
                    color="#0b1120",
                    background_color=accent,
                    border_radius="10px",
                    font_weight="bold",
                    padding="1em",
                    width="100%",
                    _hover={
                        "background_color": "#c4b5fd",
                        "transform": "translateY(-2px)",
                    },
                    on_click=lambda: AppState.complete_lesson(
                        track["slug"],
                        quest["slug"],
                        lesson["slug"],
                        lesson_xp,
                    ),
                ),
            ),

            align="start",
            spacing="4",
        ),

        align="start",
        spacing="4",
        width="100%",
    )


def lesson_page() -> rx.Component:
    lesson_conditions = []

    # Build lesson components using static Python data.
    # This avoids indexing TRACKS with reactive Reflex variables.
    for track_slug in TRACK_ORDER:
        if track_slug not in TRACKS:
            continue

        track = TRACKS[track_slug]

        for quest in track.get("quests", []):
            for lesson in quest.get("lessons", []):

                lesson_conditions.append(
                    rx.cond(
                        (AppState.url_track_slug == track_slug)
                        & (AppState.url_quest_slug == quest["slug"])
                        & (AppState.url_lesson_slug == lesson["slug"]),

                        lesson_content(track, quest, lesson),

                        rx.fragment(),
                    )
                )

    valid_route = (
        (AppState.url_track_slug != "")
        & (AppState.url_quest_slug != "")
        & (AppState.url_lesson_slug != "")
    )

    return rx.box(
        rx.script(src="/editor.js"),

        navbar(),

        rx.vstack(
            # Back navigation
            rx.hstack(
                rx.link(
                    rx.hstack(
                        rx.icon("arrow-left", size=18),
                        rx.text("Back to Quest", size="2"),
                        spacing="2",
                        align="center",
                    ),
                    href=(
                        "/tracks/"
                        + AppState.url_track_slug
                        + "/quests/"
                        + AppState.url_quest_slug
                    ),
                    underline="none",
                    color="#cbd5e1",
                ),

                rx.spacer(),

                width="100%",
                padding_x=["1em", "2em"],
                padding_y="1em",
            ),

            section_heading("Lesson", "book-open"),

            # Display matching lesson
            rx.cond(
                valid_route,
                rx.fragment(*lesson_conditions),
                rx.text(
                    "Lesson not found.",
                    color="#94a3b8",
                ),
            ),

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
