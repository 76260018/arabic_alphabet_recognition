import base64
from nicegui import app, ui
from arch.presentation.layout import apply_theme, sidebar
from arch.ml.image_processing import InvalidImageError
from arch.services.recognition_service import recognize_and_save

@ui.page("/recognize")
def recognize_page():
    apply_theme()
    if "student_id" not in app.storage.user:
        ui.navigate.to("/login")
        return

    sidebar("Recognize a letter")
    
    with ui.card().classes("w-full max-w-xl p-6 gap-4 mx-auto mt-8"):
        ui.label("Recognize a letter").classes("text-3xl font-bold")
        

        async def handle_upload(e):
            
            image_bytes = await e.file.read()
    
            try:
                letter, confidence = recognize_and_save(app.storage.user["student_id"], image_bytes)
            except InvalidImageError as error:
                ui.notify(str(error), type="negative")
                return
            
            letter_label.text = letter
            confidence_label.text = f"Confidence: {confidence:.1f}%"

            encoded = base64.b64encode(image_bytes).decode()
            preview.set_source(f"data:{e.file.content_type};base64,{encoded}")
            preview.visible = True
            
            e.sender.reset()
            

        upload = ui.upload(
            on_upload=handle_upload,
            auto_upload=True,
            max_file_size=2*1024*1024,
        ).props("accept=.png,.jpg,.jpeg").classes("hidden")

        with ui.column().classes(
            "w-full items-center gap-2 p-10 cursor-pointer rounded-xl "
            "border-2 border-dashed border-gray-700 hover:border-purple-500"
        ).on("click", lambda: upload.run_method("pickFiles")):
            ui.icon("cloud_upload", size="3rem").classes("text-primary")
            ui.label("Click to choose an image").classes("text-lg font-bold")
            ui.label("PNG or JPEG, up to 2 MB").classes("text-gray-400")

        with ui.row().classes("w-full items-center justify-center gap-8"):
            preview = ui.image().classes("w-40 rounded-lg")
            preview.visible = False
            with ui.column().classes("items-center gap-0"):
                letter_label = ui.label("").classes("text-7xl font-bold text-primary leading-sung")
                confidence_label = ui.label("").classes("text-lg text-gray-400")
