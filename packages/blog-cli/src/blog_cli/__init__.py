import typer
from blog_core.database.connection import get_session, get_engine
from blog_core.database.models import create_tables
from rich.markdown import Markdown
from blog_core.posts import (
    CreatePostAttributes,
    PostAlreadyExistsError,
    PostDoesNotExistError,
    archive_post,
    create_post,
    list_posts,
    show_post,
    PostWasArchivedError,
)
from rich.console import Console
from rich.table import Table

console = Console()
app = typer.Typer(name="blog")

posts_app = typer.Typer()
app.add_typer(posts_app, name="posts")


@app.command(name="init")
def init_blog_command():
    engine = get_engine()
    create_tables(engine)
    typer.echo("Database initialized successfully!")


@posts_app.command(name="create")
def create_post_command(headline: str, content: str):
    try:
        with get_session() as session:
            create_post(
                attributes=CreatePostAttributes(
                    headline=headline,
                    content=content,
                ),
                session=session,
            )
    except PostAlreadyExistsError:
        typer.secho("A post with this headline already exists", fg=typer.colors.MAGENTA)
        raise typer.Exit(-1)
    typer.echo(f"Successfully created post '{headline}'!")


@posts_app.command(name="list")
def list_posts_command():
    table = Table("Slug", "Headline", "Created At", "Archived At")
    with get_session() as session:
        posts = list_posts(session)
        for post in posts:
            if not post.archived_at:
                table.add_row(
                    post.slug,
                    post.headline,
                    post.created_at.isoformat(),
                )
        if len(posts) == 0:
            typer.echo("No posts. Use `blog posts create` to create one!")
            return
    console.print(table)


@posts_app.command(name="archive")
def archive_post_command(slug: str):
    with get_session() as session:
        try:
            archive_post(slug, session)
        except PostDoesNotExistError:
            typer.secho(
                "A post with this headline does not exists", fg=typer.colors.MAGENTA
            )
            raise typer.Exit(-1)
    typer.echo("Post was archived")


@posts_app.command(name="show")
def show_post_command(slug: str):
    with get_session() as session:
        try:
            post = show_post(slug, session)
        except PostDoesNotExistError:
            typer.secho(
                "A post with this headline already exists", fg=typer.colors.MAGENTA
            )
            raise typer.Exit(-1)
        except PostWasArchivedError:
            typer.secho("The post exists, but was archived", fg=typer.colors.MAGENTA)
            raise typer.Exit(-2)

    console.print(Markdown("\n\n".join([f"# {post.headline}", post.content])))


def main():
    app()


if __name__ == "__main__":
    main()
