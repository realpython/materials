from django.urls import path
from django.views.generic.base import RedirectView

from . import loops, query_strings, refactoring, views

urlpatterns = [
    path("", views.page, {"text": "Home"}, name="home"),
    # Django Redirects: A Super Simple Example
    path("redirect/", views.redirect_view),
    path("redirect-success/", views.redirect_success_view),
    # Why Redirect
    path("contact/", views.contact_view, name="contact"),
    path("success/", views.success_view, name="success_view"),
    # Redirects in Django
    path("hand-crafted/", views.hand_crafted_redirect_view),
    path("response-redirect/", views.response_redirect_view),
    path("redirect/success/", views.redirect_success_view),
    # The redirect() Function
    path("model-redirect/", views.model_redirect_view),
    path("fixed-featured/", views.fixed_featured_product_view),
    path("featured/", views.featured_product_view),
    path(
        "product/<product_id>/",
        views.product_detail_view,
        name="product_detail",
    ),
    path("products/<int:product_id>/", views.product_detail_view),
    # The RedirectView Class-Based View
    path("search/<term>/", views.SearchRedirectView.as_view()),
    path(
        "search-inline/<term>/",
        RedirectView.as_view(url="https://www.google.com/?q=%(term)s"),
    ),
    path("random-animal/", views.RandomAnimalView.as_view()),
    path("random-animal-fbv/", views.random_animal_view),
    path("dog/", views.animal_view, {"animal": "dog"}),
    path("cat/", views.animal_view, {"animal": "cat"}),
    path("parrot/", views.animal_view, {"animal": "parrot"}),
    # Passing Parameters With Redirects
    path("some-view/", query_strings.some_view),
    path("products/", query_strings.product_view, name="product_view"),
    # Special Redirect Codes
    path("temporary-redirect/", views.temporary_redirect_view),
    # Pitfalls: Redirects That Just Won't Redirect
    path("refactoring/<int:product_id>/", refactoring.product_view),
    path(
        "refactoring-broken/<int:product_id>/",
        refactoring.broken_product_view,
    ),
    # Pitfalls: Redirects That Just Won't Stop Redirecting
    path("loop/a/", loops.a_view, name="a_view"),
    path("loop/b/", loops.another_view, name="another_view"),
    path(
        "loop/featured/",
        loops.featured_products_view,
        name="featured_products_view",
    ),
    # Same URL name as query_strings.product_view: reverse() picks the
    # pattern whose arguments match.
    path(
        "loop/product/<int:product_id>/",
        loops.product_view,
        name="product_view",
    ),
]
