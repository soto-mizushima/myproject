from django.urls import path
from . import views


app_name = 'snsapp'

urlpatterns = [
    path('', views.IndexView.as_view(), name = 'index'),

    path('post/', views.PostCreateView.as_view(), name='post_create'),
]