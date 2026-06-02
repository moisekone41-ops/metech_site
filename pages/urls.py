from django.urls import path

from .views import home, services, about, contact, projects

urlpatterns = [
    path("", home, name="home"),
    path("services/", services, name="services"),
    path("a-propos/", about, name="about"),
    path("contact/", contact, name="contact"),
    path("realisations/", projects, name="projects"),
]