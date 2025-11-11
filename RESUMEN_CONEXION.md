# 🎉 CONEXIÓN FRONTEND-BACKEND COMPLETADA

## ✅ Resumen de Cambios Realizados

### 🔧 Backend (Django)

1. **Nuevo Endpoint de Usuario** (`authx/views.py`)
   - `GET /api/v1/auth/user-info/` - Devuelve información del usuario autenticado
   - Incluye roles y permisos basados en `is_superuser` y `is_staff`
   - Integra información del modelo `Persona` si existe

2. **URLs Actualizadas** (`authx/urls.py`)
   - Se agregó la ruta para `user-info`

### 🎨 Frontend (React + Vite)

#### Archivos Nuevos Creados:

1. **Configuración de API** (`src/config/api.js`)
   - Configuración de axios con interceptores
   - Manejo automático de tokens JWT
   - Refresh automático de tokens expirados

2. **Servicios** (`src/services/`)
   - `authService.js` - Autenticación y login
   - `productService.js` - Gestión de productos
   - `categoryService.js` - Gestión de categorías
   - `userService.js` - Gestión de usuarios/personas
   - `inventoryService.js` - Gestión de inventario
   - `salesService.js` - Gestión de ventas
   - `index.js` - Exportación centralizada

3. **Componente de Ejemplo** (`src/features/admin/ProductManagerExample.jsx`)
   - Ejemplo completo de componente conectado al backend
   - Incluye CRUD completo (Create, Read, Update, Delete)
   - Manejo de errores y estados de carga

4. **Estilos** (`src/features/admin/ConnectedComponents.css`)
   - Estilos para componentes conectados
   - Alertas, loaders, tablas, formularios

5. **Documentación** (`CONEXION_API.md`)
   - Guía completa de uso
   - Instrucciones de configuración
   - Ejemplos de código

#### Archivos Modificados:

1. **LoginPanel** (`src/features/auth/LoginPanel.jsx`)
   - Conectado al backend
   - Manejo de errores mejorado
   - Estados de carga

2. **App.jsx** (`src/App.jsx`)
   - Persistencia de sesión con localStorage
   - Logout conectado al servicio de autenticación

3. **package.json**
   - Se agregó axios como dependencia

---

## 🚀 Cómo Ejecutar

### 1. Backend

```powershell
cd c:\Users\lokya\Desktop\vscode\examen2\boutique-main

# Configuración inicial (solo la primera vez)
.\setup.ps1

# O manualmente:
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser

# Iniciar servidor
python manage.py runserver
```

El backend estará en: `http://localhost:8000`

### 2. Frontend

```powershell
cd c:\Users\lokya\Desktop\vscode\examen2\Frontend

# Instalar dependencias (ya hecho)
npm install

# Iniciar servidor de desarrollo
npm run dev
```

El frontend estará en: `http://localhost:5173`

---

## 🔐 Credenciales de Prueba

Necesitas crear usuarios en Django. Puedes usar el script `setup.ps1` o crear manualmente:

### Superusuario (Administrador)
```bash
python manage.py createsuperuser
```

### Usuarios de Prueba (con setup.ps1)
- **Vendedor**: `vendedor` / `vendedor123`
- **Cliente**: `cliente` / `cliente123`

---

## 📋 Endpoints Disponibles

### Autenticación
- `POST /api/v1/auth/login/` - Login (devuelve tokens JWT)
- `POST /api/v1/auth/refresh/` - Refrescar token
- `GET /api/v1/auth/user-info/` - Info del usuario autenticado

### Catálogo
- `/api/v1/catalog/categorias/` - CRUD de categorías
- `/api/v1/catalog/productos/` - CRUD de productos
- `/api/v1/catalog/variantes/` - CRUD de variantes
- `/api/v1/catalog/imagenes/` - CRUD de imágenes

### Personas
- `/api/v1/people/personas/` - CRUD de personas
- `/api/v1/people/direcciones/` - CRUD de direcciones

### Inventario
- `/api/v1/inventory/movimientos/` - Movimientos
- `/api/v1/inventory/proveedores/` - Proveedores
- `/api/v1/inventory/notas-ingreso/` - Notas de ingreso

### Ventas
- `/api/v1/sales/ventas/` - CRUD de ventas
- `/api/v1/sales/pagos/` - CRUD de pagos

---

## 💡 Ejemplos de Uso

### Login
```javascript
import authService from './services/authService';

const userData = await authService.login('vendedor', 'vendedor123');
console.log(userData);
// {
//   id: 2,
//   username: 'vendedor',
//   role: 'seller',
//   permissions: ['manage_sales', 'view_stock'],
//   ...
// }
```

### Obtener Productos
```javascript
import { productService } from './services';

const products = await productService.getAllProducts();
```

### Crear Producto
```javascript
const newProduct = await productService.createProduct({
  nombre: 'Polera Nueva',
  categoria: 1,
  descripcion: 'Descripción',
  estado: 'activo'
});
```

### Crear Venta
```javascript
import { salesService } from './services';

const sale = await salesService.createSale({
  persona: 1,
  codigo: 'VTA-001',
  estado: 'BORRADOR',
  total: 100.00
});
```

---

## 🎯 Próximos Pasos

### Para Completar la Integración:

1. **Actualizar Componentes Existentes**
   - Modificar `ProductManager.jsx` usando `ProductManagerExample.jsx` como referencia
   - Actualizar `CategoryManager.jsx`
   - Actualizar `UserManager.jsx`
   - Actualizar `SalesManager.jsx`
   - Actualizar `Inventory.jsx`

2. **Agregar Funcionalidades**
   - Paginación en las listas
   - Búsqueda y filtros
   - Validaciones en formularios
   - Carga de imágenes
   - Gestión de variantes de productos

3. **Mejorar UX**
   - Loaders durante peticiones
   - Mensajes de éxito/error
   - Confirmaciones antes de eliminar
   - Toasts/notificaciones

4. **Manejo de Errores**
   - Validaciones de formulario
   - Mensajes de error específicos
   - Fallbacks cuando falla el backend

---

## 📚 Documentación de la API

El backend incluye documentación automática:

- **Swagger UI**: http://localhost:8000/api/docs/
- **Schema**: http://localhost:8000/api/schema/

---

## 🔍 Verificar que Todo Funciona

1. Inicia el backend: `python manage.py runserver`
2. Inicia el frontend: `npm run dev`
3. Abre el navegador en `http://localhost:5173`
4. Haz clic en el botón de usuario para abrir el login
5. Ingresa credenciales de un usuario Django
6. Si el login es exitoso, verás el panel de administración

---

## 🐛 Troubleshooting

### Error: "No se pudo conectar con el servidor"
✅ Verifica que el backend esté corriendo en `http://localhost:8000`

### Error: "Usuario o contraseña incorrectos"
✅ Verifica que el usuario exista en Django
✅ Usa `python manage.py shell` para crear usuarios si es necesario

### Error de CORS
✅ Verifica que `CORS_ALLOW_ALL_ORIGINS = True` en `settings.py`

### Token expirado
✅ El sistema lo refresca automáticamente
✅ Si falla, limpia localStorage: `localStorage.clear()`

---

## 📞 Ayuda Adicional

Si necesitas ayuda:
1. Revisa la consola del navegador (F12)
2. Revisa los logs del backend en la terminal
3. Revisa el tab Network en DevTools para ver las peticiones HTTP
4. Lee `CONEXION_API.md` para más detalles

---

## ✨ Características Implementadas

✅ Autenticación JWT con refresh automático
✅ Persistencia de sesión
✅ Servicios completos para todas las entidades
✅ Manejo de errores
✅ Interceptores de axios
✅ Componente de ejemplo completamente funcional
✅ Documentación completa
✅ Scripts de configuración

---

¡Todo listo para empezar a desarrollar! 🚀
