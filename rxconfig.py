
import os
import reflex as rx

config = rx.Config(
    app_name="byteQuest",
    db_url=os.getenv("DATABASE_URL", "sqlite:///bytequest.db"),
    env_file=".env",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
        rx.plugins.RadixThemesPlugin(),
    ],
)
