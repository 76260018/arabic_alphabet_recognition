from arch.database.database import SessionLocal
from arch.database.models import Image, Recognition
from sqlalchemy import select


def add_recognition(student_id, image_bytes, content_type, letter, confidence):
    with SessionLocal() as session:
        image = Image(data=image_bytes, content_type=content_type)
        session.add(image)
        session.flush()

        recognition = Recognition(
            student_id=student_id,
            image_id=image.id,
            predicted_letter=letter,
            confidence=confidence,
        )
        session.add(recognition)
        session.commit()
        return recognition


def get_recognitions(student_id):
    with SessionLocal() as session:
        query = (
            select(Recognition, Image)
            .join(Image, Recognition.image_id == Image.id)
            .where(Recognition.student_id == student_id)
            .order_by(Recognition.created_at.desc())
        )
        return session.execute(query).all()


def delete_recognition(student_id, recognition_id):
    with SessionLocal() as session:
        query = select(Recognition).where(
            Recognition.id == recognition_id,
            Recognition.student_id == student_id,
        )
        recognition = session.scalars(query).first()

        if recognition is None:
            return False

        image = session.get(Image, recognition.image_id)

        if image is not None:
            session.delete(recognition)
            session.flush()
            session.delete(image)
            session.commit()
            return True