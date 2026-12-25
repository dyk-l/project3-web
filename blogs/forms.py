from django import forms
from .models import BlogPost


class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        # 客户端只能填写这两项，作者由登录会话确定。
        fields = ["title", "text"]
        widgets = {"text": forms.Textarea(attrs={"rows": 9})}
