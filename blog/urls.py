from django.urls import path
from . import views

urlpatterns = [
    path('introduction/', views.introduction, name='introduction'),
    path('list/', views.list_view, name='person_list'),
    path('list/<int:id>/', views.detail_view, name='person_detail'),
    ]