from datetime import date, time

from django.http import HttpResponse
from django.shortcuts import render
from django.template import Context, Template


def citizen_kane(request):
    content = """{{movie}} was released in {{year}}"""
    template = Template(content)
    context = Context({"movie": "Citizen Kane", "year": 1941})

    result = template.render(context)
    return HttpResponse(result)


def casablanca(request):
    return render(request, "simple.txt", {"movie": "Casablanca", "year": 1942})


def maltese_falcon(request):
    return render(
        request,
        "falcon.html",
        {"movie": "Maltese Falcon", "year": 1941},
    )


def psycho(request):
    data = {
        "movie": "Psycho",
        "year": 1960,
        "is_scary": True,
        "color": False,
        "tomato_meter": 96,
        "tomato_audience": 95,
    }
    return render(request, "psycho.html", data)


def listing(request):
    data = {
        "movies": [
            (
                "Citizen Kane",  # Movie
                1941,  # Year
            ),
            (
                "Casablanca",
                1942,
            ),
            (
                "Psycho",
                1960,
            ),
        ]
    }
    return render(request, "listing.html", data)


def tags(request):
    data = {
        "movies": ["Citizen Kane", "Casablanca", "Psycho"],
        "my_text": "Hello <b>world</b>",
        "is_scary": True,
    }
    return render(request, "tags.html", data)


def filters(request):
    data = {
        "elephant": "Elephant",
        "motel": "Bates Motel",
        "goodies": ["popcorn", "peanuts", "cola"],
        "num_boxes": 0,
        "num_cherries": 1,
        "release_date": date(1941, 9, 5),
        "showing_at": time(21, 30),
        "premiere": date(1941, 5, 1),
    }
    return render(request, "filters.html", data)
