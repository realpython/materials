def format_data_for_display(people):
    return [
        f"{person['given_name']} {person['family_name']}: {person['title']}"
        for person in people
    ]


def format_data_for_excel(people):
    lines = ["given,family,title"]
    for person in people:
        lines.append(
            f"{person['given_name']},{person['family_name']},{person['title']}"
        )
    return "\n".join(lines) + "\n"
