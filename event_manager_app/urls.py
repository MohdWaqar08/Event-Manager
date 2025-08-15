from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.intro_view,name='intro-page'),
    path('add-page/', views.add_event, name='add-page'),
    path('view-page/',views.view_event,name="view-page"),
    path('update-page/<int:id>/',views.update_event,name="update-page"),
    path('register-page/',views.register_view,name="register-page"),
    path('login-page/',views.login_view,name='login-page'),
    path('delete/<int:id>/',views.delete_event,name="delete"),
    path('logout/',auth_views.LogoutView.as_view(next_page='/'), name='logout'),
]
