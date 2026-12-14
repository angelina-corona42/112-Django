# Imports Django's built-in form tools
from django import forms

# Imports Django's default user registration form
from django.contrib.auth.forms import UserCreationForm

# Imports Django's built-in User model
from django.contrib.auth.models import User

# Creates a custom registration form using Django's built in form
class SignUpForm(UserCreationForm):

    # Adds a required email field to the form 
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    # Validates the user's email
    def clean_email(self):

        # Retrieves the email entered in registration form
        email = self.cleaned_data.get("email")

        # Checks if email already exists
        if User.objects.filter(email__iexact=email).exists():

            # Displays an error if email exists
            raise forms.ValidationError(
                "A user with that email exists"
            )
        return email