from django.urls import path
from APPS.usuarios import views
urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('registrar/', views.registrar_usuario, name='registrar-usuario')
]