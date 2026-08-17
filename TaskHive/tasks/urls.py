from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Auth
    path('login/', views.TaskHiveLoginView.as_view(), name='login'),
    path('logout/', views.TaskHiveLogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),

    # Tasks (CRUD)
    path('task/new/', views.post_task, name='post_task'),
    path('task/<int:pk>/', views.task_detail, name='task_detail'),
    path('task/<int:pk>/bid/', views.place_bid, name='place_bid'),
    path('task/<int:pk>/bids/', views.task_bids, name='task_bids'),
]
