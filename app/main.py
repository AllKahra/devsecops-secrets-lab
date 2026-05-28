import os
import sys

DATABASE_USER = os.getenv("DATABASE_USER")
DATABASE_PASSWORD = os.getenv("DATABASE_PASSWORD")
API_TOKEN = os.getenv("API_TOKEN")
JWT_SECRET = os.getenv("JWT_SECRET")

print("Iniciando aplicação segura...")

if not DATABASE_USER:
    print("DATABASE_USER não configurado.")
    sys.exit(1)

if not DATABASE_PASSWORD:
    print("DATABASE_PASSWORD não configurado.")
    sys.exit(1)

if not API_TOKEN:
    print("API_TOKEN não configurado.")
    sys.exit(1)

if not JWT_SECRET:
    print("JWT_SECRET não configurado.")
    sys.exit(1)

print("DATABASE_USER carregado com sucesso.")
print("DATABASE_PASSWORD carregado com sucesso: ***")
print("API_TOKEN carregado com sucesso: ***")
print("JWT_SECRET carregado com sucesso: ***")
print("Aplicação executada sem expor secrets.")
