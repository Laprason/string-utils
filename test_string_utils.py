from string_utils import slugify, truncate


def test_slugify_basic():
    assert slugify("Hello World") == "hello-world"


def test_slugify_strips_whitespace():
    assert slugify("  Hello   World  ") == "hello-world"


def test_truncate_short_text_unchanged():
    assert truncate("hello", 10) == "hello"


def test_truncate_long_text():
    assert truncate("hello world", 8) == "hello..."


def test_truncate_exact_length_unchanged():
    assert truncate("hello", 5) == "hello"
