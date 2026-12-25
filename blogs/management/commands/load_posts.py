from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth import get_user_model
from django.db import transaction
from blogs.models import BlogPost

POSTS = [
    ("在深圳，沿着湖边走一圈", """从图书馆回宿舍有两条路。穿过教学楼最快，绕湖要多走十分钟。傍晚的时候，我常常选第二条。

今天湖面上有两栋楼。一栋亮着几扇窗，另一栋在水里，被晚风吹得东倒西歪。有人骑车从我身边经过，车铃响了两声，前面散步的两个人默契地往同一边让，又笑着分开了。

出门前我还在想一个数组的形状。程序没报错，结果却一直不对。走到桥边才想起来，我只看了最后有几行几列，忘了看看每一行里装的到底是什么。

到宿舍楼下，我在手机备忘录里添了一句：明天先拿六个数试试。剩下的路，安心看云。"""),
    ("用一句话找到一张照片", """我在搜索框里输入 a panda，十张照片中，熊猫排在第一，飞鸟排在第二。熊猫的分数是 0.713。可当我把照片传回去找文字，第一名的分数却变成了 0.812。

一开始我以为自己把矩阵转置错了。把两次查询的输入并排放在一起，才看出区别。第一次只有两个英文单词，第二次参与比较的是图库里的一整段说明和新闻标题。照片没变，文字变了。

后来我又搜了一次“在海边玩耍的狗”。图库里压根没有这张照片，系统却依旧把熊猫推到了第一名。

这次我终于知道该怎么读那张柱状图了。最高的柱子只告诉我，眼前这十张里它最接近。至于我想看的那只狗，很可能根本没来。"""),
    ("改了标题，文章编号为什么没变？", """这篇文章刚发布时叫《第一次写博客》。我把标题改掉，刷新页面，地址栏里仍然是 /posts/3/。回到首页数了数，文章也没有多出一篇。

关键藏在编辑表单里的 instance=post。打开页面时，它让表单显示旧标题和正文。点击保存时，它又告诉 Django，这些改动应该写回哪一条记录。

我换了个账号，把刚才的编辑地址粘进浏览器。页面返回 403。切回原账号，文章还好好地待在这里。

现在我可以放心改第四次标题了。"""),
    ("蝶恋花·寄怀", """清夜梦回香篆袅，欲折梅花，却怕春知道。
燕子未来寒食早，淡烟疏柳江南闹。
犹记花时同倚槛，暗麝盈盈，蹙损双螺小。
绣枕鸳鸯尘暗扫，一帘淡月和云捣。"""),
]


class Command(BaseCommand):
    help = "为指定作者添加断云客的四篇示例文章，保留已有同名文章"

    def add_arguments(self, parser):
        parser.add_argument("username")

    @transaction.atomic
    def handle(self, username, **options):
        user = get_user_model().objects.filter(username=username).first()
        if not user:
            raise CommandError("请先创建账号")
        if not user.first_name:
            user.first_name = "断云客"
            user.save(update_fields=["first_name"])
        for title, text in POSTS:
            if not user.posts.filter(title=title).exists():
                BlogPost.objects.create(owner=user, title=title, text=text)
