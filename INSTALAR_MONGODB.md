# 🗄️ Guia de Instalação do MongoDB

## 📋 Índice
- [Ubuntu/Debian](#ubuntudebian)
- [Fedora/CentOS/RHEL](#fedoracentosrhel)
- [macOS](#macos)
- [Windows](#windows)
- [Docker](#docker-recomendado)
- [Verificação](#verificação)

---

## Ubuntu/Debian

### Método 1: Repositório Oficial (Recomendado)

```bash
# 1. Importar chave pública GPG
curl -fsSL https://www.mongodb.org/static/pgp/server-7.0.asc | \
   sudo gpg -o /usr/share/keyrings/mongodb-server-7.0.gpg \
   --dearmor

# 2. Criar arquivo de lista para MongoDB
echo "deb [ arch=amd64,arm64 signed-by=/usr/share/keyrings/mongodb-server-7.0.gpg ] https://repo.mongodb.org/apt/ubuntu jammy/mongodb-org/7.0 multiverse" | \
   sudo tee /etc/apt/sources.list.d/mongodb-org-7.0.list

# 3. Atualizar pacotes
sudo apt-get update

# 4. Instalar MongoDB
sudo apt-get install -y mongodb-org

# 5. Iniciar serviço
sudo systemctl start mongod

# 6. Habilitar inicialização automática
sudo systemctl enable mongod

# 7. Verificar status
sudo systemctl status mongod
```

### Método 2: Pacote do Sistema (Mais Simples)

```bash
# Instalar versão do repositório Ubuntu
sudo apt update
sudo apt install -y mongodb

# Iniciar serviço
sudo systemctl start mongodb
sudo systemctl enable mongodb
```

---

## Fedora/CentOS/RHEL

```bash
# 1. Criar arquivo de repositório
sudo tee /etc/yum.repos.d/mongodb-org-7.0.repo << EOF
[mongodb-org-7.0]
name=MongoDB Repository
baseurl=https://repo.mongodb.org/yum/redhat/\$releasever/mongodb-org/7.0/x86_64/
gpgcheck=1
enabled=1
gpgkey=https://www.mongodb.org/static/pgp/server-7.0.asc
EOF

# 2. Instalar MongoDB
sudo dnf install -y mongodb-org

# 3. Iniciar serviço
sudo systemctl start mongod
sudo systemctl enable mongod

# 4. Verificar status
sudo systemctl status mongod
```

---

## macOS

### Método 1: Homebrew (Recomendado)

```bash
# 1. Instalar Homebrew (se não tiver)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 2. Adicionar tap do MongoDB
brew tap mongodb/brew

# 3. Instalar MongoDB Community Edition
brew install mongodb-community@7.0

# 4. Iniciar serviço
brew services start mongodb-community@7.0

# 5. Verificar
brew services list | grep mongodb
```

### Método 2: Download Manual

```bash
# 1. Baixar do site oficial
# https://www.mongodb.com/try/download/community

# 2. Extrair e mover para /usr/local
sudo mv mongodb-macos-x86_64-7.0.x /usr/local/mongodb

# 3. Adicionar ao PATH
echo 'export PATH="/usr/local/mongodb/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc

# 4. Criar diretório de dados
sudo mkdir -p /usr/local/var/mongodb
sudo mkdir -p /usr/local/var/log/mongodb

# 5. Iniciar MongoDB
mongod --dbpath /usr/local/var/mongodb --logpath /usr/local/var/log/mongodb/mongo.log --fork
```

---

## Windows

### Método 1: Instalador MSI (Recomendado)

1. **Baixar Instalador**
   - Acesse: https://www.mongodb.com/try/download/community
   - Selecione: Windows / MSI
   - Baixe a versão mais recente

2. **Executar Instalador**
   - Execute o arquivo `.msi` baixado
   - Escolha "Complete" installation
   - Marque "Install MongoDB as a Service"
   - Marque "Install MongoDB Compass" (GUI opcional)

3. **Verificar Instalação**
   ```powershell
   # No PowerShell ou CMD
   mongod --version
   ```

### Método 2: Chocolatey

```powershell
# 1. Instalar Chocolatey (se não tiver)
Set-ExecutionPolicy Bypass -Scope Process -Force
[System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

# 2. Instalar MongoDB
choco install mongodb

# 3. Iniciar serviço
net start MongoDB
```

---

## Docker (Recomendado)

### Vantagens
- ✅ Instalação rápida e limpa
- ✅ Isolamento do sistema
- ✅ Fácil de remover
- ✅ Multiplataforma

### Instalação

```bash
# 1. Instalar Docker (se não tiver)
# Ubuntu/Debian
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# 2. Baixar e executar MongoDB
docker run -d \
  --name mongodb \
  -p 27017:27017 \
  -v mongodb_data:/data/db \
  mongo:7.0

# 3. Verificar se está rodando
docker ps | grep mongodb

# 4. Ver logs
docker logs mongodb

# 5. Parar MongoDB
docker stop mongodb

# 6. Iniciar MongoDB
docker start mongodb

# 7. Remover MongoDB (se necessário)
docker rm -f mongodb
docker volume rm mongodb_data
```

### Docker Compose (Ainda Melhor)

Crie arquivo `docker-compose.yml`:

```yaml
version: '3.8'

services:
  mongodb:
    image: mongo:7.0
    container_name: mongodb
    restart: always
    ports:
      - "27017:27017"
    volumes:
      - mongodb_data:/data/db
    environment:
      MONGO_INITDB_ROOT_USERNAME: admin
      MONGO_INITDB_ROOT_PASSWORD: senha123

volumes:
  mongodb_data:
```

Comandos:

```bash
# Iniciar
docker-compose up -d

# Parar
docker-compose down

# Ver logs
docker-compose logs -f
```

---

## Verificação

### Testar Conexão

```bash
# Método 1: MongoDB Shell
mongosh

# Método 2: Python
python3 -c "from pymongo import MongoClient; client = MongoClient('mongodb://localhost:27017/'); print('✓ Conectado:', client.server_info()['version'])"

# Método 3: Script do projeto
python3 test_connection.py
```

### Comandos Úteis

```bash
# Status do serviço
sudo systemctl status mongod

# Iniciar
sudo systemctl start mongod

# Parar
sudo systemctl stop mongod

# Reiniciar
sudo systemctl restart mongod

# Habilitar inicialização automática
sudo systemctl enable mongod

# Desabilitar inicialização automática
sudo systemctl disable mongod

# Ver logs
sudo journalctl -u mongod -f

# Verificar porta
sudo netstat -tulpn | grep 27017
# ou
sudo lsof -i :27017
```

---

## Configuração Básica

### Arquivo de Configuração

**Linux/macOS:** `/etc/mongod.conf`  
**Windows:** `C:\Program Files\MongoDB\Server\7.0\bin\mongod.cfg`

```yaml
# Exemplo de configuração
storage:
  dbPath: /var/lib/mongodb
  journal:
    enabled: true

systemLog:
  destination: file
  logAppend: true
  path: /var/log/mongodb/mongod.log

net:
  port: 27017
  bindIp: 127.0.0.1

processManagement:
  timeZoneInfo: /usr/share/zoneinfo
```

### Permitir Conexões Remotas (Opcional)

```bash
# Editar configuração
sudo nano /etc/mongod.conf

# Alterar bindIp
net:
  bindIp: 0.0.0.0  # ATENÇÃO: Use com cuidado!

# Reiniciar
sudo systemctl restart mongod
```

---

## Solução de Problemas

### MongoDB não inicia

```bash
# Verificar logs
sudo journalctl -u mongod -n 50

# Verificar permissões
sudo chown -R mongodb:mongodb /var/lib/mongodb
sudo chown mongodb:mongodb /tmp/mongodb-27017.sock

# Remover lock file
sudo rm /var/lib/mongodb/mongod.lock

# Reparar banco
sudo -u mongodb mongod --repair --dbpath /var/lib/mongodb
```

### Porta 27017 em uso

```bash
# Encontrar processo
sudo lsof -i :27017

# Matar processo
sudo kill -9 <PID>
```

### Erro de conexão

```bash
# Verificar se está rodando
sudo systemctl status mongod

# Verificar firewall
sudo ufw allow 27017

# Testar conexão local
mongosh --host 127.0.0.1 --port 27017
```

---

## Desinstalação

### Ubuntu/Debian

```bash
# Parar serviço
sudo systemctl stop mongod

# Remover pacotes
sudo apt-get purge mongodb-org*

# Remover dados e logs
sudo rm -r /var/log/mongodb
sudo rm -r /var/lib/mongodb
```

### macOS (Homebrew)

```bash
# Parar serviço
brew services stop mongodb-community@7.0

# Desinstalar
brew uninstall mongodb-community@7.0

# Remover dados
rm -rf /usr/local/var/mongodb
```

### Docker

```bash
# Remover container e dados
docker rm -f mongodb
docker volume rm mongodb_data
```

---

## Recursos Adicionais

- 📚 **Documentação Oficial:** https://docs.mongodb.com/manual/installation/
- 🎓 **MongoDB University:** https://university.mongodb.com/
- 💬 **Fórum da Comunidade:** https://www.mongodb.com/community/forums/
- 🐛 **Reportar Bugs:** https://jira.mongodb.org/

---

## Próximos Passos

Após instalar o MongoDB:

1. ✅ Verificar instalação: `mongosh`
2. ✅ Testar conexão Python: `python3 test_connection.py`
3. ✅ Criar usuário: `python3 create_user.py`
4. ✅ Iniciar aplicação: `python3 app.py`

---

**Nota:** Para ambientes de produção, considere configurar autenticação, SSL/TLS e backups automáticos.
