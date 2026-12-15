from django import forms
from .models import Comment

# ---- CUSTOM COMMENT FORM ----


# Automatically generates a form from the Comment model
class CommentForm(forms.ModelForm):

    # Configures the form
    class Meta:

        # Specifies which model the form uses
        model = Comment

        # Specifies which fields the user can fill out
        fields = ["body"]
