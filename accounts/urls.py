from django.urls import path
from .views import CustomLoginView
from .views import CustomLogoutView
from .views import RegisterView

urlpatterns = [
    # Login Path 
    path('login/', CustomLoginView.as_view(), name ="login"),

    # Logout Path
    path('logout/', CustomLogoutView.as_view(), name = "logout"),

    # Registration Path
    path('register/', RegisterView.as_view(), name="register")

]