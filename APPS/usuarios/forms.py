from django.contrib.auth.forms import  AuthenticationForm, UserCreationForm
from .models import Usuario
from django import forms
class LoginForm(AuthenticationForm):
    pass

class UsuarioForm(UserCreationForm):
    class Meta:
        model= Usuario
        fields = ["username", "email", "telefono"]
        widgets = {
            "username": forms.TextInput(
                attrs={
                    "placeholder": "Ej. dulcedaniel",
                    "autocomplete": "username",
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "placeholder": "correo@ejemplo.com",
                    "autocomplete": "email",
                }
            ),
            "telefono": forms.TextInput(
                attrs={
                    "placeholder": "Ej. 3001234567",
                    "autocomplete": "tel",
                    "maxlength": "10",
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            existing = field.widget.attrs.get("class", "")
            if "form-control" not in existing.split():
                field.widget.attrs["class"] = f"{existing} form-control rounded-3".strip()
        
    def clean_telefono(self):
        telefono = (self.cleaned_data.get("telefono") or "").strip()
        return telefono or None