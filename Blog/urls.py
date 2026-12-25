from django.contrib import admin
from django.contrib.auth import views as auth
from django.urls import path
from blogs import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("posts/<int:pk>/", views.detail, name="detail"),
    path("new/", views.create, name="create"),
    path("posts/<int:pk>/edit/", views.edit, name="edit"),
    path("login/", auth.LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", auth.LogoutView.as_view(), name="logout"),
]
