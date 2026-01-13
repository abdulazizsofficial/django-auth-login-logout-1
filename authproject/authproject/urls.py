
from django.contrib import admin
from django.urls import path
from accounts.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/',homepage, name='home'),
    path('',loginpage, name='login'),
    path('signup/',signuppage, name='signup'),
    path('logoutpage/',logoutpage, name='logoutpage'),
    
]
