from django.shortcuts import render

from rest_framework.views import APIView

from rest_framework.response import Response
from rest_framework import status, viewsets, permissions
from rest_framework import status, viewsets

from rest_framework.permissions import IsAuthenticated

# STUDENT TODO: import models, serializers and permissions
from .models import Project, Task
from .serializers import ProjectSerializer, TaskSerializer
from .permissions import IsProjectManager

# STUDENT TODO: use APIView to create the endpoints for the Project model.


# STUDENT TODO: use the modelviewset to create the endpoint

class ProjectAPIView(APIView): 

    def get(self, request, pk=None):
        if pk:
            try:
                project = Project.objects.get(pk=pk)
                serializer = ProjectSerializer(project)
                return Response(serializer.data)
            except Project.DoesNotExist:
                return Response({"error": "Project not found"}, status=status.HTTP_404_NOT_FOUND)
        
        projects = Project.objects.all()
        serializer = ProjectSerializer(projects, many=True)
        return Response(serializer.data)

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsProjectManager()]
        return [permissions.IsAuthenticated()]

    def post(self, request, *args, **kwargs):
        serializer = ProjectSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Task.objects.all()
        project_id = self.request.query_params.get('project')
        
        if project_id is not None:
            queryset = queryset.filter(project_id=project_id)
            
        return queryset