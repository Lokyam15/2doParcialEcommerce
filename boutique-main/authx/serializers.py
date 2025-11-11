from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework import serializers
from django.contrib.auth import authenticate
from django.contrib.auth.models import User , Group , Permission 

class RegisterSerializer(serializers.ModelSerializer):
    """Serializer para registro público de usuarios"""
    password = serializers.CharField(write_only=True, required=True, min_length=8)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'first_name', 'last_name']
        extra_kwargs = {
            'email': {'required': True},
            'username': {'required': True},
        }
    
    def validate_email(self, value):
        """Validar que el email no exista"""
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Este email ya está registrado")
        return value
    
    def validate_username(self, value):
        """Validar que el username no exista"""
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Este nombre de usuario ya está en uso")
        return value
    
    def create(self, validated_data):
        """Crear usuario con contraseña encriptada y rol de cliente"""
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            is_active=True,
            is_staff=False,
            is_superuser=False
        )
        
        # Crear persona asociada
        try:
            from people.models import Persona
            Persona.objects.create(
                usuario=user,
                nombres=validated_data.get('first_name', ''),
                apellidos=validated_data.get('last_name', ''),
                email=validated_data['email'],
                tipo='C',  # Cliente
                estado=True
            )
        except Exception as e:
            print(f"Error creando persona: {e}")
        
        return user


class EmailTokenObtainPairSerializer(TokenObtainPairSerializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Remover el campo username que viene por defecto
        if 'username' in self.fields:
            del self.fields['username']
    
    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')
        
        # Buscar usuario por email
        try:
            user = User.objects.get(email=email)
            username = user.username
        except User.DoesNotExist:
            # Intentar con username por si acaso
            username = email
        
        # Autenticar con username
        user = authenticate(username=username, password=password)
        
        if user is None:
            from rest_framework_simplejwt.exceptions import AuthenticationFailed
            raise AuthenticationFailed('Email o contraseña incorrectos')
        
        if not user.is_active:
            from rest_framework_simplejwt.exceptions import AuthenticationFailed
            raise AuthenticationFailed('Usuario inactivo')
        
        # Generar tokens
        refresh = self.get_token(user)
        
        data = {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }
        
        return data


class UserSerializer(serializers.ModelSerializer):
    """Serializer para gestión de usuarios"""
    password = serializers.CharField(write_only=True, required=False)
    persona = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 
                  'is_active', 'is_staff', 'is_superuser', 'date_joined', 
                  'last_login', 'password', 'persona']
        read_only_fields = ['date_joined', 'last_login']
    
    def get_persona(self, obj):
        """Obtener información de persona asociada"""
        try:
            from people.models import Persona
            persona = Persona.objects.filter(usuario=obj).first()
            if persona:
                return {
                    'id': persona.id,
                    'nombres': persona.nombres,
                    'apellidos': persona.apellidos,
                    'email': persona.email,
                    'telefono': persona.telefono,
                    'genero': persona.genero,
                    'tipo': persona.tipo,
                    'estado': persona.estado
                }
        except:
            pass
        return None
    
    def create(self, validated_data):
        """Crear usuario con contraseña encriptada"""
        password = validated_data.pop('password', None)
        user = User(**validated_data)
        if password:
            user.set_password(password)
        else:
            # Si no se proporciona contraseña, usar email como contraseña temporal
            user.set_password(validated_data.get('email', 'changeme123'))
        user.save()
        return user
    
    def update(self, instance, validated_data):
        """Actualizar usuario, incluyendo contraseña si se proporciona"""
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance


class PermissionSerializer(serializers.ModelSerializer):
    """Serializer para permisos de Django"""
    app_label = serializers.CharField(source='content_type.app_label', read_only=True)
    model = serializers.CharField(source='content_type.model', read_only=True)
    
    class Meta:
        model = Permission
        fields = ['id', 'name', 'codename', 'app_label', 'model']
        read_only_fields = ['id', 'name', 'codename']


class GroupSerializer(serializers.ModelSerializer):
    """Serializer para grupos (roles) con permisos"""
    permissions = PermissionSerializer(many=True, read_only=True)
    permission_ids = serializers.ListField(
        child=serializers.IntegerField(),
        write_only=True,
        required=False,
        help_text="Lista de IDs de permisos a asignar"
    )
    users_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Group
        fields = ['id', 'name', 'permissions', 'permission_ids', 'users_count']
        read_only_fields = ['id']
    
    def get_users_count(self, obj):
        """Contar usuarios en este grupo"""
        return obj.user_set.count()
    
    def create(self, validated_data):
        """Crear grupo con permisos"""
        permission_ids = validated_data.pop('permission_ids', [])
        group = Group.objects.create(**validated_data)
        
        if permission_ids:
            permissions = Permission.objects.filter(id__in=permission_ids)
            group.permissions.set(permissions)
        
        return group
    
    def update(self, instance, validated_data):
        """Actualizar grupo y sus permisos"""
        permission_ids = validated_data.pop('permission_ids', None)
        
        # Actualizar nombre
        instance.name = validated_data.get('name', instance.name)
        instance.save()
        
        # Actualizar permisos si se proporcionaron
        if permission_ids is not None:
            permissions = Permission.objects.filter(id__in=permission_ids)
            instance.permissions.set(permissions)
        
        return instance

    