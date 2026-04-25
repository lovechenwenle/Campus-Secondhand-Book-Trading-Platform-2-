from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required  # 登录验证装饰器
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Category, Book, UserProfile, Message
from .serializers import CategorySerializer, BookSerializer, UserProfileSerializer, MessageSerializer

# 首页视图
def home(request):
    # 传递书籍数据到首页（可选，让首页显示书籍列表）
    books = Book.objects.all()[:10]  # 取前10本
    return render(request, 'home.html', {'title': '二手书平台', 'books': books})

# 个人资料视图（需要登录才能访问）
@login_required
def profile(request):
    # 获取当前用户的资料，没有则创建
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    return render(request, 'profile.html', {'profile': profile, 'title': '个人资料'})

# 卖书/捐书视图（需要登录）
@login_required
def sell_book(request):
    if request.method == 'POST':
        # 这里可以添加处理表单提交的逻辑（后续完善）
        pass
    # 获取所有分类，供表单选择
    categories = Category.objects.all()
    return render(request, 'sell_book.html', {'categories': categories, 'title': '发布二手书'})

# ------------------- DRF API视图集（保留） -------------------
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class MessageViewSet(viewsets.ModelViewSet):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]