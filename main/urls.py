from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('drivers/', views.drivers, name='drivers'),
    path('teams/', views.teams, name='teams'),
    path('races/', views.races, name='races'),
    path('standings/', views.standings, name='standings'),
    path('quiz/', views.quiz, name='quiz'),

    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('save-quiz-result/', views.save_quiz_result, name='save_quiz_result'),
    path('quiz-history/', views.quiz_history, name='quiz_history'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('manage/drivers/', views.driver_list, name='driver_list'),
    path('manage/drivers/add/', views.driver_create, name='driver_create'),
    path('manage/drivers/<int:pk>/edit/', views.driver_update, name='driver_update'),
      path('manage/drivers/<int:pk>/delete/', views.driver_delete, name='driver_delete'),

]