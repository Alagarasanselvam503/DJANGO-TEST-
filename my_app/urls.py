from django.urls import path
from my_app.views import*


urlpatterns = [
    path('detiles/',get_input,name="input"),
]
