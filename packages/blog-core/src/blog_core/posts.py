from datetime import datetime, UTC
from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.orm import Session

from blog_core.database.models import Post


@dataclass
class CreatePostAttributes:
    headline: str
    content: str


class PostAlreadyExistsError(Exception): ...


def create_post(attributes: CreatePostAttributes, session: Session) -> None:
    slug = attributes.headline.lower().replace(" ", "-")
    existing_post = session.get(Post, slug)
    if existing_post:
        raise PostAlreadyExistsError

    post = Post(
        slug=slug,
        headline=attributes.headline,
        content=attributes.content,
    )
    session.add(post)
    session.commit()


@dataclass
class PostListEntry:
    slug: str
    headline: str
    created_at: datetime
    archived_at: datetime | None


def list_posts(session: Session) -> list[PostListEntry]:
    return [
        PostListEntry(
            slug=post.slug,
            headline=post.headline,
            created_at=post.created_at,
            archived_at=post.archived_at,
        )
        for post in session.scalars(select(Post))
    ]


@dataclass
class FullPost:
    slug: str
    headline: str
    content: str
    created_at: datetime
    archived_at: datetime | None


class PostDoesNotExistError(Exception): ...


class PostWasArchivedError(Exception): ...


def show_post(slug: str, session: Session) -> FullPost:
    post = session.get(Post, slug)
    if not post:
        raise PostDoesNotExistError
    if post.archived_at:
        raise PostWasArchivedError
    return FullPost(
        slug=post.slug,
        headline=post.headline,
        content=post.content,
        created_at=post.created_at,
        archived_at=post.archived_at,
    )


def archive_post(slug: str, session: Session) -> None:
    post = session.get(Post, slug)
    if not post:
        raise PostDoesNotExistError
    post.archived_at = datetime.now(UTC)
    session.commit()
