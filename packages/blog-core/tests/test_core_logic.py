from sqlalchemy.orm import Session

from blog_core.posts import CreatePostAttributes, create_post, list_posts


def test_created_posts_can_be_listed(db_session: Session):
    posts_before = list_posts(db_session)
    assert len(posts_before) == 0

    attributes = CreatePostAttributes(headline="A Test", content="The content.")
    create_post(attributes, db_session)

    posts_after = list_posts(db_session)
    slugs = [post.slug for post in posts_after]
    assert "a-test" in slugs
