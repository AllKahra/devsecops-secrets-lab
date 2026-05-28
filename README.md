# DevSecOps Secrets Lab

Este projeto simula uma prática de gestão de secrets em pipeline DevSecOps.

## Objetivo

Demonstrar riscos de exposição de secrets em código, logs, arquivos versionados, Dockerfile e pipelines CI/CD, aplicando correções com boas práticas de segurança.

## Variáveis sensíveis simuladas

- DATABASE_USER
- DATABASE_PASSWORD
- API_TOKEN
- JWT_SECRET

## Boas práticas aplicadas

- Uso de variáveis de ambiente.
- Uso de GitHub Secrets.
- Proteção de arquivos sensíveis com .gitignore.
- Proteção do contexto Docker com .dockerignore.
- Dockerfile sem cópia de .env.
- Pipeline sem impressão de secrets em logs.
- Execução do container com secrets fornecidos em runtime.
