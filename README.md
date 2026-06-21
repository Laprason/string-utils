# string-utils

Small collection of string helper functions.

## Functions

- `slugify(text)` — converts text into a lowercase, hyphen-separated slug.
- `truncate(text, max_length)` — shortens text to `max_length`, adding `...` if truncated.

## Example

```python
from string_utils import slugify, truncate

slugify("Hello World")        # "hello-world"
truncate("hello world", 8)    # "hello..."
```

## Running tests

```
pytest
```
