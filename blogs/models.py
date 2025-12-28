from django.db import models
from django.contrib.auth.models import User # 导入用户模型

class BlogPost(models.Model):
    """博客文章模型"""
    title = models.CharField(max_length=200)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)
    # 关联到 User，满足 19-5 的所有权要求
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        """返回模型的字符串表示"""
        return self.title