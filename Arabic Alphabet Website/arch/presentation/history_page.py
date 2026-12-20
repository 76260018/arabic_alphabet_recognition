import base64
from datetime import timezone

from nicegui import app, ui
from arch.presentation.layout import apply_theme, sidebar


from arch.services.recognition_service import get_history, delete_history_item


@ui.page("/history")
def history_page():
    apply_theme()
    if "student_id" not in app.storage.user:
        ui.navigate.to("/login")
        return

    sidebar("My history")
    rows = get_history(app.storage.user["student_id"])

    def confirm_delete(recognition_id):
        delete_history_item(app.storage.user["student_id"], recognition_id)
        ui.navigate.reload()

    def delete_click(recognition_id):
        with ui.dialog() as dialog, ui.card().classes("p-6 gap-4"):
            ui.label("Delete this recognition?").classes("text-xl font-bold")
            ui.label("The image and its result will be removed permanently.").classes("text-gray-400")
            with ui.row().classes("w-full justify-end"):
                ui.button("Cancel", on_click=dialog.close).props("flat no-caps")
                ui.button("Delete", on_click=lambda: confirm_delete(recognition_id)).props("outline no-caps color=negative")
        dialog.open()

    with ui.column().classes("w-full p-8 gap-6"):
        ui.label("My history").classes("text-3xl font-bold")

        if not rows:
            ui.label("No recognitions yet. Upload your first letter on the Recognize page.").classes("text-gray-400")

        with ui.row().classes("w-full gap-4"):
            for recognition, image in rows:
                encoded = base64.b64encode(image.data).decode()
                created = recognition.created_at.replace(tzinfo=timezone.utc).astimezone()
                with ui.card().classes("w-64 p-4 gap-2"):
                    ui.image(f"data:{image.content_type};base64,{encoded}").classes("w-full rounded-lg")
                    with ui.row().classes("w-full items-baseline justify-between"):
                        ui.label(recognition.predicted_letter).classes("text-5xl font-bold text-primary leading-snug")
                        ui.label(f"{recognition.confidence:.1f}%").classes("text-lg")
                    ui.label(f"{created:%Y-%m-%d %H:%M}").classes("text-sm text-gray-400")
                    ui.button("Delete", icon="delete", on_click=lambda rid=recognition.id: delete_click(rid)).props("flat no-caps color=negative").classes("w-full")