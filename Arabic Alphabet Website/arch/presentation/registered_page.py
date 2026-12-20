from nicegui import ui
from arch.presentation.layout import apply_theme


@ui.page("/registered")
def registered_page():
    apply_theme()

    with ui.card().classes("w-96 p-6 gap-4 absolute-center items-center text-center"):
        ui.icon("check_circle", size="4rem").classes("text-positive")
        ui.label("Account created").classes("text-3xl font-bold")
        ui.label("Your account has been created successfully. You can now log in.").classes("text-gray-400")
        ui.button("Go to login", on_click=lambda: ui.navigate.to("/login")).classes("w-full")