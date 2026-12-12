from django.contrib.auth.views import(
    LoginView, 
    LogoutView
)

from django.views.generic import CreateView

# Imports Django's built in user registration form 
from django.contrib.auth.forms import UserCreationForm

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
    form_class = UserCreationForm
    # Specifies registration HTML Template
    template_name = "accountsTemplates/register.html"
    # Redirects users to login after registration
    success_url = reverse_lazy("login")