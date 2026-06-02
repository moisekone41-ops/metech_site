from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(
        label="Nom / Entreprise",
        max_length=100,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Ex. Responsable maintenance - Société minière",
        }),
    )
    email = forms.EmailField(
        label="Email professionnel",
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "exemple@entreprise.com",
        }),
    )
    message = forms.CharField(
        label="Votre demande",
        widget=forms.Textarea(attrs={
            "class": "form-control",
            "rows": 5,
            "placeholder": "Décrivez l’équipement, le problème, la localisation et le niveau d’urgence.",
        }),
    )
