from django.urls import path, include
from .views import UserRegisterView, UserLoginView, UserLogoutView, ListPostView, CreatePostView, EditPostView, \
    DeletePostView, SocialListPostView, SocialDetailPost, DetailPostView

urlpatterns = [
    path("register/", UserRegisterView.as_view(),name='register'),
    path('login/',UserLoginView.as_view(),name='login'),
    path('logout/',UserLogoutView.as_view(),name='log_out'),
    path('',ListPostView.as_view(),name='lists'),
    path('createPost/',CreatePostView.as_view(),name='create_post'),
    path('editPost/<int:pk>/',EditPostView.as_view(),name='edit_post'),
    path('detailPost/<int:pk>/',DetailPostView.as_view(),name='detail_post'),
    path('deletePost/<int:pk>/',DeletePostView.as_view(),name='delete_post'),
    path('socialPost/',SocialListPostView.as_view(),name='social_post'),
    path('socialDetail/<int:pk>/',SocialDetailPost.as_view(),name='social_detail'),
    path('accounts/', include('allauth.urls')),
]