from database import Base

from sqlalchemy import Text, String
from sqlalchemy.orm import Mapped, mapped_column
from flask_login import UserMixin


class User(UserMixin, Base):
    __tablename__ = 'user_account'

    id: Mapped[int] = mapped_column(primary_key=True, unique=True)
    name: Mapped[str] = mapped_column(String(30))
    email: Mapped[str] = mapped_column(String(100))
    password: Mapped[str] = mapped_column(Text)
