# 🛠️ Comandos Útiles - Guía Rápida

## 🔴 Backend (Django)

### Iniciar servidor
```powershell
cd c:\Users\lokya\Desktop\vscode\examen2\boutique-main
python manage.py runserver
```

### Crear superusuario
```powershell
python manage.py createsuperuser
```

### Crear migraciones
```powershell
python manage.py makemigrations
python manage.py migrate
```

### Abrir shell de Django
```powershell
python manage.py shell
```

### Ver todas las rutas
```powershell
python manage.py show_urls
```

### Crear usuario de prueba (en shell)
```python
from django.contrib.auth.models import User
User.objects.create_user('vendedor', 'vendedor@test.com', 'vendedor123', is_staff=True)
```

### Ver usuarios existentes (en shell)
```python
from django.contrib.auth.models import User
for u in User.objects.all():
    print(f"{u.id}: {u.username} - Staff: {u.is_staff}, Super: {u.is_superuser}")
```

### Eliminar usuario (en shell)
```python
from django.contrib.auth.models import User
User.objects.get(username='usuario').delete()
```

---

## 🟢 Frontend (React)

### Iniciar servidor de desarrollo
```powershell
cd c:\Users\lokya\Desktop\vscode\examen2\Frontend
npm run dev
```

### Instalar nueva dependencia
```powershell
npm install nombre-paquete
```

### Build para producción
```powershell
npm run build
```

### Limpiar node_modules y reinstalar
```powershell
rm -r node_modules
npm install
```

---

## 🔍 Debugging

### Ver logs del backend
Los logs aparecen en la terminal donde ejecutaste `python manage.py runserver`

### Ver errores del frontend
1. Abre DevTools (F12)
2. Ve a la pestaña Console
3. Ve a la pestaña Network para ver peticiones HTTP

### Limpiar localStorage (en consola del navegador)
```javascript
localStorage.clear()
```

### Ver contenido del localStorage
```javascript
console.log(localStorage.getItem('access_token'))
console.log(localStorage.getItem('user'))
```

### Probar API manualmente con curl
```powershell
# Login
curl -X POST http://localhost:8000/api/v1/auth/login/ `
  -H "Content-Type: application/json" `
  -d '{"username":"vendedor","password":"vendedor123"}'

# Obtener productos (con token)
curl http://localhost:8000/api/v1/catalog/productos/ `
  -H "Authorization: Bearer TU_TOKEN_AQUI"
```

---

## 🗄️ Base de Datos

### Ver tablas en SQLite
```powershell
# Instalar sqlite3 si no lo tienes
# winget install SQLite.SQLite

# Abrir base de datos
sqlite3 db.sqlite3

# Comandos útiles dentro de sqlite3:
.tables                    # Ver todas las tablas
.schema tabla              # Ver estructura de una tabla
SELECT * FROM tabla;       # Ver datos de una tabla
.exit                      # Salir
```

### Resetear base de datos (¡CUIDADO! Borra todos los datos)
```powershell
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

---

## 📦 Gestión de Dependencias

### Backend - Ver paquetes instalados
```powershell
pip list
```

### Backend - Actualizar requirements.txt
```powershell
pip freeze > requirements.txt
```

### Frontend - Ver paquetes instalados
```powershell
npm list --depth=0
```

### Frontend - Verificar actualizaciones
```powershell
npm outdated
```

---

## 🐛 Solución de Problemas Comunes

### Error: "Port already in use"
```powershell
# Backend (puerto 8000)
netstat -ano | findstr :8000
taskkill /PID NUMERO_PID /F

# Frontend (puerto 5173)
netstat -ano | findstr :5173
taskkill /PID NUMERO_PID /F
```

### Error: "Module not found"
```powershell
# Backend
pip install -r requirements.txt

# Frontend
npm install
```

### Error: CORS
Verificar en `boutique-main/boutique/settings.py`:
```python
CORS_ALLOW_ALL_ORIGINS = True
```

### Error: Token inválido
```javascript
// En consola del navegador
localStorage.clear()
// Luego vuelve a hacer login
```

---

## 🧪 Testing

### Probar endpoint desde navegador
```
http://localhost:8000/api/docs/
```

### Probar que el backend está corriendo
```
http://localhost:8000/admin/
```

### Probar que el frontend está corriendo
```
http://localhost:5173/
```

---

## 📝 Scripts Personalizados

### Script para resetear y configurar todo
```powershell
# En boutique-main
.\setup.ps1
```

### Crear script personalizado
```powershell
# Crear archivo run.ps1
Write-Host "Iniciando backend..." -ForegroundColor Green
cd c:\Users\lokya\Desktop\vscode\examen2\boutique-main
Start-Process powershell -ArgumentList "-NoExit", "-Command", "python manage.py runserver"

Write-Host "Iniciando frontend..." -ForegroundColor Green
cd c:\Users\lokya\Desktop\vscode\examen2\Frontend
Start-Process powershell -ArgumentList "-NoExit", "-Command", "npm run dev"
```

---

## 🔐 Seguridad

### Cambiar SECRET_KEY en producción
En `boutique-main/.env`:
```
SECRET_KEY=tu-clave-secreta-super-segura-aqui
DEBUG=0
ALLOWED_HOSTS=tudominio.com,www.tudominio.com
```

### No subir archivos sensibles a Git
Verificar que `.gitignore` incluya:
```
.env
db.sqlite3
__pycache__/
node_modules/
```

---

## 📊 Monitoreo

### Ver peticiones HTTP en tiempo real
```powershell
# Backend - agregar middleware de logging si necesitas
```

### Ver tamaño del proyecto
```powershell
# Backend
du -sh boutique-main

# Frontend
du -sh Frontend
```

---

## 🚀 Deployment

### Preparar backend para producción
```powershell
python manage.py collectstatic
python manage.py check --deploy
```

### Build frontend para producción
```powershell
npm run build
# Archivos estarán en Frontend/dist/
```

---

## 💡 Tips Productivos

### Terminal dividida en VS Code
- `Ctrl + Shift + 5` - Nueva terminal
- `Ctrl + Shift + W` - Cerrar terminal

### Atajos útiles VS Code
- `Ctrl + P` - Buscar archivo
- `Ctrl + Shift + F` - Buscar en todos los archivos
- `F12` - Ir a definición
- `Ctrl + D` - Seleccionar siguiente ocurrencia

### Git útiles
```powershell
git status
git add .
git commit -m "Mensaje"
git push
```

---

## 📚 Recursos Adicionales

- **Django Docs**: https://docs.djangoproject.com/
- **DRF Docs**: https://www.django-rest-framework.org/
- **React Docs**: https://react.dev/
- **Axios Docs**: https://axios-http.com/
- **Vite Docs**: https://vitejs.dev/

---

¡Guarda este archivo para referencia rápida! 📌
