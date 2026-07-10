from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('exe01/', include('helloapp.urls')),
    path('exe02/', include('bookapp.urls')),
    path('menu/', views.MenuPageView.as_view(), name='menu'),
    path('exe03/', include('todoapp.urls')),
    path('', LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('exe04/', include('educationapp.urls')),
    path('exe05/', include('appendixapp.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)