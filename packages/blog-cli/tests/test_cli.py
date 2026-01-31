from typer.testing import CliRunner

from sqlalchemy.orm import Session

from blog_cli import app

runner = CliRunner()


def test_created_posts_can_be_listed(db_session: Session):
    result = runner.invoke(app, ["posts", "list"])
    assert result.exit_code == 0
    assert "No posts." in result.output

    result = runner.invoke(app, ["posts", "create", "A Test", "content"])
    assert result.exit_code == 0

    result = runner.invoke(app, ["posts", "list"])
    assert result.exit_code == 0
    assert "a-test" in result.output
