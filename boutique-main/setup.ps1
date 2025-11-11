# Script de configuración inicial para el backend

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "   CONFIGURACIÓN INICIAL DEL BACKEND" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Verificar si estamos en la carpeta correcta
if (-not (Test-Path "manage.py")) {
    Write-Host "ERROR: Este script debe ejecutarse desde la carpeta boutique-main" -ForegroundColor Red
    exit 1
}

Write-Host "1. Instalando dependencias..." -ForegroundColor Yellow
pip install -r requirements.txt

Write-Host ""
Write-Host "2. Aplicando migraciones..." -ForegroundColor Yellow
python manage.py migrate

Write-Host ""
Write-Host "3. ¿Deseas crear un superusuario? (S/N)" -ForegroundColor Yellow
$respuesta = Read-Host

if ($respuesta -eq "S" -or $respuesta -eq "s") {
    Write-Host "Creando superusuario..." -ForegroundColor Green
    python manage.py createsuperuser
}

Write-Host ""
Write-Host "4. ¿Deseas crear usuarios de prueba? (S/N)" -ForegroundColor Yellow
$respuesta = Read-Host

if ($respuesta -eq "S" -or $respuesta -eq "s") {
    Write-Host "Creando usuarios de prueba..." -ForegroundColor Green
    
    # Crear script temporal de Python
    $pythonScript = @"
from django.contrib.auth.models import User

# Crear vendedor
if not User.objects.filter(username='vendedor').exists():
    User.objects.create_user(
        username='vendedor',
        password='vendedor123',
        email='vendedor@boutique.com',
        is_staff=True,
        first_name='Juan',
        last_name='Pérez'
    )
    print('✓ Usuario vendedor creado')
else:
    print('✓ Usuario vendedor ya existe')

# Crear cliente
if not User.objects.filter(username='cliente').exists():
    User.objects.create_user(
        username='cliente',
        password='cliente123',
        email='cliente@boutique.com',
        first_name='María',
        last_name='García'
    )
    print('✓ Usuario cliente creado')
else:
    print('✓ Usuario cliente ya existe')
"@
    
    $pythonScript | python manage.py shell
}

Write-Host ""
Write-Host "================================================" -ForegroundColor Green
Write-Host "   ✓ CONFIGURACIÓN COMPLETADA" -ForegroundColor Green
Write-Host "================================================" -ForegroundColor Green
Write-Host ""
Write-Host "Para iniciar el servidor, ejecuta:" -ForegroundColor Cyan
Write-Host "  python manage.py runserver" -ForegroundColor Yellow
Write-Host ""
Write-Host "Credenciales de prueba creadas:" -ForegroundColor Cyan
Write-Host "  Vendedor: vendedor / vendedor123" -ForegroundColor Yellow
Write-Host "  Cliente:  cliente / cliente123" -ForegroundColor Yellow
Write-Host ""
