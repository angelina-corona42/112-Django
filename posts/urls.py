from django.urls import path
from .views import (
    PostListView,
    PostDetailView,
    PostCreateView,
    PostUpdateView,
    PostDeleteView,
    DraftListView,
    ArchivedListView,
    PostView,
)

# Contains all URL patterms for the posts app
# This is the child configuration
urlpatterns = [
    # Displays all posts.
    path("list/", PostListView.as_view(), name="post_list"),
    # Handles displaying individual posts and submitting comments
    path("<int:pk>/", PostView.as_view(), name="post_detail"),
    # Creates a new post.
    path("new/", PostCreateView.as_view(), name="post_new"),
    # Updates a specific post.
    path("edit/<int:pk>/", PostUpdateView.as_view(), name="post_edit"),
    # Deletes a specific post.
    path("delete/<int:pk>/", PostDeleteView.as_view(), name="post_delete"),
    # URL for displaying the current user's draft posts
    path("drafts/", DraftListView.as_view(), name="post_drafts"),
    # Displays the current user's archived posts
    path("archived/", ArchivedListView.as_view(), name="post_archived"),
]


"""
SQL EQUIVALENTS - CLASS NOTES

ListView:
SELECT * FROM posts_post;

DetailView:
SELECT * FROM posts_post WHERE id = ?;

CreateView:
INSERT INTO posts_post (title, subtitle, ...)
VALUES (...);

UpdateView:
UPDATE posts_post
SET column1 = value1, column2 = value2
WHERE id = ?;

DeleteView:
DELETE FROM posts_post WHERE id = ?;
"""
