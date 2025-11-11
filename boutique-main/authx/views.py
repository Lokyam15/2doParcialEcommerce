from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser, AllowAny
from rest_framework.response import Response
from rest_framework import viewsets, status
from django.contrib.auth.models import User
from .serializers import UserSerializer, RegisterSerializer

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_info(request):
    """
    Endpoint para obtener información del usuario autenticado
    """
    user = request.user
    
    # Obtener información básica del usuario
    user_data = {
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'first_name': user.first_name,
        'last_name': user.last_name,
        'is_staff': user.is_staff,
        'is_superuser': user.is_superuser,
    }
    
    # Determinar el rol según los permisos
    if user.is_superuser:
        user_data['role'] = 'admin'
        user_data['permissions'] = [
            'manage_sales', 
            'manage_stock', 
            'manage_users', 
            'assign_roles',
            'manage_categories',
            'manage_products',
            'view_reports'
        ]
    elif user.is_staff:
        user_data['role'] = 'seller'
        user_data['permissions'] = ['manage_sales', 'view_stock']
    else:
        user_data['role'] = 'customer'
        user_data['permissions'] = []
    
    # Intentar obtener información adicional desde el modelo Persona
    try:
        from people.models import Persona
        persona = Persona.objects.filter(usuario=user).first()
        if persona:
            user_data['persona'] = {
                'id': persona.id,
                'nombres': persona.nombres,
                'apellidos': persona.apellidos,
                'email': persona.email,
                'telefono': persona.telefono,
                'genero': persona.genero,
                'tipo': persona.tipo,
            }
    except:
        pass
    
    return Response(user_data)


@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    """
    Endpoint público para registro de nuevos usuarios
    """
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        return Response({
            'message': 'Usuario creado exitosamente',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
            }
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gestión completa de usuarios (CRUD)
    Solo accesible para administradores
    """
    queryset = User.objects.all().order_by('-date_joined')
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]
    
    def get_queryset(self):
        """Filtrar usuarios según parámetros"""
        queryset = User.objects.all().order_by('-date_joined')
        
        # Filtrar por estado activo/inactivo
        is_active = self.request.query_params.get('is_active', None)
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        
        # Filtrar por rol
        role = self.request.query_params.get('role', None)
        if role == 'admin':
            queryset = queryset.filter(is_superuser=True)
        elif role == 'seller':
            queryset = queryset.filter(is_staff=True, is_superuser=False)
        elif role == 'customer':
            queryset = queryset.filter(is_staff=False, is_superuser=False)
        
        # Búsqueda por texto
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                username__icontains=search
            ) | queryset.filter(
                email__icontains=search
            ) | queryset.filter(
                first_name__icontains=search
            ) | queryset.filter(
                last_name__icontains=search
            )
        
        return queryset
    
    def create(self, request, *args, **kwargs):
        """Crear usuario y opcionalmente su persona asociada"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        # Si se proporciona información de persona, crearla
        persona_data = request.data.get('persona', None)
        if persona_data:
            try:
                from people.models import Persona
                Persona.objects.create(
                    usuario=user,
                    nombres=persona_data.get('nombres', ''),
                    apellidos=persona_data.get('apellidos', ''),
                    email=persona_data.get('email', user.email),
                    telefono=persona_data.get('telefono', ''),
                    genero=persona_data.get('genero', 'PREFIERE_NO_DECIR'),
                    tipo=persona_data.get('tipo', 'CLIENTE'),
                    estado=persona_data.get('estado', 'ACTIVO')
                )
            except Exception as e:
                print(f"Error creando persona: {e}")
        
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
