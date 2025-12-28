from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')), # 使用 Django 自带的 auth 路由
    path('', include('blogs.urls')),
]