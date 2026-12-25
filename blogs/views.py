from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BlogPostForm
from .models import BlogPost


def home(request):
    posts = BlogPost.objects.select_related("owner")
    return render(request, "home.html", {"posts": posts})


def detail(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)
    return render(request, "detail.html", {"post": post})


@login_required
def create(request):
    form = BlogPostForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        post = form.save(commit=False)
        post.owner = request.user
        post.save()
        messages.success(request, "文章已发布")
        return redirect("detail", pk=post.pk)
    return render(request, "editor.html", {"form": form})


@login_required
def edit(request, pk):
    post = get_object_or_404(BlogPost, pk=pk)
    # 先核对作者，再处理表单。直接提交 POST 也必须通过检查。
    if request.user.pk != post.owner_id:
        return render(request, "denied.html", {"post": post}, status=403)

    # instance 指向原记录，保存时更新同一行。
    data = request.POST if request.method == "POST" else None
    form = BlogPostForm(data, instance=post)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "修改已保存")
        return redirect("detail", pk=post.pk)
    return render(request, "editor.html", {"form": form, "post": post})
