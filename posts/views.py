from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.urls import reverse_lazy
from django.contrib.auth.models import User
from .models import Post
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .forms import CommentForm
from django.views.generic import FormView
from django.shortcuts import redirect
from django.core.exceptions import PermissionDenied
from django.views import View
from django.shortcuts import redirect, get_object_or_404, render


# Create your views here.
class PostListView(ListView):  # GET Request
    # template_name attribute renders a specific html
    template_name = "postsTemplates/list.html"
    # models attribute let django know from which model (table) we want to retrieve the data
    model = Post
    # context_object_name attribute allows us to change the key name on the conteext to call it inside the templates
    context_object_name = "posts"

    # Retrieves context from the parent class
    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        # Displays the context dictonary in the terminal
        print(context)

        return context

    # Overrides the default QuerySet
    def get_queryset(self):

        # Retrieves only posts with a Published status
        return Post.objects.filter(status__name="Published")


# ---- DRAFTS CONNECTED TO USER ----


# Displays drafts belonging to the logged-in user
class DraftListView(LoginRequiredMixin, PostListView):

    # Overrides the QuerySet inherited from PostListView
    def get_queryset(self):
        return Post.objects.filter(status__name="Draft", author=self.request.user)


# ----- ARCHIVED POSTS ----


# Displays archived posts belonging to the logged-in user
class ArchivedListView(LoginRequiredMixin, PostListView):

    # Retrieves only the current user's archived posts
    def get_queryset(self):
        return Post.objects.filter(status__name="Archived", author=self.request.user)


# ---- DETAIL VIEW - READ ONE RECORD ----

# GET Request -> Returns a single object.


# Displays an individual post based on user permissions
class PostDetailView(UserPassesTestMixin, DetailView):

    model = Post
    template_name = "postsTemplates/detail.html"
    context_object_name = "post"

    # Determines whether the user can view the post
    def test_func(self):

        # Retrieves the individual post
        post = self.get_object()

        # Published posts are accessible to everyone
        if post.status and post.status.name == "Published":
            return True

        # Private posts are only accessible to their author
        return self.request.user.is_authenticated and post.author == self.request.user

    # Adds the comment form to the template context
    def get_context_data(self, **kwargs):

        # Retrieves the existing context from the parent class
        context = super().get_context_data(**kwargs)

        # Creates an empty comment form
        context["form"] = CommentForm()

        # Returns the updated context to the HTML template
        return context


# ------ COMMENT SECTION -----


# Handles the submission of new comments
class PostCommentFormView(LoginRequiredMixin, FormView):

    form_class = CommentForm

    # Executes when the comment form passes validation
    def form_valid(self, form):

        # Retrieves the post or returns a 404 if it does not exist
        post = get_object_or_404(Post, pk=self.kwargs["pk"])

        # Prevents users from commenting on another user's private posts
        if post.status is None or post.status.name != "Published":
            if post.author != self.request.user:
                raise PermissionDenied

        # Creates the comment without saving it yet
        comment = form.save(commit=False)

        # Assigns the logged-in user as the comment author
        comment.author = self.request.user

        # Saves the comment to the database
        comment.save()

        # Connects the comment to the post
        comment.posts.add(post)

        # Redirects the user back to the individual post
        return redirect("post_detail", pk=post.pk)

    # Executes when the comment form fails validation
    def form_invalid(self, form):

        # Retrieves the individual post
        post = get_object_or_404(Post, pk=self.kwargs["pk"])

        # Protects private posts from unauthorized users
        if post.status is None or post.status.name != "Published":
            if post.author != self.request.user:
                raise PermissionDenied

        # Returns the original page with validation errors
        return render(
            self.request, "postsTemplates/detail.html", {"post": post, "form": form}
        )


# ---- COMBINED POST VIEW ----


# Handles both GET and POST requests for an individual post
class PostView(View):

    # GET: Displays the post and its comment form
    def get(self, request, *args, **kwargs):
        view = PostDetailView.as_view()
        return view(request, *args, **kwargs)

    # POST: Processes a submitted comment
    def post(self, request, *args, **kwargs):
        view = PostCommentFormView.as_view()
        return view(request, *args, **kwargs)


# ---- CREATE VIEW - CREATE A RECORD ----


# GET Request -> Displays an empty form.
# POST Request -> Creates a new object.


class PostCreateView(LoginRequiredMixin, CreateView):

    template_name = "postsTemplates/new.html"

    model = Post

    # Determines which model fields appear in the HTML.
    fields = ["title", "subtitle", "body", "status"]

    # Runs additional logic before saving the object.
    def form_valid(self, form):

        # Temporarily assigns the first user as the author.
        form.instance.author = self.request.user

        # Continues the parent class's form-saving process.
        return super().form_valid(form)


# ---- UPDATE VIEW - UPDATE A RECORD ----


# GET Request -> Displays a form with existing values.
# POST Request -> Updates the existing record.


class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):

    template_name = "postsTemplates/edit.html"

    model = Post

    fields = ["title", "subtitle", "body", "status"]

    # Checks whether the logged-in user owns the post
    def test_func(self):

        # Retrieves the individual post
        post = self.get_object()

        # Returns True if the current user is the author
        return post.author == self.request.user


# ---- DELETE VIEW - DELETE A RECORD ----

# GET Request -> Displays a confirmation form.
# POST Request -> Deletes the existing record.


# Allows users to delete only their own posts
class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):

    model = Post
    template_name = "postsTemplates/delete.html"

    # Redirects the user to the Journal after deletion
    success_url = reverse_lazy("post_list")

    # Checks whether the logged-in user owns the post
    def test_func(self):

        # Retrieves the individual post
        post = self.get_object()

        # Returns True if the current user is the author
        return post.author == self.request.user
