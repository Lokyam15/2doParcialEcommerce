# 📋 INSTRUCCIONES PARA MEJORAS DEL SISTEMA DE PRODUCTOS

## 🎯 Cambios Solicitados por el Usuario

1. **Sistema de Imágenes**: Poder cargar imágenes desde la PC en lugar de solo URLs
2. **SKU**: Explicación clara de qué es y cómo usarlo
3. **Tallas Múltiples**: Poder seleccionar varias tallas en una sola variante
4. **Botón de Guardar**: Mover al final después de completar los 3 pasos

---

## ✅ CAMBIOS YA REALIZADOS EN EL CÓDIGO

### Backend (Django)

#### 1. Modelo actualizado (`catalog/models.py`)
```python
class ProductoImagen(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='imagenes')
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)  # ✅ NUEVO
    url = models.URLField(blank=True, null=True)  # Opcional para URLs externas
    principal = models.BooleanField(default=False)
    creado_en = models.DateTimeField(auto_now_add=True)
    
    def get_imagen_url(self):
        if self.imagen:
            return self.imagen.url
        return self.url if self.url else None
```

#### 2. Serializer actualizado (`catalog/serializers.py`)
```python
class ProductoImagenSer(serializers.ModelSerializer):
    imagen_url = serializers.SerializerMethodField()
    
    def get_imagen_url(self, obj):
        request = self.context.get('request')
        imagen_url = obj.get_imagen_url()
        if imagen_url and request:
            return request.build_absolute_uri(imagen_url)
        return imagen_url
```

#### 3. ViewSet actualizado (`catalog/views.py`)
```python
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser

class ProductoImagenViewSet(ModelViewSet):
    parser_classes = [MultiPartParser, FormParser, JSONParser]  # ✅ Soporta archivos
```

#### 4. URLs configuradas (`boutique/urls.py`)
```python
from django.conf import settings
from django.conf.urls.static import static

# Al final del archivo:
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

### Frontend (React)

#### 1. Estados actualizados
```javascript
const [newImage, setNewImage] = useState({
  archivo: null,      // ✅ Archivo desde PC
  url: '',           // O URL externa (opcional)
  principal: false,
  preview: ''        // Preview de la imagen
});

const [newVariant, setNewVariant] = useState({
  sku: '',
  tallas: [],        // ✅ Array de tallas seleccionadas
  color: '',
  precio: '',
  // ... resto de campos
});
```

#### 2. Función para cargar archivos
```javascript
const handleFileChange = (e) => {
  const file = e.target.files[0];
  if (file && file.type.startsWith('image/')) {
    const reader = new FileReader();
    reader.onloadend = () => {
      setNewImage({
        ...newImage,
        archivo: file,
        preview: reader.result
      });
    };
    reader.readAsDataURL(file);
  }
};
```

#### 3. Función para manejar múltiples tallas
```javascript
const handleToggleTalla = (talla) => {
  const tallasActuales = newVariant.tallas;
  if (tallasActuales.includes(talla)) {
    setNewVariant({
      ...newVariant,
      tallas: tallasActuales.filter(t => t !== talla)
    });
  } else {
    setNewVariant({
      ...newVariant,
      tallas: [...tallasActuales, talla]
    });
  }
};
```

#### 4. Función mejorada para agregar variantes
```javascript
const handleAddVariant = () => {
  // Crear una variante por cada talla seleccionada
  const nuevasVariantes = newVariant.tallas.map(talla => ({
    sku: `${newVariant.sku}-${talla}`,
    talla: talla,
    color: newVariant.color,
    // ... resto de campos
  }));
  
  setNewProduct({
    ...newProduct,
    variantes: [...newProduct.variantes, ...nuevasVariantes]
  });
};
```

#### 5. Envío de imágenes con FormData
```javascript
if (imagen.archivo) {
  const formData = new FormData();
  formData.append('producto', created.id);
  formData.append('imagen', imagen.archivo);
  formData.append('principal', imagen.principal);
  await productService.createImage(formData);
}
```

---

## 🔧 PASOS PENDIENTES PARA COMPLETAR

### 1. Instalar Pillow (Requerido para ImageField)
```bash
cd C:\Users\lokya\Desktop\vscode\examen2\boutique-main
pip install Pillow
```

### 2. Crear y aplicar migración
```bash
python manage.py makemigrations catalog
python manage.py migrate
```

### 3. Crear carpeta media (si no existe)
```bash
mkdir C:\Users\lokya\Desktop\vscode\examen2\boutique-main\media
mkdir C:\Users\lokya\Desktop\vscode\examen2\boutique-main\media\productos
```

### 4. Actualizar la UI del frontend

#### Pestaña de Imágenes - Agregar:
- ✅ Ayuda visual explicando las dos opciones
- ✅ Input de archivo con `accept="image/*"`
- ✅ Preview de la imagen seleccionada
- ✅ Separador "- O -" entre las opciones
- ✅ Mostrar nombre del archivo o URL en la lista

#### Pestaña de Variantes - Agregar:
- ✅ Cuadro de ayuda explicando qué es SKU
  ```
  💡 ¿Qué es SKU?
  SKU = Stock Keeping Unit (Código único de producto)
  Ejemplo: Si tienes una camisa roja:
  - Base: CAMISA-001
  - El sistema agregará: CAMISA-001-S, CAMISA-001-M, CAMISA-001-L, etc.
  ```
- ✅ Botones para seleccionar múltiples tallas (S, M, L, XL)
- ✅ Indicador visual de tallas seleccionadas

#### Mover botón de guardar:
- ❌ QUITAR botón "Agregar Producto" de la pestaña "Datos"
- ✅ AGREGAR botón flotante o al final que diga:
  ```
  ⚠️ Para guardar el producto completo:
  1. Completa los datos básicos
  2. Agrega al menos 1 imagen
  3. Agrega al menos 1 variante
  [Guardar Producto Completo]
  ```

---

## 📚 EXPLICACIONES PARA EL USUARIO

### ¿Qué es SKU?
**SKU** significa "Stock Keeping Unit" (Unidad de Mantener Inventario).
Es un código único que identifica cada variante de producto.

**Ejemplo práctico:**
- Tienes una **camisa** que viene en 3 tallas (S, M, L) y 2 colores (Rojo, Azul)
- Necesitas 6 SKUs diferentes:
  - CAMISA-001-S-ROJO
  - CAMISA-001-M-ROJO
  - CAMISA-001-L-ROJO
  - CAMISA-001-S-AZUL
  - CAMISA-001-M-AZUL
  - CAMISA-001-L-AZUL

**Con nuestro sistema mejorado:**
- Escribes: `CAMISA-001-ROJO`
- Seleccionas: S, M, L
- El sistema crea automáticamente:
  - CAMISA-001-ROJO-S
  - CAMISA-001-ROJO-M
  - CAMISA-001-ROJO-L

### ¿Cómo cargar imágenes?

**Opción 1: Desde tu PC (Recomendado)**
1. Haz clic en "Examinar" o arrastra una imagen
2. La imagen se subirá a la carpeta `media/productos/` del servidor
3. Ventaja: Las imágenes quedan guardadas en tu servidor

**Opción 2: URL Externa**
1. Pega la URL completa de una imagen en internet
2. Ejemplo: `https://mi-cdn.com/productos/camisa.jpg`
3. Ventaja: No ocupa espacio en tu servidor
4. Desventaja: Si la URL se cae, la imagen desaparece

---

## 🎨 FLUJO COMPLETO PARA CREAR UN PRODUCTO

1. **Pestaña "Datos del Producto"**
   - Código: `CC001` (opcional)
   - Nombre: `Camisa Casual`
   - Categoría: `Camisas > Casuales > Hombres`
   - Descripción: `Camisa de algodón...`
   - Estado: `Activo`

2. **Pestaña "Imágenes"**
   - Subir 3 imágenes desde PC
   - Marcar la primera como principal ⭐
   - Ver preview de todas

3. **Pestaña "Variantes"**
   - SKU: `CC001-AZUL`
   - Tallas: ☑️ S ☑️ M ☑️ L ☐ XL
   - Color: `Azul`
   - Precio: `150.00`
   - Costo: `75.00`
   - Stock: `50`
   - Clic en "Agregar Variante"
   - Se crean 3 variantes: CC001-AZUL-S, CC001-AZUL-M, CC001-AZUL-L
   
   Repetir para color ROJO:
   - SKU: `CC001-ROJO`
   - Tallas: ☑️ S ☑️ M ☑️ L ☑️ XL
   - Se crean 4 variantes más

4. **Guardar Producto**
   - Clic en "Guardar Producto Completo"
   - El sistema crea:
     - 1 Producto
     - 3 Imágenes
     - 7 Variantes (3 azules + 4 rojas)

---

## 🐛 TROUBLESHOOTING

### Error: "No module named 'PIL'"
**Solución**: Instalar Pillow
```bash
pip install Pillow
```

### Error: "MEDIA_ROOT not found"
**Solución**: Verificar en `settings.py`:
```python
MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"
```

### Error: "Cannot upload file"
**Solución**: Verificar permisos de la carpeta media:
```bash
cd C:\Users\lokya\Desktop\vscode\examen2\boutique-main
mkdir media
mkdir media\productos
```

### La imagen no se muestra en el frontend
**Solución**: Verificar que las URLs estén configuradas en `boutique/urls.py`:
```python
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

---

## ✅ CHECKLIST FINAL

- [ ] Pillow instalado
- [ ] Migración creada y aplicada
- [ ] Carpeta media existe
- [ ] Backend corriendo sin errores
- [ ] Frontend muestra las 3 pestañas
- [ ] Puede cargar imagen desde PC
- [ ] Preview de imagen funciona
- [ ] Puede seleccionar múltiples tallas
- [ ] SKU se genera correctamente
- [ ] Botón guardar crea producto + imágenes + variantes
- [ ] Tabla muestra totales de imágenes y variantes
