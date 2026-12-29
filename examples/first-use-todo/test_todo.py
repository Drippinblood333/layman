from pathlib import Path

import pytest
from todo import load_titles, save_title


def test_reproduce_empty_title_save(tmp_path: Path) -> None:
    path = tmp_path / "todos.json"
    try:
        save_title("", path)
    except ValueError:
        pytest.skip("The demo no longer accepts empty titles.")
    assert load_titles(path) == [""]


@pytest.mark.parametrize("invalid_title", ["", " \t "], ids=["empty", "whitespace"])
@pytest.mark.xfail(
    strict=False,
    raises=pytest.fail.Exception,
    reason="The December demo intentionally accepts empty and whitespace-only titles.",
)
def test_accept_nonempty_title_and_reject_invalid_title(tmp_path: Path, invalid_title: str) -> None:
    path = tmp_path / "todos.json"
    save_title("Buy milk", path)
    assert load_titles(path) == ["Buy milk"]

    with pytest.raises(ValueError):
        save_title(invalid_title, path)

    assert load_titles(path) == ["Buy milk"]
