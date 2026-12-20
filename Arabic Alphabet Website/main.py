from arch.presentation.layout import apply_theme
from arch.database.database import create_tables
from arch.presentation.register_page import register_page
from arch.presentation.login_page import login_page
from arch.presentation.dashboard_page import dashboard_page
from arch.presentation.recognition_page import recognize_page
from arch.presentation.history_page import history_page  # noqa: F401
from arch.presentation.registered_page import registered_page  # noqa: F401

from nicegui import ui
import re



@ui.page("/")
def index_page():
    ui.navigate.to("/home")

@ui.page("/home")
def home_page():
    apply_theme()
    with ui.row().classes("w-full items-center justify-between px-8 py-4"):
        ui.label("Arabic Alphabet Recognition").classes("text-xl font-bold")
        with ui.row().classes("gap-2"):
            ui.button("Login", on_click=lambda: ui.navigate.to("/login")).props("flat")
            ui.button("Register", on_click=lambda: ui.navigate.to("/register"))

    with ui.column().classes("w-full items-center text-center gap-6 mt-24"):
        ui.label("Recognize handwritten Arabic letters in seconds").classes("text-5xl font-bold max-w-3xl")
        ui.label(
            "Upload an image of a single handwritten letter and get the predicted letter "
            "with its confidence score. Every result is saved to your personal history."
        ).classes("text-lg text-gray-400 max-w-xl")
        ui.button("Get started", on_click=lambda: ui.navigate.to("/register")).props("size=lg")

        steps = [
            ("upload", "Upload", "Choose an image of one handwritten Arabic letter (PNG or JPEG, up to 2 MB)."),
            ("psychology", "Recognize", "A neural network predicts the letter and shows how confident it is."),
            ("history", "Review", "Every result is saved to your history, where you can view or delete it."),
        ]

        with ui.row().classes("w-full justify-center items-stretch gap-6 mt-20 px-8"):
            for icon, title, text in steps:
                with ui.card().classes("w-72 p-6 gap-2"):
                    ui.icon(icon, size="2rem").classes("text-primary")
                    ui.label(title).classes("text-xl font-bold")
                    ui.label(text).classes("text-gray-400")


create_tables()

ui.run(title="Arabic Alphabet Recognition", favicon="🔤", storage_secret="wa7dentneentlala")

