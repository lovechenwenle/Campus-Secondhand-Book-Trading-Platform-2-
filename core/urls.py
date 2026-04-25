from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from django.contrib.auth import views as auth_views  # 导入Django内置的登录/注销视图

# DRF路由器（API接口）
router = DefaultRouter()
router.register(r'categories', views.CategoryViewSet)
router.register(r'books', views.BookViewSet)
router.register(r'profiles', views.UserProfileViewSet)
router.register(r'messages', views.MessageViewSet)

# 页面路由（模板渲染）
urlpatterns = [
    # 首页
    path('', views.home, name='home'),
    
    # DRF API路由
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls')),
    
    # 用户相关路由（修复模板里的{% url %}调用）
    path('profile/', views.profile, name='profile'),  # 个人资料页
    path('sell-book/', views.sell_book, name='sell_book'),  # 卖书/捐书页
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),  # 登录页
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),  # 注销页
]