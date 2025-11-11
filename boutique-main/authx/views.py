from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth.models import User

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
