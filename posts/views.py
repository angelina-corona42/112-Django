from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)
from django.urls import reverse_lazy
from django.contrib.auth.models import User
from .models import Post


# Create your views here.
class PostListView(ListView): # GET Request
    # template_name attribute renders a specific html
    template_name = "postsTemplates/list.html"
    # models attribute let django know from which model (table) we want to retrieve the data
    model = Post
    # context_object_name attribute allows us to change the key name on the conteext to call it inside the templates 
    context_object_name = "posts"

    # Retrieves context from the parent class
    def get_context_data(self,**kwargs):

        context = super().get_context_data(**kwargs)

    # Displays the context dictonary in the terminal
        print(context)

        return context 

# ---- DETAIL VIEW - READ ONE RECORD ----

# GET Request -> Returns a single object.

class PostDetailView(DetailView):

    template_name = "postsTemplates/detail.html"

    model = Post

    # Singular because we are retrieving one object.
    context_object_name = "post"



# ---- CREATE VIEW - CREATE A RECORD ----


# GET Request -> Displays an empty form.
# POST Request -> Creates a new object.

class PostCreateView(CreateView):

    template_name = "postsTemplates/new.html"

    model = Post

    # Determines which model fields appear in the HTML.
    fields = ["title", "subtitle", "body"]

    # Runs additional logic before saving the object.
    def form_valid(self, form):

        # Temporarily assigns the first user as the author.
        form.instance.author = User.objects.first()

        # Continues the parent class's form-saving process.
        return super().form_valid(form)



# ---- UPDATE VIEW - UPDATE A RECORD ----


# GET Request -> Displays a form with existing values.
# POST Request -> Updates the existing record.

class PostUpdateView(UpdateView):

    template_name = "postsTemplates/edit.html"

    model = Post

    fields = ["title", "subtitle", "body"]


# ---- DELETE VIEW - DELETE A RECORD ----

# GET Request -> Displays a confirmation form.
# POST Request -> Deletes the existing record.

class PostDeleteView(DeleteView):

    template_name = "postsTemplates/delete.html"

    model = Post

    # Redirects the user after successfully deleting a post.
    success_url = reverse_lazy("post_list")