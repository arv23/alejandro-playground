from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("collection/", views.gather_collection, name="gather_collection"),
    path("about/", views.about, name="about"),
]