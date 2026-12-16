from random import choice

from django.conf import settings
from django.http import (
    HttpResponse,
    HttpResponseRedirect,
)
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic.base import RedirectView

from .forms import ContactForm
from .models import Product


def page(request, text):
    return render(request, "shop/page.html", {"text": text})


# Django Redirects: A Super Simple Example


def redirect_view(request):
    response = redirect("/redirect-success/")
    return response


def redirect_success_view(request):
    return page(request, "You were redirected successfully.")


# Why Redirect


def send_message(name, message):
    # Code for actually sending the message goes here
    print(f"Message from {name}: {message}")


def contact_view(request):
    # The request method 'POST' indicates
    # that the form was submitted
    if request.method == "POST":  # 1
        # Create a form instance with the submitted data
        form = ContactForm(request.POST)  # 2
        # Validate the form
        if form.is_valid():  # 3
            # If the form is valid, perform some kind of
            # operation, for example sending a message
            send_message(
                form.cleaned_data["name"], form.cleaned_data["message"]
            )
            # After the operation was successful,
            # redirect to some other page
            return redirect("/success/")  # 4
    else:  # 5
        # Create an empty form instance
        form = ContactForm()

    return render(request, "shop/contact_form.html", {"form": form})


def success_view(request):
    return page(request, "Your message was sent.")


# Redirects in Django


def hand_crafted_redirect_view(request):
    response = HttpResponse(status=302)
    response["Location"] = "/redirect/success/"
    return response


def response_redirect_view(request):
    return HttpResponseRedirect("/redirect/success/")


# The redirect() Function


def model_redirect_view(request):
    product = Product.objects.filter(featured=True).first()
    return redirect(product)


def fixed_featured_product_view(request):
    product_id = settings.FEATURED_PRODUCT_ID
    return redirect("product_detail", product_id=product_id)


def featured_product_view(request):
    return redirect("/products/42/")


def product_detail_view(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    return render(request, "shop/product_detail.html", {"product": product})


# The RedirectView Class-Based View


class SearchRedirectView(RedirectView):
    url = "https://www.google.com/?q=%(term)s"


class RandomAnimalView(RedirectView):
    animal_urls = ["/dog/", "/cat/", "/parrot/"]
    permanent = True

    def get_redirect_url(self, *args, **kwargs):
        return choice(self.animal_urls)


def random_animal_view(request):
    animal_urls = ["/dog/", "/cat/", "/parrot/"]
    return redirect(choice(animal_urls))


def animal_view(request, animal):
    return page(request, f"Here's a {animal}.")


# Special Redirect Codes


def temporary_redirect_view(request):
    response = redirect("success_view")
    response.status_code = 307
    return response
