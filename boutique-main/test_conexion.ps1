# Script para probar la conexión con el backend

Write-Host "================================================" -ForegroundColor Cyan
Write-Host "   PROBAR CONEXIÓN CON BACKEND" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "1. Probando si el backend está corriendo..." -ForegroundColor Yellow

try {
    $response = Invoke-WebRequest -Uri "http://localhost:8000/api/docs/" -Method GET -TimeoutSec 5
    Write-Host "✅ Backend está corriendo correctamente" -ForegroundColor Green
} catch {
    Write-Host "❌ Backend NO está corriendo o no responde" -ForegroundColor Red
    Write-Host "   Inicia el backend con: python manage.py runserver" -ForegroundColor Yellow
    exit 1
}

Write-Host ""
Write-Host "2. Probando endpoint de login..." -ForegroundColor Yellow
Write-Host ""

Write-Host "Ingrese las credenciales para probar:" -ForegroundColor Cyan
$username = Read-Host "Username"
$password = Read-Host "Password" -AsSecureString
$passwordPlain = [Runtime.InteropServices.Marshal]::PtrToStringAuto(
    [Runtime.InteropServices.Marshal]::SecureStringToBSTR($password)
)

Write-Host ""
Write-Host "Probando login..." -ForegroundColor Yellow

$body = @{
    username = $username
    password = $passwordPlain
} | ConvertTo-Json

try {
    $response = Invoke-RestMethod -Uri "http://localhost:8000/api/v1/auth/login/" `
        -Method POST `
        -Body $body `
        -ContentType "application/json"
    
    Write-Host "✅ LOGIN EXITOSO!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Access Token recibido:" -ForegroundColor Cyan
    Write-Host $response.access -ForegroundColor Gray
    Write-Host ""
    Write-Host "Refresh Token recibido:" -ForegroundColor Cyan
    Write-Host $response.refresh -ForegroundColor Gray
    Write-Host ""
    
    # Probar user-info
    Write-Host "3. Probando endpoint user-info..." -ForegroundColor Yellow
    
    $headers = @{
        "Authorization" = "Bearer $($response.access)"
    }
    
    $userInfo = Invoke-RestMethod -Uri "http://localhost:8000/api/v1/auth/user-info/" `
        -Method GET `
        -Headers $headers
    
    Write-Host "✅ Información del usuario:" -ForegroundColor Green
    Write-Host "Username: $($userInfo.username)" -ForegroundColor Cyan
    Write-Host "Email: $($userInfo.email)" -ForegroundColor Cyan
    Write-Host "Rol: $($userInfo.role)" -ForegroundColor Cyan
    Write-Host "Es Admin: $($userInfo.is_superuser)" -ForegroundColor Cyan
    
} catch {
    Write-Host "❌ ERROR EN LOGIN" -ForegroundColor Red
    Write-Host ""
    Write-Host "Detalles del error:" -ForegroundColor Yellow
    Write-Host $_.Exception.Message -ForegroundColor Red
    
    if ($_.Exception.Response) {
        $statusCode = $_.Exception.Response.StatusCode.value__
        Write-Host "Código HTTP: $statusCode" -ForegroundColor Red
        
        if ($statusCode -eq 401) {
            Write-Host ""
            Write-Host "💡 Usuario o contraseña incorrectos" -ForegroundColor Yellow
            Write-Host "   Verifica tus credenciales con: .\verificar_usuarios.ps1" -ForegroundColor Yellow
        }
    }
}

Write-Host ""
Write-Host "================================================" -ForegroundColor Cyan
