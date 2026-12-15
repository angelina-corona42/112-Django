from django.contrib import admin
from .models import Post, Status, Comment

# Register your models here.
admin.site.register(Post)

# Register the status model
admin.site.register(Status)

# Register the comment model
admin.site.register(Comment)
