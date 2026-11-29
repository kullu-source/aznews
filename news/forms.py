from django import forms

from .models import ContactMessage


class ContactMessageForm(forms.ModelForm):
    privacy_acknowledged = forms.BooleanField(
        required=True,
        label="I understand my details will be stored so AZ News can respond.",
    )

    class Meta:
        model = ContactMessage
        fields = (
            "name",
            "email",
            "subject",
            "message",
            "privacy_acknowledged",
        )
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "subject": forms.TextInput(attrs={"class": "form-control"}),
            "message": forms.Textarea(
                attrs={"class": "form-control", "rows": 6}
            ),
        }
