#!/usr/bin/env python3
"""
Script para generar hash bcrypt y remember token
Compatible con Laravel/PHP
"""

import bcrypt
import secrets
import string

def generate_remember_token(length=60):
    """Genera un remember token aleatorio de 60 caracteres"""
    characters = string.ascii_letters + string.digits
    return ''.join(secrets.choice(characters) for _ in range(length))

def generate_bcrypt_hash(password):
    """Genera un hash bcrypt compatible con PHP/Laravel"""
    # Genera el hash con bcrypt
    salt = bcrypt.gensalt(rounds=10)
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)

    # Convierte el hash a formato compatible con PHP ($2y$ en lugar de $2b$)
    hashed_str = hashed.decode('utf-8')
    # bcrypt en Python usa $2b$, pero PHP usa $2y$, son compatibles
    # Dejamos $2b$ porque es compatible con PHP

    return hashed_str

def main():
    print("=" * 60)
    print("GENERADOR DE CONTRASEÑA BCRYPT Y REMEMBER TOKEN")
    print("=" * 60)
    print()

    # Opción 1: Generar contraseña aleatoria
    print("Opción 1: Generar contraseña aleatoria segura")
    print("Opción 2: Usar tu propia contraseña")
    print()

    choice = input("Elige una opción (1 o 2): ").strip()

    if choice == "1":
        # Genera contraseña aleatoria segura de 12 caracteres
        characters = string.ascii_letters + string.digits + "!@#$%^&*"
        password = ''.join(secrets.choice(characters) for _ in range(12))
        print(f"\n✓ Contraseña generada aleatoriamente")
    else:
        password = input("\nIngresa la contraseña que deseas usar: ").strip()
        if not password:
            print("Error: La contraseña no puede estar vacía")
            return

    # Genera el hash bcrypt
    password_hash = generate_bcrypt_hash(password)

    # Genera el remember token
    remember_token = generate_remember_token(60)

    # Muestra los resultados
    print("\n" + "=" * 60)
    print("RESULTADOS")
    print("=" * 60)
    print()
    print("1. CONTRASEÑA (guarda esto en un lugar seguro):")
    print(f"   {password}")
    print()
    print("2. PASSWORD HASH (para la columna 'password' en la BD):")
    print(f"   {password_hash}")
    print()
    print("3. REMEMBER TOKEN (para la columna 'remember_token' en la BD):")
    print(f"   {remember_token}")
    print()
    print("=" * 60)
    print()
    print("Ejemplo de SQL UPDATE:")
    print(f"""
UPDATE users
SET password = '{password_hash}',
    remember_token = '{remember_token}'
WHERE id = TU_ID_DE_USUARIO;
""")
    print("=" * 60)
    print()
    print("✓ Contraseña para acceder: " + password)
    print()

if __name__ == "__main__":
    main()
