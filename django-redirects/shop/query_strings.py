"""Passing Parameters With Redirects."""

from urllib.parse import urlencode

from django.shortcuts import redirect, render
from django.urls import reverse


def some_view(request):
    category_id = 42
    base_url = reverse("product_view")  # 1 /products/
    query_string = urlencode({"category": category_id})  # 2 category=42
    url = "{}?{}".format(base_url, query_string)  # 3 /products/?category=42
    return redirect(url)  # 4


def product_view(request):
    category_id = request.GET.get("category")  # 5
    # Do something with category_id
    return render(
        request,
        "shop/page.html",
        {"text": f"Products in category {category_id}"},
    )
