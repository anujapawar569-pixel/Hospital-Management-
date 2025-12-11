# users/forms.py

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

User = get_user_model()


class SignUpForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = [
            "username",
            "email",
            "first_name",
            "last_name",
            "role",        # ⚠️ role field तुझ्या User model मध्ये असायला हवा
            "password1",
            "password2",
        ]

        help_texts = {
            "username": "",
            "password1": "",
            "password2": "",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # common input classes (जर तुला class नको असेल तर इथे बदलू शकतेस)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({
                "class": "",
            })

        # placeholders
        self.fields["username"].widget.attrs["placeholder"] = "Enter Username"
        self.fields["email"].widget.attrs["placeholder"] = "Enter Email"
        self.fields["first_name"].widget.attrs["placeholder"] = "Enter First Name"
        self.fields["last_name"].widget.attrs["placeholder"] = "Enter Last Name"
        self.fields["password1"].widget.attrs["placeholder"] = "Enter Password"
        self.fields["password2"].widget.attrs["placeholder"] = "Confirm Password"
