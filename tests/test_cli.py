"""CLI argument parsing tests for main.py."""
import pytest

from main import _parse_args, _DEFAULT_URL, _DEFAULT_OUTPUT_BY_TYPE


def test_default_output_by_type_covers_all_doc_types() -> None:
    assert set(_DEFAULT_OUTPUT_BY_TYPE.keys()) == {"adr", "prd", "tdd", "tasks"}


def test_parse_args_defaults() -> None:
    args = _parse_args([])
    assert args.url == _DEFAULT_URL
    assert args.doc_type == "adr"
    assert args.output is None


def test_parse_args_explicit_url() -> None:
    args = _parse_args(["https://example.com/spec"])
    assert args.url == "https://example.com/spec"
    assert args.doc_type == "adr"


def test_parse_args_explicit_output() -> None:
    args = _parse_args(["https://example.com/spec", "out.md"])
    assert args.output == "out.md"


def test_parse_args_all_doc_types() -> None:
    for doc_type in ("adr", "prd", "tdd", "tasks"):
        args = _parse_args(["--type", doc_type])
        assert args.doc_type == doc_type


def test_parse_args_type_flag_with_url() -> None:
    args = _parse_args(["https://example.com", "--type", "tdd"])
    assert args.url == "https://example.com"
    assert args.doc_type == "tdd"


def test_default_output_selected_by_type() -> None:
    for doc_type, expected_file in _DEFAULT_OUTPUT_BY_TYPE.items():
        args = _parse_args(["--type", doc_type])
        resolved: str = args.output or _DEFAULT_OUTPUT_BY_TYPE[args.doc_type]
        assert resolved == expected_file
