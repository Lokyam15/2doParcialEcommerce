# 📡 Documentación de APIs - Boutique Backend

**Base URL:** `http://localhost:8000/api/v1`

**Documentación Swagger:** http://localhost:8000/api/docs/

**Schema JSON:** http://localhost:8000/api/schema/

---

## 🔐 Autenticación

### Autenticación JWT
Todas las rutas protegidas requieren un token JWT en el header:
```
Authorization: Bearer {access_token}
```

### Endpoints de Autenticación

#### 1. Login
```
POST /api/v1/auth/login/
```

**Request Body:**
```json
{
  "username": "tu_usuario",
  "password": "tu_contraseña"
}
```

**Response:**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

#### 2. Refresh Token
```
POST /api/v1/auth/refresh/
```

**Request Body:**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Response:**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

#### 3. Información del Usuario Autenticado
```
GET /api/v1/auth/user-info/
```

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response:**
```json
{
  "id": 1,
  "username": "admin",
  "email": "admin@example.com",
  "first_name": "Admin",
  "last_name": "User",
  "is_staff": true,
  "is_superuser": true,
  "role": "admin",
  "permissions": [
    "manage_sales",
    "manage_stock",
    "manage_users",
    "assign_roles",
    "manage_categories",
    "manage_products",
    "view_reports"
  ],
  "persona": {
    "id": 1,
    "nombres": "Admin",
    "apellidos": "User",
    "email": "admin@example.com",
    "telefono": "123456789",
    "genero": "PREFIERE_NO_DECIR",
    "tipo": "EMPLEADO"
  }
}
```

---

## 📦 Catálogo

### Categorías

#### Listar Categorías
```
GET /api/v1/catalog/categorias/
```

**Permisos:** Público (sin autenticación)

**Filtros disponibles:**
- `?estado=activo` - Filtrar por estado

**Response:**
```json
{
  "count": 10,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "nombre": "Poleras",
      "estado": "activo",
      "creado_en": "2025-01-01T10:00:00Z",
      "actualizado_en": "2025-01-01T10:00:00Z"
    }
  ]
}
```

#### Crear Categoría
```
POST /api/v1/catalog/categorias/
```

**Permisos:** Autenticado

**Request Body:**
```json
{
  "nombre": "Nueva Categoría",
  "estado": "activo"
}
```

#### Obtener Categoría
```
GET /api/v1/catalog/categorias/{id}/
```

#### Actualizar Categoría
```
PUT /api/v1/catalog/categorias/{id}/
PATCH /api/v1/catalog/categorias/{id}/
```

**Request Body (PUT):**
```json
{
  "nombre": "Categoría Actualizada",
  "estado": "activo"
}
```

**Request Body (PATCH):**
```json
{
  "nombre": "Solo actualizar nombre"
}
```

#### Eliminar Categoría
```
DELETE /api/v1/catalog/categorias/{id}/
```

---

### Productos

#### Listar Productos
```
GET /api/v1/catalog/productos/
```

**Permisos:** Público (sin autenticación)

**Filtros disponibles:**
- `?categoria=1` - Filtrar por categoría
- `?estado=activo` - Filtrar por estado
- `?search=polera` - Buscar por nombre o descripción

**Response:**
```json
{
  "count": 50,
  "next": "http://localhost:8000/api/v1/catalog/productos/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "codigo": "PROD-001",
      "slug": "polera-basica-algodon",
      "nombre": "Polera Básica Algodón",
      "categoria": 1,
      "descripcion": "Polera 100% algodón",
      "estado": "activo",
      "creado_en": "2025-01-01T10:00:00Z",
      "actualizado_en": "2025-01-01T10:00:00Z",
      "imagenes": [
        {
          "id": 1,
          "url": "https://example.com/imagen.jpg",
          "principal": true
        }
      ],
      "variantes": [
        {
          "id": 1,
          "sku": "PROD-001-S-BLACK",
          "talla": "S",
          "color": "Negro",
          "precio": "29.99",
          "costo": "15.00",
          "stock": 10,
          "barcode": "1234567890123"
        }
      ]
    }
  ]
}
```

#### Crear Producto
```
POST /api/v1/catalog/productos/
```

**Permisos:** Autenticado

**Request Body:**
```json
{
  "nombre": "Nuevo Producto",
  "categoria": 1,
  "descripcion": "Descripción del producto",
  "codigo": "PROD-002",
  "slug": "nuevo-producto",
  "estado": "activo"
}
```

#### Obtener Producto
```
GET /api/v1/catalog/productos/{id}/
```

#### Actualizar Producto
```
PUT /api/v1/catalog/productos/{id}/
PATCH /api/v1/catalog/productos/{id}/
```

#### Eliminar Producto
```
DELETE /api/v1/catalog/productos/{id}/
```

---

### Variantes de Producto

#### Listar Variantes
```
GET /api/v1/catalog/variantes/
```

**Filtros disponibles:**
- `?producto=1` - Filtrar por producto
- `?estado=activo` - Filtrar por estado

**Response:**
```json
{
  "count": 20,
  "results": [
    {
      "id": 1,
      "producto": 1,
      "sku": "PROD-001-S-BLACK",
      "talla": "S",
      "color": "Negro",
      "precio": "29.99",
      "costo": "15.00",
      "stock": 10,
      "estado": "activo",
      "barcode": "1234567890123",
      "creado_en": "2025-01-01T10:00:00Z"
    }
  ]
}
```

#### Crear Variante
```
POST /api/v1/catalog/variantes/
```

**Request Body:**
```json
{
  "producto": 1,
  "sku": "PROD-001-M-WHITE",
  "talla": "M",
  "color": "Blanco",
  "precio": "29.99",
  "costo": "15.00",
  "stock": 15,
  "barcode": "1234567890124",
  "estado": "activo"
}
```

#### Actualizar/Eliminar Variante
```
PUT/PATCH /api/v1/catalog/variantes/{id}/
DELETE /api/v1/catalog/variantes/{id}/
```

---

### Imágenes de Producto

#### Listar Imágenes
```
GET /api/v1/catalog/imagenes/
```

**Filtros:**
- `?producto=1` - Filtrar por producto

#### Crear Imagen
```
POST /api/v1/catalog/imagenes/
```

**Request Body:**
```json
{
  "producto": 1,
  "url": "https://example.com/imagen.jpg",
  "principal": true
}
```

#### Eliminar Imagen
```
DELETE /api/v1/catalog/imagenes/{id}/
```

---

## 👥 Personas (Clientes, Empleados, Proveedores)

#### Listar Personas
```
GET /api/v1/people/personas/
```

**Permisos:** Autenticado

**Filtros:**
- `?tipo=CLIENTE` - CLIENTE, EMPLEADO, PROVEEDOR
- `?estado=ACTIVO` - ACTIVO, INACTIVO
- `?search=juan` - Buscar por nombre, apellido, email, teléfono

**Response:**
```json
{
  "count": 30,
  "results": [
    {
      "id": 1,
      "usuario": 5,
      "nombres": "Juan",
      "apellidos": "Pérez",
      "email": "juan@example.com",
      "telefono": "123456789",
      "genero": "MASCULINO",
      "tipo": "CLIENTE",
      "estado": "ACTIVO",
      "creado_en": "2025-01-01T10:00:00Z",
      "direcciones": [
        {
          "id": 1,
          "zona": "Zona Sur",
          "calle": "Calle Principal",
          "numero": "123",
          "referencia": "Cerca del parque",
          "principal": true,
          "estado": "ACTIVO"
        }
      ]
    }
  ]
}
```

#### Crear Persona
```
POST /api/v1/people/personas/
```

**Request Body:**
```json
{
  "nombres": "María",
  "apellidos": "García",
  "email": "maria@example.com",
  "telefono": "987654321",
  "genero": "FEMENINO",
  "tipo": "CLIENTE",
  "estado": "ACTIVO",
  "usuario": null
}
```

#### CRUD Completo
```
GET /api/v1/people/personas/{id}/
PUT /api/v1/people/personas/{id}/
PATCH /api/v1/people/personas/{id}/
DELETE /api/v1/people/personas/{id}/
```

---

### Direcciones

#### Listar Direcciones
```
GET /api/v1/people/direcciones/
```

**Filtros:**
- `?persona=1` - Filtrar por persona
- `?estado=ACTIVO`
- `?principal=true`

#### Crear Dirección
```
POST /api/v1/people/direcciones/
```

**Request Body:**
```json
{
  "persona": 1,
  "zona": "Zona Norte",
  "calle": "Av. Principal",
  "numero": "456",
  "referencia": "Edificio azul",
  "lat": "-16.5000",
  "lng": "-68.1500",
  "principal": false,
  "estado": "ACTIVO"
}
```

---

## 📊 Inventario

### Movimientos de Inventario

#### Listar Movimientos
```
GET /api/v1/inventory/movimientos/
```

**Permisos:** Autenticado

**Response:**
```json
{
  "count": 100,
  "results": [
    {
      "id": 1,
      "producto_variante": 1,
      "tipo": "INGRESO",
      "cantidad": 50,
      "nota_ingreso": 1,
      "nota_origen": "COMPRA-001",
      "creado_en": "2025-01-01T10:00:00Z"
    }
  ]
}
```

**Tipos de Movimiento:**
- `VENTA` - Salida por venta
- `INGRESO` - Entrada de mercadería
- `EGRESO` - Salida por otro motivo
- `AJUSTE_POSITIVO` - Corrección de inventario (+)
- `AJUSTE_NEGATIVO` - Corrección de inventario (-)

#### Crear Movimiento
```
POST /api/v1/inventory/movimientos/
```

**Request Body:**
```json
{
  "producto_variante": 1,
  "tipo": "INGRESO",
  "cantidad": 50,
  "nota_ingreso": 1,
  "nota_origen": "COMPRA-001"
}
```

---

### Proveedores

#### Listar Proveedores
```
GET /api/v1/inventory/proveedores/
```

**Response:**
```json
{
  "results": [
    {
      "id": 1,
      "nombre": "Proveedor ABC",
      "descripcion": "Proveedor de textiles",
      "telefono": "123456789",
      "email": "contacto@proveedor.com",
      "direccion": "Av. Proveedores 123",
      "estado": "activo",
      "creado_en": "2025-01-01T10:00:00Z"
    }
  ]
}
```

#### Crear Proveedor
```
POST /api/v1/inventory/proveedores/
```

**Request Body:**
```json
{
  "nombre": "Nuevo Proveedor",
  "descripcion": "Descripción del proveedor",
  "telefono": "123456789",
  "email": "nuevo@proveedor.com",
  "direccion": "Dirección del proveedor",
  "estado": "activo"
}
```

---

### Notas de Ingreso

#### Listar Notas de Ingreso
```
GET /api/v1/inventory/notas-ingreso/
```

**Response:**
```json
{
  "results": [
    {
      "id": 1,
      "proveedor": 1,
      "codigo": "ING-001",
      "fecha": "2025-01-01T10:00:00Z",
      "total": "1500.00",
      "estado": "INGRESO",
      "observacion": "Primera compra del año"
    }
  ]
}
```

#### Crear Nota de Ingreso
```
POST /api/v1/inventory/notas-ingreso/
```

**Request Body:**
```json
{
  "proveedor": 1,
  "codigo": "ING-002",
  "total": "2500.00",
  "estado": "INGRESO",
  "observacion": "Compra de temporada"
}
```

---

## 💰 Ventas

### Notas de Venta

#### Listar Ventas
```
GET /api/v1/sales/ventas/
```

**Permisos:** Autenticado

**Response:**
```json
{
  "count": 50,
  "results": [
    {
      "id": 1,
      "persona": 1,
      "direccion": 1,
      "codigo": "VTA-001",
      "estado": "PAGADA",
      "total": "150.00",
      "creado_en": "2025-01-01T10:00:00Z",
      "detalles": [
        {
          "id": 1,
          "producto_variante": 1,
          "cantidad": 2,
          "precio_unitario": "75.00",
          "descuento": "0.00",
          "subtotal": "150.00"
        }
      ],
      "pagos": [
        {
          "id": 1,
          "monto": "150.00",
          "metodo": "EFECTIVO",
          "estado": "CONFIRMADO",
          "referencia": null
        }
      ]
    }
  ]
}
```

**Estados de Venta:**
- `BORRADOR` - En proceso
- `PAGADA` - Pagada completamente
- `ENVIADA` - Enviada al cliente
- `ANULADA` - Cancelada

#### Crear Venta
```
POST /api/v1/sales/ventas/
```

**Request Body:**
```json
{
  "persona": 1,
  "direccion": 1,
  "codigo": "VTA-002",
  "estado": "BORRADOR",
  "total": "200.00",
  "detalles": [
    {
      "producto_variante": 1,
      "cantidad": 2,
      "precio_unitario": "100.00",
      "descuento": "0.00"
    }
  ]
}
```

#### Actualizar Venta
```
PUT /api/v1/sales/ventas/{id}/
PATCH /api/v1/sales/ventas/{id}/
```

#### Eliminar Venta
```
DELETE /api/v1/sales/ventas/{id}/
```

---

### Pagos

#### Listar Pagos
```
GET /api/v1/sales/pagos/
```

**Response:**
```json
{
  "results": [
    {
      "id": 1,
      "nota_venta": 1,
      "monto": "150.00",
      "metodo": "EFECTIVO",
      "estado": "CONFIRMADO",
      "referencia": null,
      "creado_en": "2025-01-01T10:00:00Z"
    }
  ]
}
```

**Métodos de Pago:**
- `EFECTIVO`
- `TRANSFERENCIA`
- `TARJETA`

**Estados de Pago:**
- `PENDIENTE`
- `CONFIRMADO`
- `ANULADO`

#### Crear Pago
```
POST /api/v1/sales/pagos/
```

**Request Body:**
```json
{
  "nota_venta": 1,
  "monto": "150.00",
  "metodo": "EFECTIVO",
  "estado": "CONFIRMADO",
  "referencia": null
}
```

---

## 🛒 Carrito de Compras

### Carritos

#### Listar Carritos
```
GET /api/v1/cart/carritos/
```

**Response:**
```json
{
  "results": [
    {
      "id": 1,
      "persona": 1,
      "estado": "CREADO",
      "creado_en": "2025-01-01T10:00:00Z",
      "items": [
        {
          "id": 1,
          "producto_variante": 1,
          "cantidad": 2,
          "precio": "29.99",
          "subtotal": "59.98"
        }
      ]
    }
  ]
}
```

**Estados de Carrito:**
- `CREADO` - Activo
- `CONVERTIDO` - Convertido a venta
- `ABANDONADO` - Abandonado por el cliente

#### Crear Carrito
```
POST /api/v1/cart/carritos/
```

**Request Body:**
```json
{
  "persona": 1,
  "estado": "CREADO"
}
```

---

### Items del Carrito

#### Listar Items
```
GET /api/v1/cart/items/
```

**Filtros:**
- `?carrito=1` - Items de un carrito específico

#### Agregar Item al Carrito
```
POST /api/v1/cart/items/
```

**Request Body:**
```json
{
  "carrito": 1,
  "producto_variante": 1,
  "cantidad": 2,
  "precio": "29.99"
}
```

#### Actualizar/Eliminar Item
```
PUT /api/v1/cart/items/{id}/
DELETE /api/v1/cart/items/{id}/
```

---

## 🚚 Envíos

#### Listar Envíos
```
GET /api/v1/shipping/envios/
```

**Response:**
```json
{
  "results": [
    {
      "id": 1,
      "nota_venta": 1,
      "estado": "EN_RUTA",
      "tracking": "TRACK-12345",
      "observacion": "En camino al destino",
      "creado_en": "2025-01-01T10:00:00Z"
    }
  ]
}
```

**Estados de Envío:**
- `PENDIENTE` - Pendiente de preparación
- `PREPARANDO` - En preparación
- `EN_RUTA` - En camino
- `ENTREGADO` - Entregado
- `FALLIDO` - Fallo en la entrega

#### Crear Envío
```
POST /api/v1/shipping/envios/
```

**Request Body:**
```json
{
  "nota_venta": 1,
  "estado": "PENDIENTE",
  "tracking": "TRACK-12345",
  "observacion": "Dirección verificada"
}
```

---

## ⭐ Opiniones/Reviews

#### Listar Opiniones
```
GET /api/v1/reviews/opiniones/
```

**Filtros:**
- `?producto=1` - Opiniones de un producto

**Response:**
```json
{
  "results": [
    {
      "id": 1,
      "usuario": 5,
      "producto": 1,
      "rating": 5,
      "comentario": "Excelente producto, muy recomendado",
      "estado": "APROBADA",
      "creado_en": "2025-01-01T10:00:00Z"
    }
  ]
}
```

**Estados:**
- `PENDIENTE` - Pendiente de moderación
- `APROBADA` - Aprobada y visible
- `RECHAZADA` - Rechazada

#### Crear Opinión
```
POST /api/v1/reviews/opiniones/
```

**Request Body:**
```json
{
  "usuario": 5,
  "producto": 1,
  "rating": 5,
  "comentario": "Me encantó el producto",
  "estado": "PENDIENTE"
}
```

**Nota:** Un usuario solo puede dejar una opinión por producto (unique_together)

---

## 💳 Créditos y Cuotas

### Créditos

#### Listar Créditos
```
GET /api/v1/credit/creditos/
```

**Response:**
```json
{
  "results": [
    {
      "id": 1,
      "nota_venta": 1,
      "monto": "1000.00",
      "cuotas": 6,
      "periodicidad": "MENSUAL",
      "estado": "VIGENTE",
      "creado_en": "2025-01-01T10:00:00Z"
    }
  ]
}
```

**Estados de Crédito:**
- `APROBADO` - Aprobado pero no activo
- `RECHAZADO` - Rechazado
- `VIGENTE` - Activo y en curso
- `CANCELADO` - Pagado completamente
- `VENCIDO` - Vencido por falta de pago

**Periodicidad:**
- `DIARIO`
- `QUINCENAL`
- `MENSUAL`

#### Crear Crédito
```
POST /api/v1/credit/creditos/
```

**Request Body:**
```json
{
  "nota_venta": 1,
  "monto": "1000.00",
  "cuotas": 6,
  "periodicidad": "MENSUAL",
  "estado": "VIGENTE"
}
```

---

### Cuotas

#### Listar Cuotas
```
GET /api/v1/credit/cuotas/
```

**Filtros:**
- `?credito=1` - Cuotas de un crédito específico

**Response:**
```json
{
  "results": [
    {
      "id": 1,
      "credito": 1,
      "numero": 1,
      "fecha_vencimiento": "2025-02-01",
      "monto": "166.67",
      "estado": "VIGENTE",
      "creado_en": "2025-01-01T10:00:00Z"
    }
  ]
}
```

**Estados de Cuota:**
- `VIGENTE` - Pendiente de pago
- `PARCIAL` - Pago parcial
- `PAGADA` - Pagada completamente
- `VENCIDA` - Vencida sin pagar
- `CONDONADA` - Perdonada/cancelada

---

### Pagos de Cuota

#### Listar Pagos de Cuota
```
GET /api/v1/credit/pago-cuotas/
```

#### Registrar Pago de Cuota
```
POST /api/v1/credit/pago-cuotas/
```

**Request Body:**
```json
{
  "cuota": 1,
  "pago": 1,
  "monto_aplicado": "166.67"
}
```

---

## 📈 Reportes

**Nota:** Este módulo aún no tiene endpoints implementados. Se puede extender según necesidades.

```
GET /api/v1/reports/
```

---

## 🔧 Configuración

**Nota:** Este módulo aún no tiene endpoints implementados.

```
GET /api/v1/config/
```

---

## 📝 Notas Importantes

### Paginación
Todas las listas están paginadas. La respuesta incluye:
```json
{
  "count": 100,
  "next": "http://localhost:8000/api/v1/endpoint/?page=2",
  "previous": null,
  "results": [...]
}
```

### Filtros
La mayoría de endpoints soportan filtros vía query params:
- Búsqueda: `?search=texto`
- Ordenamiento: `?ordering=campo` o `?ordering=-campo` (descendente)
- Filtros específicos según el modelo

### Permisos
- **Público:** No requiere autenticación (ej: listar productos)
- **Autenticado:** Requiere token JWT
- **IsAuthenticatedOrReadOnly:** GET público, POST/PUT/DELETE requieren auth

### Códigos de Estado HTTP
- `200 OK` - Éxito
- `201 Created` - Recurso creado
- `204 No Content` - Eliminación exitosa
- `400 Bad Request` - Error en los datos enviados
- `401 Unauthorized` - Token inválido o no enviado
- `403 Forbidden` - Sin permisos
- `404 Not Found` - Recurso no encontrado
- `500 Internal Server Error` - Error del servidor

---

## 🧪 Testing con cURL

### Ejemplo: Login
```bash
curl -X POST http://localhost:8000/api/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

### Ejemplo: Listar Productos
```bash
curl http://localhost:8000/api/v1/catalog/productos/
```

### Ejemplo: Crear Producto (con Auth)
```bash
curl -X POST http://localhost:8000/api/v1/catalog/productos/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer {tu_token}" \
  -d '{
    "nombre": "Nuevo Producto",
    "categoria": 1,
    "descripcion": "Descripción",
    "estado": "activo"
  }'
```

---

## 📚 Recursos Adicionales

- **Django REST Framework:** https://www.django-rest-framework.org/
- **JWT Authentication:** https://django-rest-framework-simplejwt.readthedocs.io/
- **DRF Spectacular:** https://drf-spectacular.readthedocs.io/

---

**Última actualización:** 2025-11-09
