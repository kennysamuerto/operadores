#!/usr/bin/env python3
"""
Script para generar hash bcrypt y remember token
Compatible con Laravel/PHP
"""

import bcrypt
import secrets
import string
import sys

def generate_remember_token(length=60):
    """Genera un remember token aleatorio de 60 caracteres"""
    characters = string.ascii_letters + string.digits
    return ''.join(secrets.choice(characters) for _ in range(length))

def generate_bcrypt_hash(password):
    """Genera un hash bcrypt compatible con PHP/Laravel"""
    # Genera el hash con bcrypt (rounds=10 como en el ejemplo)
    salt = bcrypt.gensalt(rounds=10)
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def main():
    # Si se proporciona una contraseña como argumento, úsala
    if len(sys.argv) > 1:
        password = sys.argv[1]
    else:
        # Si no, genera una contraseña segura aleatoria
        characters = string.ascii_letters + string.digits
        password = ''.join(secrets.choice(characters) for _ in range(12))

    # Genera el hash bcrypt
    password_hash = generate_bcrypt_hash(password)

    # Genera el remember token
    remember_token = generate_remember_token(60)

    # Muestra los resultados
    print()
    print("=" * 70)
    print("          CREDENCIALES GENERADAS EXITOSAMENTE")
    print("=" * 70)
    print()
    print("📝 CONTRASEÑA (para iniciar sesión):")
    print(f"   {password}")
    print()
    print("🔐 PASSWORD HASH (columna 'password' en la base de datos):")
    print(f"   {password_hash}")
    print()
    print("🎫 REMEMBER TOKEN (columna 'remember_token' en la base de datos):")
    print(f"   {remember_token}")
    print()
    print("=" * 70)
    print()
    print("📋 SQL para actualizar tu usuario:")
    print()
    print(f"UPDATE users")
    print(f"SET password = '{password_hash}',")
    print(f"    remember_token = '{remember_token}'")
    print(f"WHERE id = TU_ID_AQUI;")
    print()
    print("O si usas email:")
    print()
    print(f"UPDATE users")
    print(f"SET password = '{password_hash}',")
    print(f"    remember_token = '{remember_token}'")
    print(f"WHERE email = 'tu_email@ejemplo.com';")
    print()
    print("=" * 70)
    print()
    print("✅ RESUMEN:")
    print(f"   • Usa la contraseña: {password}")
    print(f"   • Hash y token generados correctamente")
    print()

if __name__ == "__main__":
    main()
