from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.contrib import messages  # 引入消息框架，用于显示操作提示

from .models import BlogPost
from .forms import BlogPostForm

def index(request):
    """主页：按时间顺序显示所有文章"""
    # 按日期降序排列（最新的在最上面）
    posts = BlogPost.objects.order_by('-date_added')
    context = {'posts': posts}
    return render(request, 'blogs/index.html', context)

def post_detail(request, post_id):
    """文章详情页：显示单篇文章的全部内容"""
    # 使用 get_object_or_404，如果找不到文章ID则返回404页面，防止程序报错
    post = get_object_or_404(BlogPost, id=post_id)
    context = {'post': post}
    return render(request, 'blogs/post_detail.html', context)

@login_required
def new_post(request):
    """添加新文章"""
    if request.method != 'POST':
        # 未提交数据：创建一个空表单
        form = BlogPostForm()
    else:
        # POST 提交的数据：对数据进行处理
        form = BlogPostForm(data=request.POST)
        if form.is_valid():
            new_blog_post = form.save(commit=False)
            # 将新文章关联到当前登录用户
            new_blog_post.owner = request.user
            new_blog_post.save()
            # 添加成功提示消息
            messages.success(request, "🎉 新文章发布成功！")
            return redirect('blogs:index')

    context = {'form': form}
    return render(request, 'blogs/new_post.html', context)

@login_required
def edit_post(request, post_id):
    """编辑既有文章"""
    post = get_object_or_404(BlogPost, id=post_id)

    # 权限检查：确保当前用户是文章的所有者
    if post.owner != request.user:
        raise Http404("你没有权限编辑这篇文章。")

    if request.method != 'POST':
        # 初次请求：使用当前条目填充表单
        form = BlogPostForm(instance=post)
    else:
        # POST 提交的数据：对数据进行处理
        form = BlogPostForm(instance=post, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "✅ 文章修改已保存！")
            # 修改完成后，跳回到这篇具体文章的详情页
            return redirect('blogs:post_detail', post_id=post.id)

    context = {'post': post, 'form': form}
    return render(request, 'blogs/edit_post.html', context)

@login_required
def delete_post(request, post_id):
    """删除文章"""
    post = get_object_or_404(BlogPost, id=post_id)

    # 权限检查：确保当前用户是文章的所有者
    if post.owner != request.user:
        raise Http404("你没有权限删除这篇文章。")

    if request.method == 'POST':
        # 只有通过 POST 请求（点击了确认删除按钮）才真正删除
        post.delete()
        messages.success(request, "🗑️ 文章已成功删除。")
        return redirect('blogs:index')

    #如果是 GET 请求，显示确认页面
    context = {'post': post}
    return render(request, 'blogs/delete_confirm.html', context)