# 🚀 GUÍA RÁPIDA PARA INICIAR SESIÓN

## ❌ Problema Actual

Estás intentando hacer login con **EMAIL** (`maykol@gmail.com`) pero Django usa **USERNAME** para autenticación.

---

## ✅ SOLUCIÓN PASO A PASO

### 1️⃣ Verifica tus usuarios de Django

Abre una terminal y ejecuta:

```powershell
cd c:\Users\lokya\Desktop\vscode\examen2\boutique-main

# Si tienes entorno virtual, actívalo primero:
# .\venv\Scripts\Activate.ps1

# Verificar usuarios
python manage.py shell
```

Dentro del shell de Python, ejecuta:

```python
from django.contrib.auth.models import User

# Ver todos los usuarios
for u in User.objects.all():
    print(f"ID: {u.id}")
    print(f"USERNAME: {u.username}  ← USA ESTE PARA LOGIN")
    print(f"Email: {u.email}")
    print(f"Nombre: {u.first_name} {u.last_name}")
    print(f"Es Superusuario: {u.is_superuser}")
    print("-" * 50)

# Para salir del shell
exit()
```

---

### 2️⃣ Usa el USERNAME (no el email) para hacer login

En el formulario de login del frontend:
- ✅ **Usuario:** Tu `username` de Django (ejemplo: `admin`, `maykol`, etc.)
- ✅ **Contraseña:** La contraseña que usaste al crear el usuario
- ❌ **NO uses el email**

---

### 3️⃣ Si no recuerdas tu username o contraseña

#### Opción A: Crear un nuevo superusuario

```powershell
cd c:\Users\lokya\Desktop\vscode\examen2\boutique-main
python manage.py createsuperuser
```

Te pedirá:
1. **Username** (ejemplo: `admin`)
2. **Email** (opcional, puedes dejarlo vacío)
3. **Password** (debe tener mínimo 8 caracteres)
4. **Confirmar password**

#### Opción B: Cambiar contraseña de un usuario existente

```powershell
python manage.py changepassword nombre_de_usuario
```

---

### 4️⃣ Probar el login

1. **Asegúrate que el backend esté corriendo:**
   ```powershell
   cd c:\Users\lokya\Desktop\vscode\examen2\boutique-main
   python manage.py runserver
   ```
   
   Deberías ver: `Starting development server at http://127.0.0.1:8000/`

2. **Asegúrate que el frontend esté corriendo:**
   ```powershell
   cd c:\Users\lokya\Desktop\vscode\examen2\Frontend
   npm run dev
   ```
   
   Deberías ver: `Local: http://localhost:5173/`

3. **Abre el frontend:** http://localhost:5173

4. **Haz clic en el ícono de usuario** (arriba a la derecha)

5. **Ingresa:**
   - Usuario: Tu `username` (no email)
   - Contraseña: Tu contraseña

---

## 🔍 DEBUGGING

### Ver logs en el navegador

1. Abre DevTools (F12)
2. Ve a la pestaña **Console**
3. Intenta hacer login
4. Verás mensajes como:
   ```
   Intentando login con: admin
   ```
5. Si hay error, verás detalles del error

### Ver logs en el backend

En la terminal donde corre Django verás las peticiones:
```
[09/Nov/2025 10:30:45] "POST /api/v1/auth/login/ HTTP/1.1" 200 542
```

- `200` = Login exitoso ✅
- `401` = Credenciales incorrectas ❌
- `500` = Error del servidor ❌

---

## 📝 EJEMPLO DE CREDENCIALES

Si creaste un superusuario con:
```
Username: admin
Email: admin@example.com
Password: admin123
```

Para hacer login usa:
- **Usuario:** `admin` (NO `admin@example.com`)
- **Contraseña:** `admin123`

---

## 🎯 DESPUÉS DEL LOGIN EXITOSO

Una vez que inicies sesión correctamente:

1. ✅ Verás tu nombre en la parte superior
2. ✅ Aparecerá un menú lateral con las opciones administrativas
3. ✅ Podrás acceder a:
   - Gestión de Productos
   - Gestión de Categorías
   - Inventario
   - Ventas
   - Usuarios
   - Y más...

---

## 🆘 PROBLEMAS COMUNES

### Error: "No se pudo conectar con el servidor"
- ✅ Verifica que el backend esté corriendo en http://localhost:8000
- ✅ Verifica que no haya firewall bloqueando

### Error 401: "Usuario o contraseña incorrectos"
- ✅ Verifica que estés usando el **username** (no email)
- ✅ Verifica que la contraseña sea correcta
- ✅ Verifica que el usuario existe (usa el script de verificación)

### Error: "ModuleNotFoundError: No module named 'django'"
- ✅ Activa tu entorno virtual: `.\venv\Scripts\Activate.ps1`
- ✅ O instala dependencias: `pip install -r requirements.txt`

---

## 🔧 SCRIPTS ÚTILES

### Ver usuarios de Django
```powershell
cd boutique-main
python manage.py shell -c "from django.contrib.auth.models import User; [print(f'Username: {u.username}, Email: {u.email}') for u in User.objects.all()]"
```

### Crear usuario de prueba
```powershell
python manage.py shell
```
```python
from django.contrib.auth.models import User
User.objects.create_superuser('testadmin', 'test@admin.com', 'testpass123')
exit()
```

---

## ✨ RESUMEN

1. **Usa USERNAME, no email**
2. **Backend debe estar corriendo en puerto 8000**
3. **Frontend debe estar corriendo en puerto 5173**
4. **Revisa la consola del navegador para ver errores**
5. **Si todo falla, crea un nuevo superusuario**

---

¡Buena suerte! 🚀
