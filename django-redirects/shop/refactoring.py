"""Pitfalls: Redirects That Just Won't Redirect."""

from django.shortcuts import redirect, render

from .models import Product


def product_view(request, product_id):
    try:
        product = Product.objects.get(pk=product_id)
    except Product.DoesNotExist:
        return redirect("/")
    return render(request, "shop/product_detail.html", {"product": product})


# The refactored version below has a bug: the redirect never happens.


def get_product_or_redirect(product_id):
    try:
        return Product.objects.get(pk=product_id)
    except Product.DoesNotExist:
        return redirect("/")


def broken_product_view(request, product_id):
    product = get_product_or_redirect(product_id)
    return render(request, "shop/product_detail.html", {"product": product})
