from rest_framework.generics import get_object_or_404
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.contrib.auth.models import User

from core.models import Todo
from api.serializers import TodoSerializer
from rest_framework import viewsets

class TodoViewSet(viewsets.ModelViewSet):
    serializer_class = TodoSerializer
    authentication_classes = [JWTAuthentication]

    def get_queryset(self):
            usuario_logado = get_object_or_404(User, pk=self.request.user.pk)
            print(usuario_logado)
            return Todo.objects.filter(owner=usuario_logado)

    def perform_create(self, serializer):
            usuario_logado = get_object_or_404(User, pk=self.request.user.pk)
            serializer.save(owner=usuario_logado)
