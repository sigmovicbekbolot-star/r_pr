from rest_framework.generics import GenericAPIView
from rest_framework.mixins import (
    ListModelMixin, CreateModelMixin
)
# from .serializers import TaskSerializer, TaskCreateSerializer
# from rest_framework import viewsets


from rest_framework.mixins import (
   RetrieveModelMixin,
   UpdateModelMixin,
   DestroyModelMixin
)

from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Task
from .serializers import TaskSerializer





class TaskListCreateView(GenericAPIView, ListModelMixin, CreateModelMixin):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        
        return self.create(request, *args, **kwargs)
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class TaskDetailView(GenericAPIView, RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)
    
    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)
    

# class TaskViewSet(viewsets.ModelViewSet):

#     def get_serializer_class(self):
#         if self.action in ['create', 'update', 'partial_update', 'destroy', 'toggle_done']:
#             return TaskCreateSerializer
#         return TaskSerializer


#  from rest_framework import viewsets
# from rest_framework.decorators import action
# from rest_framework.response import Response
# from rest_framework.permissions import IsAuthenticated


# from .models import Task
# from .serializers import TaskSerializer
# from .permissions import IsOwnerOrReadOnly

# class TaskViewSet(viewsets.ModelViewSet):
#     queryset = Task.objects.prefetch_related('owner').all()                  #    SELECT * FROM tasks_task JOIN auth_user ON tasks_task.owner_id = auth_user.id
#     serializer_class = TaskSerializer
#     permission_classes = IsOwnerOrReadOnly


#     def get_permissions(self):
#         if self.action in ['create', 'update', 'partial_update', 'destroy', 'toggle_done']:
#             return [IsAuthenticated(), IsOwnerOrReadOnly()]
#         return [IsOwnerOrReadOnly()]

#     def perform_create(self, serializer):
#         serializer.save(owner=self.request.user)

 

#     @action(detail=True, methods=['post'], url_path='toggle_done')
#     def toggle_done(self, request, pk=None):
#         task = self.get_object()
#         task.is_done = not task.is_done
#         task.save(update_fields=['is_done', 'updated_at'])
#         return Response(self.get_serializer(task).data)
    
    