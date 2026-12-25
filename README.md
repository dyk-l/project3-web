# 断云客的手记 · Django 个人博客

[查看实验报告（PDF）](Report.pdf) · [项目仓库](https://github.com/dyk-l/project3-web)

课程项目三。项目包 Blog，应用 blogs，SQLite 本地存储。Python 3.13.7、Django 5.2.20 验证通过。仅用于本地学习，默认使用开发模式。

## 从源码启动（Windows PowerShell）

已下载源码时，在 manage.py 所在目录从第三行开始。完成初始化后只需运行最后一行。

~~~powershell
git clone https://github.com/dyk-l/project3-web.git
cd project3-web
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8033
~~~

打开 http://127.0.0.1:8033/ 。以后也可双击 启动博客.cmd。用 Ctrl+C 停止服务。首次启动会生成本机 .secret。仓库不含本机数据库、密钥或账号密码。

## 按课件复现

1. 用刚创建的管理员登录 /admin/，在“文章”中增加两篇短文。后台保存时自动记录当前用户。在“用户”中新增第二个普通账号，无需授予管理员权限。
2. 用未登录的浏览器窗口访问 /，检查文章按发布时间倒序排列，点击标题阅读全文。打开 /new/ 会转到登录页。
3. 作者登录后点击写文章，填写标题和正文发布。记录详情地址 /posts/数字/，点击编辑，修改标题并保存。刷新页面确认编号、正文和作者未变。
4. 在另一个浏览器窗口登录第二个账号，访问刚才的 /posts/数字/edit/，应显示 403。切换回原作者确认数据未变。
5. 在项目目录执行 .\.venv\Scripts\python.exe manage.py test，覆盖公开阅读、访客限制、作者归属、原文更新及越权 GET/POST。

## 学习顺序

- blogs/models.py 定义 BlogPost 的四个字段。查看 migrations/0001_initial.py 了解建表操作。
- Blog/urls.py 将路径分派到 blogs/views.py。先跟踪 home 和 detail，再比较 create 与 edit。
- blogs/forms.py 限定用户能填写的字段。新建与编辑是两个独立页面和请求入口，共用字段校验与 editor.html 模板。
- blogs/templates/home.html 可修改展示名和个人简介。blogs/static/style.css 控制页面布局。
- blogs/tests.py 中的 test_denied 模拟直接提交修改请求，验证服务器权限判断。

本项目面向本地课堂演示。部署前需另行配置生产密钥、域名、静态资源及关闭 DEBUG。

若要直接查看四篇示例文章，创建管理员后运行 ` .\.venv\Scripts\python.exe manage.py load_posts 你的账号名 `。手动按课件演示时可跳过此步。
