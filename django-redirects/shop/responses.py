from django.http.response import HttpResponseRedirectBase


class HttpResponseTemporaryRedirect(HttpResponseRedirectBase):
    status_code = 307
