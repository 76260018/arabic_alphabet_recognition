from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from sqlalchemy import DateTime, String, Text, Float, ForeignKey, LargeBinary
from sqlalchemy.orm import Mapped, mapped_column

from arch.database.database import Base

def time_now() -> datetime:
    return datetime.now(timezone.utc)    

class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(30), unique=True)
    email: Mapped[str] = mapped_column(String(255), unique=True)
    password_hash: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=time_now)


    def __repr__(self):
        return f"Student(id={self.id}, username={self.username!r}, email={self.email!r})"



class Image(Base):
    __tablename__ = "images"

    id: Mapped[int] = mapped_column(primary_key=True)
    data: Mapped[bytes] = mapped_column(LargeBinary)
    content_type: Mapped[str] = mapped_column(String(20))


class Recognition(Base):
    __tablename__ = "recognitions"

    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id"))
    image_id: Mapped[int] = mapped_column(ForeignKey("images.id"), unique=True)
    predicted_letter: Mapped[str] = mapped_column(String(1))
    confidence: Mapped[float] = mapped_column(Float)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=time_now)


    