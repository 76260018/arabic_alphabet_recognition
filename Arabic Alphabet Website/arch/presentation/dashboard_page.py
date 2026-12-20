import base64

from nicegui import app, ui
from arch.presentation.layout import apply_theme, sidebar
from arch.services.recognition_service import get_history


@ui.page("/dashboard")
def dashboard_page():
    apply_theme()

    if "student_id" not in app.storage.user:
        ui.navigate.to("/login")
        return

    sidebar("Dashboard")

    rows = get_history(app.storage.user["student_id"])
    total = len(rows)
    average = sum(recognition.confidence for recognition, image in rows) / total if total else 0
    last_letter = rows[0][0].predicted_letter if rows else "-"

    stats = [
        ("Total recognitions", str(total), "analytics"),
        ("Average confidence", f"{average:.1f}%", "speed"),
        ("Last letter", last_letter, "translate"),
    ]

    with ui.column().classes("w-full p-8 gap-2"):
        ui.label(f"Welcome, {app.storage.user.get('student_username').capitalize()}").classes("text-3xl font-bold")
        ui.label("Upload a handwritten letter or review your past results.").classes("text-gray-400")

        with ui.row().classes("w-full gap-4 mt-4"):
            for title, value, icon in stats:
                with ui.card().classes("flex-1 min-w-48 p-5 gap-1"):
                    with ui.row().classes("w-full items-center justify-between"):
                        ui.label(title).classes("text-gray-400")
                        ui.icon(icon).classes("text-primary")
                    ui.label(value).classes("text-4xl font-bold")

        with ui.row().classes("w-full items-center justify-between mt-6"):
            ui.label("Recent recognitions").classes("text-xl font-bold")
            ui.button("Recognize a letter", icon="upload", on_click=lambda: ui.navigate.to("/recognize"))

        if not rows:
            ui.label("Nothing here yet. Recognize your first letter.").classes("text-gray-400")

        with ui.row().classes("w-full gap-4"):
            for recognition, image in rows[:4]:
                encoded = base64.b64encode(image.data).decode()
                with ui.card().classes("w-48 p-3 gap-2"):
                    ui.image(f"data:{image.content_type};base64,{encoded}").classes("w-full rounded-lg")
                    with ui.row().classes("w-full items-baseline justify-between"):
                        ui.label(recognition.predicted_letter).classes("text-4xl font-bold text-primary leading-snug")
                        ui.label(f"{recognition.confidence:.1f}%")