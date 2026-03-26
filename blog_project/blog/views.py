from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import  redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib.auth.forms import AuthenticationForm
from .forms import UserRegisterForm,PostCreateForm
from .models import Post, Comment


# from django.views.generic import R
# Create your views here.

class UserRegisterView(CreateView):
    model = User
    form_class = UserRegisterForm
    template_name = 'blog/register.html'
    context_object_name = 'form'
    success_url = reverse_lazy('login')

class UserLoginView(LoginView):
    form_class = AuthenticationForm
    template_name = 'blog/login.html'

    def get_success_url(self):
        return reverse_lazy('lists')

class UserLogoutView(LogoutView):
    template_name = 'blog/logout.html'
    next_page = 'login'
    http_method_names = ['get', 'post']


class ListPostView(LoginRequiredMixin,ListView):
    model = Post
    template_name = 'blog/listView.html'
    context_object_name = 'posts'

    def get_queryset(self):
        user = self.request.user
        if(user.groups.filter(name='Admin').exists()):
            return Post.objects.all()

        return Post.objects.filter(author=self.request.user)

class CreatePostView(LoginRequiredMixin,UserPassesTestMixin,CreateView):
    form_class = PostCreateForm
    template_name = 'blog/createView.html'
    context_object_name = 'form'
    success_url = reverse_lazy('lists')

    def test_func(self):
        return not self.request.user.socialaccount_set.exists()

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class EditPostView(LoginRequiredMixin,UserPassesTestMixin,UpdateView):
    model = Post
    form_class = PostCreateForm
    template_name = 'blog/editView.html'
    context_object_name = 'post_edit'
    success_url = reverse_lazy('lists')
    def test_func(self):
        post = self.get_object()
        if self.request.user.groups.filter(name='Admin').exists():
            return True

        return post.author == self.request.user


class DetailPostView(LoginRequiredMixin,UserPassesTestMixin,DetailView):
    model = Post
    template_name = 'blog/detailView.html'
    context_object_name = 'post'

    def test_func(self):
        return not self.request.user.socialaccount_set.exists()


class DeletePostView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):
    model = Post
    template_name = 'blog/deleteView.html'
    context_object_name = 'post'
    success_url = reverse_lazy('lists')

    def test_func(self):
        return self.request.user.groups.filter(name= 'Admin').exists()

class SocialListPostView(LoginRequiredMixin,UserPassesTestMixin,ListView):
    model = Post
    template_name = 'blog/listComment.html'
    context_object_name = 'posts'
    def test_func(self):
        return self.request.user.socialaccount_set.exists()

class SocialDetailPost(LoginRequiredMixin,UserPassesTestMixin,DetailView):
    model = Post
    template_name = 'blog/createCommnent.html'
    context_object_name = 'post'

    def test_func(self):
        return self.request.user.socialaccount_set.exists()

    def post(self, request, *args, **kwargs):
        post = self.get_object()

        comment_text = request.POST.get('comment')
        Comment.objects.create(
            user = request.user,
            post = post,
            text = comment_text
        )
        return redirect('social_post')
