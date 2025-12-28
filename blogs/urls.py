from django.urls import path
from . import views

app_name = 'blogs'
urlpatterns = [
    # 主页：显示所有文章
    path('', views.index, name='index'),
    # 添加新文章
    path('new_post/', views.new_post, name='new_post'),
    # 编辑文章
    path('edit_post/<int:post_id>/', views.edit_post, name='edit_post'),

    # ... 原有的代码
    path('edit_post/<int:post_id>/', views.edit_post, name='edit_post'),
    
    # 新增：文章详情页
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
    # 新增：删除文章
    path('delete_post/<int:post_id>/', views.delete_post, name='delete_post'),
]