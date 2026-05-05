from django.urls import path, include

# STUDENT TODO: import drf router here
from rest_framework.routers import DefaultRouter

# STUDENT TODO: import your project APIView and modelviewset here
from .views import ProjectAPIView, TaskViewSet

router = DefaultRouter()

urlpatterns = [
    # STUDENT TODO: set up URL routing for the API endpoints for the APIView here.
    path('projects/', ProjectAPIView.as_view(), name='project-list-create'),
    path('projects/<int:pk>/', ProjectAPIView.as_view(), name='project-detail'),
]

# STUDENT TODO: set up URL routing for the API endpoints for the modelviewset here
# do this with DRF's router and include it in the urlpatterns above.
router.register(r'tasks', TaskViewSet, basename='task')
urlpatterns += [
    path('', include(router.urls)),
]