from django.contrib import admin
from django.urls import path
from mysite import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index),
    path('second_page/', views.second_page),
    path('1_page/', views.page1),
    path('2_page/', views.page2),
    path('3_page/', views.page3),
    path('4_page/', views.page4),
    path('5_page/', views.page5),
]
