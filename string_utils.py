def slugify(text):
    return "-".join(text.strip().lower().split())


def truncate(text, max_length):
    if len(text) <= max_length:
        return text
    return text[: max_length - 3] + "..."
