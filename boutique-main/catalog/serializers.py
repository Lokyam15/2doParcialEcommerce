from rest_framework import serializers
from .models import Categoria, Producto, ProductoImagen, ProductoVariante

class CategoriaSer(serializers.ModelSerializer):
    # Campos adicionales para mostrar información de relaciones
    nombre_padre = serializers.CharField(source='id_padre.nombre', read_only=True, allow_null=True)
    subcategorias_count = serializers.SerializerMethodField()
    es_categoria_principal = serializers.SerializerMethodField()
    
    class Meta: 
        model = Categoria
        fields = "__all__"
    
    def get_subcategorias_count(self, obj):
        """Retorna la cantidad de subcategorías activas"""
        return obj.subcategorias.filter(estado='activo').count()
    
    def get_es_categoria_principal(self, obj):
        """Retorna True si es una categoría principal"""
        return obj.id_padre is None

class ProductoImagenSer(serializers.ModelSerializer):
    imagen_url = serializers.SerializerMethodField()
    
    class Meta: 
        model = ProductoImagen
        fields = "__all__"
    
    def get_imagen_url(self, obj):
        """Retorna la URL completa de la imagen"""
        request = self.context.get('request')
        imagen_url = obj.get_imagen_url()
        if imagen_url and request:
            return request.build_absolute_uri(imagen_url)
        return imagen_url

class ProductoVarianteSer(serializers.ModelSerializer):
    class Meta: 
        model = ProductoVariante
        fields = "__all__"

class ProductoSer(serializers.ModelSerializer):
    # Información adicional de la categoría
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)
    categoria_padre_nombre = serializers.CharField(source='categoria.id_padre.nombre', read_only=True, allow_null=True)
    
    # Relaciones anidadas
    imagenes = ProductoImagenSer(many=True, read_only=True)
    variantes = ProductoVarianteSer(many=True, read_only=True)
    
    # Contadores
    total_imagenes = serializers.SerializerMethodField()
    total_variantes = serializers.SerializerMethodField()
    
    class Meta: 
        model = Producto
        fields = "__all__"
    
    def get_total_imagenes(self, obj):
        """Retorna la cantidad de imágenes del producto"""
        return obj.imagenes.count()
    
    def get_total_variantes(self, obj):
        """Retorna la cantidad de variantes del producto"""
        return obj.variantes.count()
