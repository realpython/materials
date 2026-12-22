"""Pitfalls: Redirects That Just Won't Stop Redirecting."""

from django.shortcuts import redirect, render

from .models import Product


def a_view(request):
    return redirect("another_view")


def another_view(request):
    return redirect("a_view")


def featured_products_view(request):
    featured_products = Product.objects.filter(featured=True)
    if len(featured_products) == 1:
        return redirect("product_view", product_id=featured_products[0].id)
    return render(
        request, "shop/featured_products.html", {"product": featured_products}
    )


def product_view(request, product_id):
    try:
        product = Product.objects.get(pk=product_id, in_stock=True)
    except Product.DoesNotExist:
        return redirect("featured_products_view")
    return render(request, "shop/product_detail.html", {"product": product})
