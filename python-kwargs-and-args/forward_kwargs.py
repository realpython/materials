def print_settings(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


def print_settings_with_title(title, **kwargs):
    print(f"--- {title} ---")
    print_settings(**kwargs)


print_settings_with_title("Editor", theme="dark", font_size=12)
