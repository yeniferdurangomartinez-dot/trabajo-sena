from django import forms
from .models import Usuario


class UsuarioForm(forms.ModelForm):

    class Meta:
        model = Usuario
        fields = "__all__"

        widgets = {

            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ingrese el nombre"
            }),

            "apellido": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ingrese el apellido"
            }),

            "correo": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "correo@ejemplo.com"
            }),

            "documento": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Número de documento"
            }),

            "telefono": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "3001234567"
            }),

            "contrasena": forms.PasswordInput(attrs={
                "class": "form-control",
                "placeholder": "Contraseña"
            }),

            "rol": forms.Select(
                choices=[
                    ("Administrador", "Administrador"),
                    ("Aspirante", "Aspirante"),
                    ("Empresa", "Empresa")
                ],
                attrs={
                    "class": "form-select"
                }
            ),

            "activo": forms.CheckboxInput(attrs={
                "class": "form-check-input"
            }),

        }