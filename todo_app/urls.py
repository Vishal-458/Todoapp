from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task-list'),
    path('tasks/add/', views.task_create, name='task-create'),
    path('tasks/<int:pk>/edit/', views.task_update, name='task-update'),
    path('tasks/<int:pk>/delete/', views.task_delete, name='task-delete'),
    path('tasks/<int:pk>/toggle/', views.task_toggle_status, name='task-toggle-status'),

    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    path('api-demo/', views.api_demo, name='api-demo'),
]
