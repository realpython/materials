config = {
    "base_url": "https://example.com/api",
    "timeout": 3,
}


def update_config(**kwargs):
    for key, value in kwargs.items():
        if key in {"api_key", "base_url", "timeout"}:
            config[key] = value
        else:
            raise KeyError(key)
