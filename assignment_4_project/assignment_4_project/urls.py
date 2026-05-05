"""
URL configuration for assignment_4_project project.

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

from project_management.views import ProjectAPIView

urlpatterns = [
    path("admin/", admin.site.urls),
    # STUDENT TODO: Add djoser urls here
    path('v1/auth/', include('djoser.urls')),
    path('v1/auth/', include('djoser.urls.authtoken')),
    # STUDENT TODO: include project_management app urls here
    path('v1/api/', include('project_management.urls')),
    path('v1/api/projects/', ProjectAPIView.as_view(), name='project-list'),
]
