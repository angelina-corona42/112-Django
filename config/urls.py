"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/

Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    #Django administration page
    path('admin/', admin.site.urls),

    # Connect the pages application URLS 
    path('', include('pages.urls')),

    #Connect the posts application URLS
    path('posts/', include('posts.urls')),

    #Connect the account appplicaton URLS
    path('accounts/', include('accounts.urls')),
]

# path() defines a URL route
# include() connects another application's URL configuration
# urlpatterns contains the available routes

