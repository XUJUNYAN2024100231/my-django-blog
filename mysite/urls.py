from django.contrib import admin
from django.urls import path
from blog import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # 这一行就是告诉 Django，当打开主页时，去显示你的 post_list.html
    path('', views.post_list, name='post_list'), 
]