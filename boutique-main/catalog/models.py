from django.db import models
ESTADO_ACTIVO = (('activo', 'Activo'), ('inactivo', 'Inactivo'))
TALLAS = (('S', 'Small'), ('M', 'Medium'), ('L', 'Large'), ('XL', 'Extra Large'))

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    # Relación recursiva: una categoría puede tener una categoría padre
    # Si id_padre es NULL, es una categoría principal
    # Si tiene valor, es una subcategoría
    id_padre = models.ForeignKey(
        'self', 
        on_delete=models.CASCADE, 
        null=True, 
        blank=True,
        related_name='subcategorias',
        verbose_name='Categoría Padre',
        db_column='id_padre'
    )
    estado = models.CharField(max_length=10, choices=ESTADO_ACTIVO, default='activo')
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'categoria'
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
    
    def __str__(self):
        if self.id_padre:
            return f"{self.id_padre.nombre} > {self.nombre}"
        return self.nombre
    
    def es_categoria_principal(self):
        """Retorna True si es una categoría principal (sin padre)"""
        return self.id_padre is None
    
    def obtener_subcategorias(self):
        """Retorna todas las subcategorías de esta categoría"""
        return self.subcategorias.filter(estado='activo')
    
class Producto(models.Model):
    codigo = models.CharField(max_length=32, unique=True, null=True, blank=True)
    slug = models.SlugField(max_length=160, null=True, blank=True)
    nombre = models.CharField(max_length=100)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='productos')
    descripcion = models.TextField(blank=True, default='')
    estado = models.CharField(max_length=10, choices=ESTADO_ACTIVO, default='activo')
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'producto'
    
    def __str__(self):
        return self.nombre
    
class ProductoImagen(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='imagenes')
    # Cambiado a ImageField para cargar imágenes desde PC
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    # Mantener url para compatibilidad con URLs externas (opcional)
    url = models.URLField(blank=True, null=True)
    principal = models.BooleanField(default=False)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'producto_imagen'
    
    def __str__(self):
        return f"Imagen de {self.producto.nombre}"
    
    def get_imagen_url(self):
        """Retorna la URL de la imagen, ya sea del archivo subido o la URL externa"""
        if self.imagen:
            return self.imagen.url
        return self.url if self.url else None
    
class ProductoVariante(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='variantes')
    sku = models.CharField(max_length=50, unique=True)
    talla = models.CharField(max_length=2, choices=TALLAS)
    color = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    costo = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    estado = models.CharField(max_length=10, choices=ESTADO_ACTIVO, default='activo')
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)
    barcode = models.CharField(max_length=100, blank=True, default='', unique=True)
    

    class Meta:
        db_table = 'producto_variante'

    def __str__(self):
        return f"{self.producto.nombre} - {self.sku} - {self.talla} - {self.color}"