# Credenciales permitidas
MATRICULA1 = "12345678"
MATRICULA2 = "87654321"

PASSWORD_SISTEMA = "tacosdececina"

print("=== Sistema de Acceso Institucional ===")

# 3 intentos
for intento in range(1, 4):
    print(f"\nIntento {intento} de 3:")

    # Solicitar datos
    matricula = input("Ingrese su matrícula (8 dígitos): ")
    password = input("Ingrese su contraseña (mín. 6 caracteres): ")

    # Validación
    if (matricula == MATRICULA1 or matricula == MATRICULA2) and len(password) >= 6 and password == PASSWORD_SISTEMA:
        print("\n Acceso concedido")
        break

    # Bloqueo después de 3 intentos
    if intento == 3:
        print("\n Cuenta bloqueada")
    else:
        print("Credenciales incorrectas. Intente nuevamente.")