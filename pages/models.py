from django.db import models


class ContactMessage(models.Model):
    name = models.CharField("Nom", max_length=100)
    email = models.EmailField("Email")
    message = models.TextField("Message")
    created_at = models.DateTimeField("Date d'envoi", auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"

    class Meta:
        verbose_name = "Message de contact"
        verbose_name_plural = "Messages de contact"
