
import reflex as rx


QUESTS_BY_TRACK = {
    "python": {
        "title": "Python Quests",
        "description": "Learn Python step by step, from variables and strings to building your own programs.",
        "accent": "#a78bfa",
        "quests": [
            {"title": "Python Basics", "description": "Discover Python syntax and learn how your first programs work.", "xp": 50, "difficulty": "BEGINNER", "icon": "code", "href": "/lessons/python-learn"},
            {"title": "Variables & Strings", "description": "Store information using variables and work with text.", "xp": 75, "difficulty": "BEGINNER", "icon": "variable", "href": "/lessons/python-learn"},
            {"title": "User Input", "description": "Make your programs interactive by accepting user input.", "xp": 100, "difficulty": "BEGINNER", "icon": "keyboard", "href": "/lessons/python-learn"},
            {"title": "Conditional Statements", "description": "Use if, elif, and else to make decisions in Python.", "xp": 125, "difficulty": "BEGINNER", "icon": "git-branch", "href": "/lessons/python-learn"},
            {"title": "Loops", "description": "Master for and while loops to repeat instructions.", "xp": 150, "difficulty": "BEGINNER", "icon": "repeat", "href": "/lessons/python-learn"},
            {"title": "Functions", "description": "Create reusable code with your own Python functions.", "xp": 200, "difficulty": "INTERMEDIATE", "icon": "blocks", "href": "/lessons/python-learn"},
        ],
    },

    "javascript": {
        "title": "JavaScript Quests",
        "description": "Learn JavaScript and discover how to make websites interactive.",
        "accent": "#fbbf24",
        "quests": [
            {"title": "JavaScript Basics", "description": "Understand JavaScript syntax and write your first scripts.", "xp": 50, "difficulty": "BEGINNER", "icon": "code", "href": "/lessons/javascript-learn"},
            {"title": "Variables & Data", "description": "Learn let, const, strings, and numbers.", "xp": 75, "difficulty": "BEGINNER", "icon": "variable", "href": "/lessons/javascript-learn"},
            {"title": "Conditions", "description": "Make decisions using if, else, and comparison operators.", "xp": 100, "difficulty": "BEGINNER", "icon": "git-branch", "href": "/lessons/javascript-learn"},
            {"title": "Loops", "description": "Repeat code using for and while loops.", "xp": 125, "difficulty": "BEGINNER", "icon": "repeat", "href": "/lessons/javascript-learn"},
            {"title": "Functions", "description": "Write reusable functions and understand parameters.", "xp": 150, "difficulty": "INTERMEDIATE", "icon": "blocks", "href": "/lessons/javascript-learn"},
            {"title": "Arrays & Objects", "description": "Organise and manage collections of JavaScript data.", "xp": 200, "difficulty": "INTERMEDIATE", "icon": "database", "href": "/lessons/javascript-learn"},
        ],
    },

    "web": {
        "title": "Web Development Quests",
        "description": "Learn how websites are built using HTML, CSS, and responsive design.",
        "accent": "#22d3ee",
        "quests": [
            {"title": "HTML Foundations", "description": "Understand HTML elements and build your first webpage.", "xp": 50, "difficulty": "BEGINNER", "icon": "code", "href": "/lessons/web-learn"},
            {"title": "Text & Links", "description": "Add headings, paragraphs, links, and images.", "xp": 75, "difficulty": "BEGINNER", "icon": "text", "href": "/lessons/web-learn"},
            {"title": "CSS Foundations", "description": "Style your website using colours, fonts, and spacing.", "xp": 100, "difficulty": "BEGINNER", "icon": "palette", "href": "/lessons/web-learn"},
            {"title": "CSS Layouts", "description": "Learn Flexbox and Grid to organise website elements.", "xp": 150, "difficulty": "INTERMEDIATE", "icon": "layout", "href": "/lessons/web-learn"},
            {"title": "Responsive Design", "description": "Make your websites work on phones and computers.", "xp": 175, "difficulty": "INTERMEDIATE", "icon": "smartphone", "href": "/lessons/web-learn"},
        ],
    },

    "algorithms": {
        "title": "Algorithm Quests",
        "description": "Improve your problem-solving skills and explore computer science.",
        "accent": "#34d399",
        "quests": [
            {"title": "Computational Thinking", "description": "Learn to break big problems into smaller steps.", "xp": 50, "difficulty": "BEGINNER", "icon": "brain", "href": "/lessons/algorithms-learn"},
            {"title": "Linear Search", "description": "Find elements in a collection using a simple search.", "xp": 100, "difficulty": "BEGINNER", "icon": "search", "href": "/lessons/algorithms-learn"},
            {"title": "Sorting Algorithms", "description": "Explore how computers organise information.", "xp": 150, "difficulty": "INTERMEDIATE", "icon": "list-ordered", "href": "/lessons/algorithms-learn"},
            {"title": "Binary Search", "description": "Search efficiently through sorted collections.", "xp": 200, "difficulty": "INTERMEDIATE", "icon": "binary", "href": "/lessons/algorithms-learn"},
            {"title": "Recursion", "description": "Understand functions that call themselves.", "xp": 250, "difficulty": "ADVANCED", "icon": "workflow", "href": "/lessons/algorithms-learn"},
        ],
    },
}



class QuestState(rx.State):
    saved_track: str = rx.LocalStorage(
        "python",
        name="bytequest_selected_track",
        sync=True,
    )

    @rx.event
    def save_track(self, track: str):
        if track in QUESTS_BY_TRACK:
            self.saved_track = track

    @rx.var
    def selected_track(self) -> str:
        track = self.router.url.query_parameters.get("track", "")

        if track in QUESTS_BY_TRACK:
            return track

        if self.saved_track in QUESTS_BY_TRACK:
            return self.saved_track

        return "python"

    @rx.var
    def track_title(self) -> str:
        return QUESTS_BY_TRACK[self.selected_track]["title"]

    @rx.var
    def track_description(self) -> str:
        return QUESTS_BY_TRACK[self.selected_track]["description"]

    @rx.var
    def track_accent(self) -> str:
        return QUESTS_BY_TRACK[self.selected_track]["accent"]

    @rx.var
    def quest_items(self) -> list[dict]:
        return QUESTS_BY_TRACK[self.selected_track]["quests"]

    @rx.var
    def quest_count(self) -> int:
        return len(self.quest_items)


def header():
    return rx.vstack(
        rx.hstack(
            rx.link(
                rx.hstack(
                    rx.icon("terminal", color="#a78bfa", size=25),
                    rx.text(
                        "ByteQuest",
                        font_family="Space Grotesk, sans-serif",
                        font_size="2em",
                        font_weight="bold",
                        color="#a78bfa",
                    ),
                    align="center",
                    spacing="2",
                ),
                href="/",
                underline="none",
            ),

            rx.spacer(),

            rx.link(
                rx.hstack(
                    rx.icon("house", size=17),
                    rx.text("Home"),
                    align="center",
                    spacing="2",
                ),
                href="/",
                color="#cbd5e1",
                underline="none",
                _hover={"color": "#a78bfa"},
            ),

            width="100%",
            align="center",
            padding_x=["1em", "2em"],
            padding_y="1.2em",
        ),

        rx.divider(color="#293449", width="100%"),
        width="100%",
        spacing="0",
    )


def heading():
    return rx.vstack(
        rx.hstack(
            rx.icon("book-open", color="#a78bfa", size=30),
            rx.heading(
                QuestState.track_title,
                font_family="Space Grotesk, sans-serif",
                font_size=["2em", "2.5em", "3em"],
                color="#f8fafc",
            ),
            align="center",
            spacing="3",
            wrap="wrap",
        ),

        rx.text(
            QuestState.track_description,
            color="#94a3b8",
            font_size=["0.95em", "1.05em"],
            max_width="650px",
            line_height="1.8",
        ),

        align="start",
        spacing="3",
        padding_x=["1em", "2em"],
        padding_top="3em",
        padding_bottom="2em",
        width="100%",
    )


def quest_card(title, description, xp, difficulty, accent, icon, href):
    return rx.link(
        rx.box(
            rx.vstack(
                rx.hstack(
                    rx.match(
                        icon,
                        ("code", rx.icon("code", color=accent, size=25)),
                        ("variable", rx.icon("variable", color=accent, size=25)),
                        ("keyboard", rx.icon("keyboard", color=accent, size=25)),
                        ("git-branch", rx.icon("git-branch", color=accent, size=25)),
                        ("repeat", rx.icon("repeat", color=accent, size=25)),
                        ("blocks", rx.icon("blocks", color=accent, size=25)),
                        ("database", rx.icon("database", color=accent, size=25)),
                        ("text", rx.icon("text", color=accent, size=25)),
                        ("palette", rx.icon("palette", color=accent, size=25)),
                        ("layout", rx.icon("layout", color=accent, size=25)),
                        ("smartphone", rx.icon("smartphone", color=accent, size=25)),
                        ("brain", rx.icon("brain", color=accent, size=25)),
                        ("search", rx.icon("search", color=accent, size=25)),
                        ("list-ordered", rx.icon("list-ordered", color=accent, size=25)),
                        ("binary", rx.icon("binary", color=accent, size=25)),
                        ("workflow", rx.icon("workflow", color=accent, size=25)),
                        rx.icon("circle-help", color=accent, size=25),
                    ),

                    rx.spacer(),

                    rx.text(
                        difficulty,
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
                    title,
                    color="#f8fafc",
                    font_size=["1.2em", "1.4em"],
                ),

                rx.text(
                    description,
                    color="#94a3b8",
                    line_height="1.6",
                    min_height="50px",
                    font_size="0.9em",
                ),

                rx.divider(color="#334155", width="100%"),

                rx.hstack(
                    rx.hstack(
                        rx.icon("zap", color="#fbbf24", size=16),
                        rx.text(
                            xp,
                            " XP",
                            color="#fbbf24",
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

            background_color="#151f32",
            border="1px solid #293449",
            border_radius="16px",
            padding=["1.1em", "1.5em"],
            width="100%",
            height="100%",
            transition="all 0.2s ease",

            _hover={
                "border_color": accent,
                "transform": "translateY(-5px)",
                "background_color": "#1b2940",
                "box_shadow": "0 8px 25px #00000033",
            },
        ),

        href=href,
        underline="none",
        width="100%",
    )


def choosing_quests():
    return rx.vstack(
        rx.hstack(
            rx.hstack(
                rx.icon("layers", color="#a78bfa", size=22),
                rx.heading(
                    "Available Quests",
                    color="#f8fafc",
                    font_family="Space Grotesk, sans-serif",
                    size="6",
                ),
                align="center",
                spacing="2",
            ),

            rx.spacer(),

            rx.text(
                QuestState.quest_count,
                " QUESTS",
                color="#64748b",
                font_size="0.75em",
                font_weight="bold",
            ),

            width="100%",
            align="center",
        ),

        rx.grid(
            rx.foreach(
                QuestState.quest_items,
                lambda quest: quest_card(
                    quest["title"],
                    quest["description"],
                    quest["xp"],
                    quest["difficulty"],
                    QuestState.track_accent,
                    quest["icon"],
                    quest["href"],
                ),
            ),

            columns=rx.breakpoints(
                initial="1",
                sm="2",
                lg="3",
            ),

            spacing="4",
            width="100%",
        ),

        width="100%",
        spacing="4",
        padding_x=["1em", "2em"],
        padding_bottom="4em",
    )


def quests():
    return rx.box(
        header(),

        rx.vstack(
            heading(),
            choosing_quests(),
            width="100%",
            max_width="1200px",
            margin="0 auto",
            spacing="2",
        ),

        min_height="100vh",
        width="100%",
        background_color="#0b1120",
        color="white",
    )
