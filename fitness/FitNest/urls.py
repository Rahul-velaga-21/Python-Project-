from django.urls import path
from . import views

urlpatterns = [

    path('', views.login_view, name='login'),

    path('login/', views.login_view, name='login'),

    path('signup/', views.signup_view, name='signup'),

    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('personal-details/', views.personal_details, name='personal_details'),

    path('workout/<str:body_part>/', views.workout, name='workout'),

]