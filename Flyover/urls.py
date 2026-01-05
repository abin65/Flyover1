"""
URL configuration for Flyover project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
import adminapp.urls
from django.contrib.staticfiles.urls import staticfiles_urlpatterns,static
from . import settings
import institution_app.urls
import webapp.urls
urlpatterns = [
    path('admin/', admin.site.urls),
    path('flyover/',include(adminapp.urls)),
    path('institution/',include(institution_app.urls)),
    path('webapp/', include(webapp.urls))
]

urlpatterns += staticfiles_urlpatterns()
urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)