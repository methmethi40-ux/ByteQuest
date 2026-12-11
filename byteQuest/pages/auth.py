import reflex as rx
from byteQuest.components import navbar, footer, section_heading
from byteQuest.state import AppState


def auth_form(fields: dict, action, title: str, subtitle: str, switch_text: str, switch_href: str) -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.icon("mail", size=26, color="#a78bfa"),
            rx.heading(title, size="6", font_family="Space Grotesk, sans-serif", color="#f8fafc"),
            align="center",
            spacing="2",
        ),
        rx.text(subtitle, color="#94a3b8", margin_bottom="1em"),
        rx.form(
            rx.vstack(
                *[
                    rx.vstack(
                        rx.text(
                            f["label"],
                            color="#cbd5e1",
                            font_size="0.85em",
                            font_weight="bold",
                        ),
                        rx.input(
                            placeholder=f["placeholder"],
                            type=f["type"],
                            name=f["name"],
                            width="100",
                            border_radius="10px",
                            border="1px solid #293449",
                            background_color="#0b1120",
                            color="#f8fafc",
                            _focus={"border_color": "#a78bfa"},
                        ),
                        align="start",
                        spacing="2",
                        width="100",
                    )
                    for f in fields
                ],
                rx.button(
                    rx.hstack(
                        rx.icon("send", size=18),
                        rx.text(action["label"], size="2"),
                        spacing="2",
                        align="center",
                    ),
                    color="#0b1120",
                    background_color="#a78bfa",
                    border_radius="10px",
                    font_weight="bold",
                    padding="1em",
                    width="100",
                    type_="submit",
                    _hover={"background_color": "#c4b5fd", "transform": "translateY(-2px)"},
                ),
                align="start",
                spacing="4",
                width="100",
            ),
            on_submit=action["handler"],
            width="100",
        ),
        rx.text(
            AppState.auth_error,
            color="#f472b6",
            font_size="0.85em",
            margin_top="0.5em",
            text_align="left",
        ),
        rx.text(
            AppState.auth_message,
            color="#34d399",
            font_size="0.85em",
            margin_top="0.5em",
            text_align="left",
        ),
        rx.divider(color="#293449", margin_y="1em"),
        rx.hstack(
            rx.text(switch_text, color="#94a3b8", font_size="0.9em"),
            rx.link(
                "here",
                href=switch_href,
                color="#a78bfa",
                font_weight="bold",
                _hover={"color": "#c4b5fd"},
            ),
            align="center",
            spacing="1",
        ),
        width="100%",
        spacing="4",
        padding_y="2em",
    )


def login() -> rx.Component:
    return rx.box(
        navbar(),
        rx.vstack(
            rx.box(
                auth_form(
                    fields=[
                        {"name": "email", "label": "Email", "placeholder": "you@example.com", "type": "email"},
                        {"name": "password", "label": "Password", "placeholder": "••••••••", "type": "password"},
                    ],
                    action={
                        "label": "Sign In",
                        "handler": AppState.login,
                    },
                    title="Welcome Back",
                    subtitle="Sign in to continue your learning journey.",
                    switch_text="Don't have an account? Sign up",
                    switch_href="/register",
                ),
                rx.box(
                    rx.hstack(
                        rx.icon("mail", color="#ea4335", size=20),
                        rx.text("Sign in with Google", color="#e2e8f0", font_size="0.95em"),
                        spacing="2",
                        align="center",
                    ),
                    width="100",
                    border="1px solid #293449",
                    border_radius="10px",
                    padding="0.9em",
                    background_color="#151f32",
                    _hover={"border_color": "#a78bfa", "cursor": "pointer"},
                    on_click=AppState.google_login,
                ),
                rx.cond(
                    AppState.auth_loading,
                    rx.text("Signing in...", color="#94a3b8", font_size="0.85em"),
                    rx.box(),
                ),
                background_color="#151f32",
                border="1px solid #293449",
                border_radius="16px",
                padding="2em",
                width="100%",
            ),
            width="100%",
            max_width="420px",
            margin="0 auto",
            padding_x=["1em", "2em"],
            padding_y="2em",
        ),
        footer(),
        background="#0b1120",
        min_height="100vh",
        width="100%",
        align="center",
    )


def register() -> rx.Component:
    return rx.box(
        navbar(),
        rx.vstack(
            rx.box(
                auth_form(
                    fields=[
                        {"name": "username", "label": "Username", "placeholder": "Choose a username", "type": "text"},
                        {"name": "email", "label": "Email", "placeholder": "you@example.com", "type": "email"},
                        {"name": "password", "label": "Password", "placeholder": "••••••••", "type": "password"},
                    ],
                    action={
                        "label": "Create Account",
                        "handler": AppState.register,
                    },
                    title="Create Account",
                    subtitle="Join ByteQuest and start learning today.",
                    switch_text="Already have an account? Sign in",
                    switch_href="/login",
                ),
                rx.box(
                    rx.hstack(
                        rx.icon("mail", color="#ea4335", size=20),
                        rx.text("Sign up with Google", color="#e2e8f0", font_size="0.95em"),
                        spacing="2",
                        align="center",
                    ),
                    width="100",
                    border="1px solid #293449",
                    border_radius="10px",
                    padding="0.9em",
                    background_color="#151f32",
                    _hover={"border_color": "#a78bfa", "cursor": "pointer"},
                    on_click=AppState.google_login,
                ),
                rx.cond(
                    AppState.auth_loading,
                    rx.text("Creating account...", color="#94a3b8", font_size="0.85em"),
                    rx.box(),
                ),
                background_color="#151f32",
                border="1px solid #293449",
                border_radius="16px",
                padding="2em",
                width="100%",
            ),
            width="100%",
            max_width="420px",
            margin="0 auto",
            padding_x=["1em", "2em"],
            padding_y="2em",
        ),
        footer(),
        background="#0b1120",
        min_height="100vh",
        width="100%",
        align="center",
    )
