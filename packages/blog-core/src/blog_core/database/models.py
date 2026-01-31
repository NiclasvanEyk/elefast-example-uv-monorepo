from datetime import datetime, UTC

from sqlalchemy import Engine
from sqlalchemy.orm import DeclarativeBase, MappedAsDataclass, mapped_column, Mapped


class Base(MappedAsDataclass, DeclarativeBase):
    """
    The base class from which all our models will inherit from.
    """


class Post(Base):
    __tablename__ = "post"

    slug: Mapped[str] = mapped_column(primary_key=True)
    headline: Mapped[str]
    content: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(
        default_factory=lambda: datetime.now(UTC)
    )
    archived_at: Mapped[datetime | None] = mapped_column(default_factory=lambda: None)


def create_tables(engine: Engine) -> None:
    Base.metadata.create_all(bind=engine)
