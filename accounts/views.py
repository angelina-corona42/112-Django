from django.contrib.auth.views import(
    LoginView, 
    LogoutView, 
    PasswordChangeView, 
    PasswordChangeDoneView, 
    PasswordResetView, 
    PasswordResetDoneView,
    PasswordResetConfirmView, 
    PasswordResetCompleteView
)

from django.views.generic import CreateView

# Imports custom registration forms from form.py  
from .forms import SignUpForm

from django.urls import reverse_lazy
# 'reverse_lazy allows django to look up a URL by its name when needed

#---- LOGIN VIEW ---- 

# Inherits Django's built in login funtionality
# Overrides teh default template with our own HTML page
class CustomLoginView(LoginView):
    template_name = "accountsTemplates/login.html"

class CustomLogoutView(LogoutView):
    next_page = "/" # Represents the home page 

# ---- REGISTRATION VIEW ---- 
class RegisterView(CreateView):
    # Uses built in registration form
    form_class = SignUpForm
    # Specifies registration HTML Template
    template_name = "accountsTemplates/register.html"
    # Redirects users to login after registration
    success_url = reverse_lazy("login")

# ----- PASSWORD CHANGE VIEW ----
class CustomPasswordChangeView(PasswordChangeView):

    # Specifies the password change HTML template
    template_name = "accountsTemplates/change_password.html"

    # Redirects the user after success
    success_url = reverse_lazy("change_password_done")

# ---- PASSWORD CHANGE DONE VIEW ----

# Inherits Django's built in password change confirmation 
class CustomPasswordChangeDoneView(PasswordChangeDoneView):

    # Displays the confirmation page after success
    template_name = "accountsTemplates/change_password_done.html"

# ---- PASSWORD RESET ----

# Allows users to request a password reset
class CustomPasswordaResetView(PasswordResetView):

    # Displays the password reset request form
    template_name = "accountsTemplates/password_reset.html"

    # Specifies the email template containing the reset link 
    email_template_name = "accountsTemplates/password_reset_email.html"

    # Redirects the user after submitting
    success_url = reverse_lazy("password_reset_done")

# ---- PASSWORD RESET DONE -----

# Displays confirmation after a password reset request
class CustomPasswordResetDoneView(PasswordResetDoneView):

    template_name = "accountsTemplates/password_reset_done.html"

# ----- PASSWORD RESET CONFIRM -----
class CustomPasswordResetConfirmView(PasswordResetConfirmView):

    # Displays new password form
    template_name = "accountsTemplates/password_reset_confirm.html"

    # Redirects the user after success
    success_url = reverse_lazy("password_reset_complete")

# ----- PASSWORD RESET COMPLETE ----

# Confirms the password reset is complete
class CustomPasswordResetCompleteView(PasswordResetCompleteView):

    template_name = "accountsTemplates/password_reset_complete.html"