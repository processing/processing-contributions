import pytest

from scripts.parse_and_validate_properties_txt import parse_args


@pytest.mark.parametrize("kind", ["library", "tool", "mode", "examples"])
def test_accepts_contribution_type(kind):
    args = parse_args([kind, "https://example.com/demo.txt"])
    assert args.type == kind


def test_rejects_unmatched_workflow_label(capsys):
    # The workflow expression evaluates to false if no type label matches.
    with pytest.raises(SystemExit) as error:
        parse_args(["false", "https://example.com/demo.txt"])

    assert error.value.code == 2
    assert "false" in capsys.readouterr().err
