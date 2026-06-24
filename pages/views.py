from django.shortcuts import render

from pages.templates.forms import ContactForm
from pages.notifications import send_contact_notification
from .models import ContactMessage


def home(request):
    return render(request, "pages/home.html")


def services(request):
    return render(request, "pages/services.html")


def about(request):
    return render(request, "pages/about.html")

def contact(request):
    form = ContactForm()
    success = False

    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data["name"]
            email = form.cleaned_data["email"]
            message = form.cleaned_data["message"]

            ContactMessage.objects.create(name=name, email=email, message=message)

            try:
                send_contact_notification(name, email, message)
            except Exception:
                pass

            success = True
            form = ContactForm()

    return render(request, "pages/contact.html", {
        "form": form,
        "success": success,
    })

def projects(request):
    return render(request, "pages/projects.html")
