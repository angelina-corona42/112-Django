from django.contrib import admin
from .models import Post, Status

# Register your models here.
admin.site.register(Post)

# Register the status model
admin.site.register(Status)