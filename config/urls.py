from django.contrib import admin
from django.urls import path
from web.views import landing_page, login_page

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', landing_page, name='landing_page'),
    path('login/', login_page, name='login_page'),
]