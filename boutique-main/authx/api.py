from .serializers import GroupSerializer, PermissionSerializer
from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet
from rest_framework import permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth.models import Group, Permission

class PermissionViewSet(ReadOnlyModelViewSet):
    """
    ViewSet para listar permisos disponibles (solo lectura)
    Permite ver todos los permisos del sistema
    """
    queryset = Permission.objects.all().select_related('content_type')
    serializer_class = PermissionSerializer
    permission_classes = [permissions.AllowAny]
    
    def list(self, request, *args, **kwargs):
        """Listar permisos agrupados por app"""
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        
        # Agrupar por app_label
        grouped = {}
        for perm in serializer.data:
            app = perm['app_label']
            if app not in grouped:
                grouped[app] = []
            grouped[app].append(perm)
        
        return Response({
            'count': len(serializer.data),
            'permissions': serializer.data,
            'grouped': grouped
        })


class GroupViewSet(ModelViewSet):
    """
    ViewSet para gestión de grupos (roles) de Django
    Permite acceso libre para cualquier usuario
    
    Endpoints:
    - GET /api/v1/auth/groups/ - Listar todos los grupos
    - POST /api/v1/auth/groups/ - Crear grupo con permisos
    - GET /api/v1/auth/groups/{id}/ - Ver detalle de un grupo
    - PUT /api/v1/auth/groups/{id}/ - Actualizar grupo
    - PATCH /api/v1/auth/groups/{id}/ - Actualización parcial
    - DELETE /api/v1/auth/groups/{id}/ - Eliminar grupo
    - GET /api/v1/auth/groups/{id}/users/ - Ver usuarios del grupo
    """
    queryset = Group.objects.all().prefetch_related('permissions')
    serializer_class = GroupSerializer
    permission_classes = [permissions.AllowAny]
    
    @action(detail=True, methods=['get'])
    def users(self, request, pk=None):
        """Obtener usuarios de un grupo específico"""
        group = self.get_object()
        users = group.user_set.all()
        
        users_data = [{
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'is_active': user.is_active
        } for user in users]
        
        return Response({
            'group': self.get_serializer(group).data,
            'users': users_data,
            'total': len(users_data)
        })
    
    @action(detail=True, methods=['post'])
    def add_permission(self, request, pk=None):
        """Agregar un permiso a un grupo"""
        group = self.get_object()
        permission_id = request.data.get('permission_id')
        
        if not permission_id:
            return Response({'error': 'permission_id es requerido'}, status=400)
        
        try:
            permission = Permission.objects.get(id=permission_id)
            group.permissions.add(permission)
            return Response(self.get_serializer(group).data)
        except Permission.DoesNotExist:
            return Response({'error': 'Permiso no encontrado'}, status=404)
    
    @action(detail=True, methods=['post'])
    def remove_permission(self, request, pk=None):
        """Remover un permiso de un grupo"""
        group = self.get_object()
        permission_id = request.data.get('permission_id')
        
        if not permission_id:
            return Response({'error': 'permission_id es requerido'}, status=400)
        
        try:
            permission = Permission.objects.get(id=permission_id)
            group.permissions.remove(permission)
            return Response(self.get_serializer(group).data)
        except Permission.DoesNotExist:
            return Response({'error': 'Permiso no encontrado'}, status=404)
