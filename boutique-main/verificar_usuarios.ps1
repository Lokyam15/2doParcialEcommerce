# Script para verificar usuarios en Django

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "   VERIFICAR USUARIOS EN DJANGO" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Verificar si estamos en la carpeta correcta
if (-not (Test-Path "manage.py")) {
    Write-Host "ERROR: Este script debe ejecutarse desde la carpeta boutique-main" -ForegroundColor Red
    exit 1
}

Write-Host "Usuarios registrados en la base de datos:" -ForegroundColor Yellow
Write-Host ""

$pythonScript = @"
from django.contrib.auth.models import User
import sys

users = User.objects.all()

if not users.exists():
    print('❌ NO HAY USUARIOS REGISTRADOS')
    print('')
    print('Crea un usuario con: python manage.py createsuperuser')
    sys.exit(0)

print('=' * 70)
for user in users:
    print(f'ID: {user.id}')
    print(f'USERNAME: {user.username} ← USA ESTE PARA LOGIN')
    print(f'Email: {user.email}')
    print(f'Nombre: {user.first_name} {user.last_name}')
    print(f'Es Staff: {user.is_staff}')
    print(f'Es Superusuario: {user.is_superuser}')
    print('=' * 70)
    print('')
"@

$pythonScript | python manage.py shell

Write-Host ""
Write-Host "💡 IMPORTANTE: Para hacer login, usa el USERNAME, NO el email" -ForegroundColor Yellow
Write-Host ""
