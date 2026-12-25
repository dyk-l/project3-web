from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import BlogPost


class BlogTests(TestCase):
    def setUp(self):
        self.a = get_user_model().objects.create_user("Mina")
        self.b = get_user_model().objects.create_user("Kai")
        self.post = BlogPost.objects.create(owner=self.a, title="原题", text="正文")
        self.url = f"/posts/{self.post.pk}/edit/"

    def test_public(self):
        self.assertContains(self.client.get("/"), "原题")
        self.assertContains(self.client.get(f"/posts/{self.post.pk}/"), "正文")

    def test_guest(self):
        for path in ["/new/", self.url]:
            for method in [self.client.get, self.client.post]:
                self.assertRedirects(method(path), "/login/?next=" + path)

    def test_create(self):
        self.client.force_login(self.a)
        self.client.post("/new/", {"title": "新作", "text": "记录", "owner": self.b.pk})
        self.assertEqual(BlogPost.objects.first().owner, self.a)
        self.assertEqual(BlogPost.objects.count(), 2)

    def test_edit(self):
        self.client.force_login(self.a)
        self.assertContains(self.client.get(self.url), "原题")
        self.client.post(self.url, {"title": "修改", "text": "更新"})
        self.post.refresh_from_db()
        self.assertEqual((self.post.title, self.post.text, self.post.owner), ("修改", "更新", self.a))
        self.assertEqual(BlogPost.objects.count(), 1)

    def test_denied(self):
        self.client.force_login(self.b)
        self.assertEqual(self.client.get(self.url).status_code, 403)
        response = self.client.post(self.url, {"title":"改写", "text":"覆盖"})
        self.assertEqual(response.status_code, 403)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "原题")
