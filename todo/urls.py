
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.signup),
    path('login/',views.loginn),
    path('todopage/', views.todo),
    path('edit_todo/<int:srno>/', views.edit_todo, name='edit_todo'),
    path('delete_todo/<int:srno>/',views.delete_todo,name='delete_todo'),
    path('signout/',views.signout,name='signout'),
    path('toggle_completed/<int:srno>/', views.toggle_completed, name='toggle_completed'),

]
