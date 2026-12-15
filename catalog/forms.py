from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import PriceAlert, Review


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["rating", "comment"]
        widgets = {
            "rating": forms.Select(attrs={"class": "form-select"}),
            "comment": forms.Textarea(
                attrs={"class": "form-control", "rows": 4, "placeholder": "Share your experience with this product."}
            ),
        }


class PriceAlertForm(forms.ModelForm):
    class Meta:
        model = PriceAlert
        fields = ["target_price"]
        widgets = {
            "target_price": forms.NumberInput(
                attrs={"class": "form-control", "min": "1", "step": "0.01", "placeholder": "Target price"}
            )
        }


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={"class": "form-control"}))

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
        widgets = {"username": forms.TextInput(attrs={"class": "form-control"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name in ("password1", "password2"):
            self.fields[field_name].widget.attrs["class"] = "form-control"
