from django.test import TestCase, override_settings

from .models import Product
from .responses import HttpResponseTemporaryRedirect


class RedirectTests(TestCase):
    def assertRedirect(self, path, location, status=302):
        response = self.client.get(path)
        self.assertEqual(response.status_code, status)
        self.assertEqual(response["Location"], location)

    def test_simple_example(self):
        self.assertRedirect("/redirect/", "/redirect-success/")

    def test_contact_form_redirects_after_post(self):
        response = self.client.post(
            "/contact/", {"name": "Ada", "message": "Hello"}
        )
        self.assertRedirects(response, "/success/")

    def test_contact_form_renders_on_get(self):
        self.assertEqual(self.client.get("/contact/").status_code, 200)

    def test_response_classes(self):
        self.assertRedirect("/hand-crafted/", "/redirect/success/")
        self.assertRedirect("/response-redirect/", "/redirect/success/")

    @override_settings(FEATURED_PRODUCT_ID=7)
    def test_redirect_function(self):
        product = Product.objects.create(name="Mug", featured=True)
        self.assertRedirect("/model-redirect/", f"/product/{product.pk}/")
        self.assertRedirect("/fixed-featured/", "/product/7/")
        self.assertRedirect("/featured/", "/products/42/")

    def test_redirect_view(self):
        url = "https://www.google.com/?q=kittens"
        self.assertRedirect("/search/kittens/", url)
        self.assertRedirect("/search-inline/kittens/", url)

    def test_random_animal(self):
        animals = ["/dog/", "/cat/", "/parrot/"]
        response = self.client.get("/random-animal/")
        self.assertEqual(response.status_code, 301)
        self.assertIn(response["Location"], animals)
        response = self.client.get("/random-animal-fbv/")
        self.assertEqual(response.status_code, 302)
        self.assertIn(response["Location"], animals)

    def test_query_string(self):
        self.assertRedirect("/some-view/", "/products/?category=42")
        response = self.client.get("/products/?category=42")
        self.assertContains(response, "Products in category 42")

    def test_special_codes(self):
        self.assertRedirect("/temporary-redirect/", "/success/", status=307)
        response = HttpResponseTemporaryRedirect("/success/")
        self.assertEqual(response.status_code, 307)

    def test_refactoring_pitfall(self):
        self.assertRedirect("/refactoring/999/", "/")
        # The refactored view swallows the redirect and renders the page
        response = self.client.get("/refactoring-broken/999/")
        self.assertEqual(response.status_code, 200)

    def test_redirect_loops(self):
        self.assertRedirect("/loop/a/", "/loop/b/")
        self.assertRedirect("/loop/b/", "/loop/a/")
        product = Product.objects.create(
            name="Lamp", featured=True, in_stock=False
        )
        self.assertRedirect("/loop/featured/", f"/loop/product/{product.pk}/")
        self.assertRedirect(f"/loop/product/{product.pk}/", "/loop/featured/")
