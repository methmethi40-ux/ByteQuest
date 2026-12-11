
import reflex as rx


def google_callback() -> rx.Component:
    return rx.center(
        rx.vstack(
            rx.spinner(size="3"),
            rx.heading(
                "Signing you in...",
                size="6",
                color="white",
            ),
            rx.text(
                "Please wait while ByteQuest connects your Google account.",
                color="#9ca3af",
                text_align="center",
            ),
            align="center",
            spacing="4",
        ),
        width="100%",
        min_height="100vh",
        background="#0f172a",
    )
