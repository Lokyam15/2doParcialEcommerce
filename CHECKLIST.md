# ✅ Checklist de Verificación

Usa este checklist para verificar que todo está funcionando correctamente.

---

## 🔧 Configuración Inicial

### Backend
- [ ] Dependencias instaladas (`pip install -r requirements.txt`)
- [ ] Migraciones aplicadas (`python manage.py migrate`)
- [ ] Superusuario creado (`python manage.py createsuperuser`)
- [ ] Usuarios de prueba creados (opcional)
- [ ] Archivo `.env` configurado (si es necesario)

### Frontend
- [ ] Dependencias instaladas (`npm install`)
- [ ] Axios instalado (debe estar en `package.json`)
- [ ] Archivos de servicios creados en `src/services/`
- [ ] Archivo de configuración API creado (`src/config/api.js`)

---

## 🚀 Verificación de Servidores

### Backend (Puerto 8000)
- [ ] Servidor inicia sin errores (`python manage.py runserver`)
- [ ] Admin panel accesible en `http://localhost:8000/admin/`
- [ ] Swagger docs accesible en `http://localhost:8000/api/docs/`
- [ ] No hay errores de CORS en la consola

### Frontend (Puerto 5173)
- [ ] Servidor inicia sin errores (`npm run dev`)
- [ ] Aplicación carga en `http://localhost:5173/`
- [ ] No hay errores en la consola del navegador
- [ ] Los assets se cargan correctamente

---

## 🔐 Autenticación

### Login
- [ ] El panel de login se abre correctamente
- [ ] Puedes ingresar usuario y contraseña
- [ ] Al hacer login con credenciales correctas, se autentica
- [ ] Al hacer login con credenciales incorrectas, muestra error
- [ ] Después del login, se muestra el nombre del usuario
- [ ] El token se guarda en localStorage

### Persistencia de Sesión
- [ ] Al recargar la página, la sesión persiste
- [ ] Los datos del usuario se mantienen después de recargar
- [ ] El botón de logout funciona
- [ ] Después del logout, vuelve al estado no autenticado

### Network (Verificar en DevTools)
- [ ] La petición a `/api/v1/auth/login/` se envía correctamente
- [ ] Se reciben los tokens `access` y `refresh`
- [ ] Las peticiones subsecuentes incluyen el header `Authorization`
- [ ] El token se refresca automáticamente cuando expira

---

## 📡 APIs - Endpoints Básicos

### Autenticación
- [ ] `POST /api/v1/auth/login/` responde correctamente
- [ ] `GET /api/v1/auth/user-info/` devuelve info del usuario
- [ ] `POST /api/v1/auth/refresh/` refresca el token

### Catálogo
- [ ] `GET /api/v1/catalog/categorias/` lista categorías
- [ ] `POST /api/v1/catalog/categorias/` crea categoría (auth requerida)
- [ ] `GET /api/v1/catalog/productos/` lista productos
- [ ] `POST /api/v1/catalog/productos/` crea producto (auth requerida)

### Personas
- [ ] `GET /api/v1/people/personas/` lista personas (auth requerida)
- [ ] `POST /api/v1/people/personas/` crea persona (auth requerida)

### Inventario
- [ ] `GET /api/v1/inventory/movimientos/` lista movimientos (auth requerida)
- [ ] `GET /api/v1/inventory/proveedores/` lista proveedores (auth requerida)

### Ventas
- [ ] `GET /api/v1/sales/ventas/` lista ventas (auth requerida)
- [ ] `POST /api/v1/sales/ventas/` crea venta (auth requerida)

---

## 🎨 Servicios Frontend

### authService
- [ ] `login()` funciona correctamente
- [ ] `logout()` limpia el localStorage
- [ ] `isAuthenticated()` devuelve el estado correcto
- [ ] `getCurrentUser()` devuelve el usuario guardado
- [ ] `getUserInfo()` obtiene datos del backend

### productService
- [ ] `getAllProducts()` obtiene productos
- [ ] `createProduct()` crea un producto
- [ ] `updateProduct()` actualiza un producto
- [ ] `deleteProduct()` elimina un producto

### categoryService
- [ ] `getAllCategories()` obtiene categorías
- [ ] `createCategory()` crea una categoría
- [ ] `updateCategory()` actualiza una categoría
- [ ] `deleteCategory()` elimina una categoría

### Otros servicios
- [ ] `userService` funciona correctamente
- [ ] `inventoryService` funciona correctamente
- [ ] `salesService` funciona correctamente

---

## 🎯 Componentes de Ejemplo

### ProductManagerExample
- [ ] Se carga sin errores
- [ ] Lista productos del backend
- [ ] Puede crear un producto nuevo
- [ ] Puede editar un producto existente
- [ ] Puede cambiar el estado de un producto
- [ ] Puede eliminar un producto
- [ ] Muestra mensajes de error apropiados
- [ ] Muestra loader durante las peticiones

---

## 👤 Roles y Permisos

### Superusuario (Admin)
- [ ] Se identifica como `role: 'admin'`
- [ ] Tiene todos los permisos
- [ ] Puede acceder a todos los módulos

### Staff (Seller)
- [ ] Se identifica como `role: 'seller'`
- [ ] Tiene permisos limitados
- [ ] Solo puede acceder a módulos de vendedor

### Usuario Normal (Customer)
- [ ] Se identifica como `role: 'customer'`
- [ ] No tiene permisos administrativos
- [ ] Solo puede ver productos (sin auth)

---

## 🔍 Testing Manual

### Crear Categoría
1. [ ] Login como admin
2. [ ] Ir a Gestión de Categorías
3. [ ] Hacer clic en "Nueva Categoría"
4. [ ] Ingresar nombre
5. [ ] Guardar
6. [ ] Verificar que aparece en la lista

### Crear Producto
1. [ ] Login como admin
2. [ ] Ir a Gestión de Productos
3. [ ] Hacer clic en "Nuevo Producto"
4. [ ] Llenar formulario
5. [ ] Seleccionar categoría
6. [ ] Guardar
7. [ ] Verificar que aparece en la lista

### Editar Producto
1. [ ] Hacer clic en botón de editar
2. [ ] Modificar datos
3. [ ] Guardar
4. [ ] Verificar que los cambios se reflejan

### Eliminar Producto
1. [ ] Hacer clic en botón de eliminar
2. [ ] Confirmar eliminación
3. [ ] Verificar que se eliminó de la lista

---

## 🐛 Verificación de Errores

### Manejo de Errores de Red
- [ ] Si el backend no está corriendo, muestra error apropiado
- [ ] Si hay error 401, muestra mensaje de autenticación
- [ ] Si hay error 500, muestra error del servidor
- [ ] Los errores se pueden cerrar

### Validaciones
- [ ] Los campos requeridos están marcados
- [ ] No permite guardar sin datos requeridos
- [ ] Muestra mensajes de validación claros

### Estados de Carga
- [ ] Muestra loader mientras carga datos
- [ ] Deshabilita botones durante peticiones
- [ ] No permite doble submit

---

## 📱 Responsive

- [ ] La aplicación se ve bien en desktop
- [ ] Las tablas son responsive
- [ ] Los formularios se adaptan al tamaño de pantalla
- [ ] Los botones son accesibles en móvil

---

## 🔒 Seguridad

### Tokens
- [ ] Los tokens no se muestran en la UI
- [ ] Los tokens se guardan de forma segura
- [ ] Los tokens expiran correctamente
- [ ] El refresh funciona automáticamente

### Autenticación
- [ ] No se puede acceder a rutas protegidas sin login
- [ ] El logout limpia completamente la sesión
- [ ] Las credenciales no se guardan en el código

---

## 📊 Performance

- [ ] Las listas cargan en menos de 2 segundos
- [ ] No hay memory leaks al navegar
- [ ] Las imágenes se cargan correctamente
- [ ] No hay re-renders innecesarios

---

## 📝 Documentación

- [ ] README.md actualizado
- [ ] CONEXION_API.md tiene información completa
- [ ] GUIA_ACTUALIZACION.md es clara
- [ ] Comentarios en el código son útiles

---

## 🎓 Próximos Pasos

Una vez que todo esté ✅:

1. [ ] Actualizar componentes restantes siguiendo GUIA_ACTUALIZACION.md
2. [ ] Agregar validaciones de formulario
3. [ ] Implementar paginación en las listas
4. [ ] Agregar búsqueda y filtros
5. [ ] Implementar carga de imágenes
6. [ ] Agregar notificaciones/toasts
7. [ ] Mejorar UX con animaciones
8. [ ] Agregar tests unitarios
9. [ ] Preparar para producción

---

## 🚨 Si Algo No Funciona

1. **Revisa la consola del navegador** (F12)
   - ¿Hay errores de JavaScript?
   - ¿Las peticiones HTTP fallan?

2. **Revisa la terminal del backend**
   - ¿Hay errores de Django?
   - ¿Las peticiones llegan al backend?

3. **Verifica los endpoints**
   - Usa Swagger: http://localhost:8000/api/docs/
   - Prueba manualmente con curl o Postman

4. **Limpia y reinicia**
   ```powershell
   # Frontend
   localStorage.clear() # en consola del navegador
   
   # Backend
   # Reinicia el servidor
   ```

5. **Revisa las guías**
   - RESUMEN_CONEXION.md
   - COMANDOS_UTILES.md
   - GUIA_ACTUALIZACION.md

---

## ✨ Todo Funciona!

Si todos los checks están ✅, ¡felicidades! Tu frontend y backend están correctamente conectados.

Ahora puedes:
- Empezar a desarrollar nuevas funcionalidades
- Actualizar los componentes existentes
- Agregar más endpoints según necesites

¡Éxito con tu proyecto! 🚀
