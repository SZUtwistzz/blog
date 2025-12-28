from django import forms
from .models import BlogPost

class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ['title', 'text']
        labels = {'title': '文章标题', 'text': '文章内容'}
        widgets = {
            # 添加 'form-control' 类，这是 Bootstrap 的核心表单样式
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '请输入标题'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'cols': 80, 'rows': 10, 'placeholder': '写点什么...'}),
        }