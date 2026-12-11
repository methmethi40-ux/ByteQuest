import reflex as rx

from byteQuest.state import AppState, seed_database
from byteQuest.pages.home import index
from byteQuest.pages.tracks import tracks
from byteQuest.pages.track_detail import track_page
from byteQuest.pages.quest_detail import quest_page
from byteQuest.pages.lesson import lesson_page
from byteQuest.pages.dashboard import dashboard
from byteQuest.pages.about import about
from byteQuest.pages.auth import login, register
from byteQuest.pages.account import account
from byteQuest.pages.oauth_callback import google_callback


# Initialize the database on startup.
seed_database()

app = rx.App(
    stylesheets=[
        "https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;700&display=swap",
        "https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@0,14..32,100..900;1,14..32,100..900&display=swap",
    ],
    style={
        "font_family": "Inter, sans-serif",
    },
)

app.add_page(index, route="/")
app.add_page(tracks, route="/tracks")
app.add_page(track_page, route="/tracks/[track_slug]")
app.add_page(quest_page, route="/tracks/[track_slug]/quests/[quest_slug]")
app.add_page(
    lesson_page,
    route="/lessons/[track_slug]/[quest_slug]/[lesson_slug]",
    on_load=AppState.reset_knowledge,
)
app.add_page(dashboard, route="/dashboard", on_load=AppState.check_auth)
app.add_page(about, route="/about")
app.add_page(login, route="/login", on_load=AppState.check_auth)
app.add_page(register, route="/register", on_load=AppState.check_auth)
app.add_page(account, route="/account", on_load=AppState.check_auth)
app.add_page(
    google_callback,
    route="/auth/google/callback",
    on_load=AppState.google_callback,
)
