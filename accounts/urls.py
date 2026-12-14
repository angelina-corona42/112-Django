from django.urls import path
from .views import CustomLoginView
from .views import CustomLogoutView
from .views import RegisterView

# Import of Custom Password Forms
from .views import CustomPasswordChangeView
from .views import CustomPasswordChangeDoneView

# Import of Custom Password Reset
from .views import CustomPasswordaResetView
from .views import CustomPasswordResetDoneView
from .views import CustomPasswordResetConfirmView
from .views import CustomPasswordResetCompleteView


urlpatterns = [
    # Login Path 
    path('login/', CustomLoginView.as_view(), name ="login"),

    # Logout Path
    path('logout/', CustomLogoutView.as_view(), name = "logout"),

    # Registration Path
    path('register/', RegisterView.as_view(), name="register"),

    # Change Password Path
    path('change_password/', CustomPasswordChangeView.as_view(), name = "change_password"),

    # Displays conformation after password change
    path('change_password/done/', CustomPasswordChangeDoneView.as_view(), name = "change_password_done"),

    # Request Password Reset 
    path('password_reset/', CustomPasswordaResetView.as_view(), name = "password_reset"),

    # Password Reset Confirm
    path('password_reset/done/', CustomPasswordResetDoneView.as_view(), name="password_reset_done"),

    # Validates Reset Link and a new password
    path('reset/<uidb64>/<token>/', CustomPasswordResetConfirmView.as_view(), name = "password_reset_confirm"), 

    # Confirms the password was reset
    path('reset/done/', CustomPasswordResetCompleteView.as_view(), name ="password_reset_complete")

]