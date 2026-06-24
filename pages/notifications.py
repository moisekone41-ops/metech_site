from django.conf import settings
from django.core.mail import send_mail


def send_contact_notification(name, email, message):
    """Envoie un e-mail à ME-TECH lors d'une nouvelle demande contact."""
    recipient = settings.CONTACT_NOTIFICATION_EMAIL
    if not recipient or not settings.EMAIL_HOST_USER:
        return False

    subject = f"[ME-TECH] Nouvelle demande de {name}"
    body = (
        f"Nom / entreprise : {name}\n"
        f"Email : {email}\n\n"
        f"Message :\n{message}\n"
    )

    send_mail(
        subject=subject,
        message=body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[recipient],
        fail_silently=False,
    )
    return True
