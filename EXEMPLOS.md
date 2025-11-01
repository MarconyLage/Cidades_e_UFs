# 📚 Exemplos de Uso - Sistema Flask + MongoDB

## 🎯 Cenários Práticos

### 1. Primeiro Uso - Setup Completo

```bash
# 1. Instalar dependências
pip install -r requirements.txt

# 2. Verificar instalação
python3 test_connection.py

# 3. Criar primeiro usuário
python3 create_user.py create admin senha123 "Administrador"

# 4. Iniciar aplicação
python3 app.py
```

### 2. Gerenciamento de Usuários

#### Criar Usuário (Modo Interativo)
```bash
python3 create_user.py

# Seguir prompts:
# Escolha: 1
# Usuário: joao
# Senha: minhasenha
# Nome: João Silva
```

#### Criar Usuário (Linha de Comando)
```bash
# Sintaxe: python3 create_user.py create <usuario> <senha> [nome]
python3 create_user.py create maria senha456 "Maria Santos"
python3 create_user.py create pedro abc123 "Pedro Oliveira"
python3 create_user.py create admin admin123
```

#### Listar Todos os Usuários
```bash
python3 create_user.py list

# Saída esperada:
# 📋 Usuários cadastrados (3):
# ------------------------------------------------------------
#   • Usuário: admin
#     Nome: Administrador
#     ID: 507f1f77bcf86cd799439011
# ------------------------------------------------------------
```

#### Remover Usuário
```bash
# Modo interativo
python3 create_user.py
# Escolha: 3
# Usuário: maria

# Ou direto
python3 create_user.py delete maria
```

### 3. Testando a Aplicação

#### Teste Automatizado
```bash
# Executa todos os testes de configuração
python3 test_connection.py
```

#### Teste Manual no Navegador
```bash
# 1. Iniciar aplicação
python3 app.py

# 2. Abrir navegador em: http://127.0.0.1:5000

# 3. Fazer login com credenciais criadas
#    Usuário: admin
#    Senha: senha123

# 4. Verificar dashboard

# 5. Fazer logout
```

### 4. Verificação de Conexão MongoDB

#### Teste Rápido
```bash
python3 -c "from config import Database; Database.initialize()"

# Saída esperada:
# ✓ Conectado ao MongoDB: flask_auth_db
```

#### Verificar Status do MongoDB
```bash
# Linux/Mac
sudo systemctl status mongod

# Iniciar se necessário
sudo systemctl start mongod

# Habilitar inicialização automática
sudo systemctl enable mongod
```

### 5. Consultas Diretas no MongoDB

#### Via Python
```python
from config import Database

# Inicializar
Database.initialize()

# Obter coleção de usuários
users = Database.get_collection('users')

# Listar todos os usuários
for user in users.find():
    print(f"Usuário: {user['usuario']}, Nome: {user['nome']}")

# Buscar usuário específico
user = users.find_one({'usuario': 'admin'})
print(user)

# Contar usuários
total = users.count_documents({})
print(f"Total de usuários: {total}")
```

#### Via MongoDB Shell
```bash
# Conectar ao MongoDB
mongosh

# Usar banco de dados
use flask_auth_db

# Listar usuários
db.users.find().pretty()

# Contar usuários
db.users.countDocuments()

# Buscar usuário específico
db.users.findOne({usuario: "admin"})

# Remover usuário
db.users.deleteOne({usuario: "teste"})
```

### 6. Configuração Personalizada

#### Criar arquivo .env
```bash
cp .env.example .env
nano .env
```

#### Exemplo de .env para MongoDB Remoto
```env
# MongoDB Atlas (Cloud)
MONGO_URI=mongodb+srv://usuario:senha@cluster.mongodb.net/
MONGO_DB_NAME=producao_db

# Chave secreta (gerar nova)
SECRET_KEY=sua_chave_super_secreta_aqui_123456

# Ambiente
FLASK_ENV=production
```

#### Gerar Secret Key Segura
```python
python3 -c "import secrets; print(secrets.token_hex(32))"
```

### 7. Desenvolvimento e Debug

#### Modo Debug Ativado
```python
# Em app.py (já está configurado)
app.run(debug=True, host='0.0.0.0', port=5000)
```

#### Mudar Porta
```python
# Se porta 5000 estiver ocupada
app.run(debug=True, host='0.0.0.0', port=8080)
```

#### Ver Logs Detalhados
```bash
# Executar com output verbose
python3 app.py 2>&1 | tee app.log
```

### 8. Integração com Código Python

#### Exemplo: Verificar Login Programaticamente
```python
from flask_bcrypt import Bcrypt
from config import Database

bcrypt = Bcrypt()
Database.initialize()

def verificar_login(usuario, senha):
    users_collection = Database.get_collection('users')
    user = users_collection.find_one({'usuario': usuario})
    
    if user and bcrypt.check_password_hash(user['senha'], senha):
        return True, f"Login bem-sucedido: {user['nome']}"
    return False, "Credenciais inválidas"

# Testar
sucesso, mensagem = verificar_login('admin', 'senha123')
print(mensagem)
```

#### Exemplo: Criar Usuário Programaticamente
```python
from flask_bcrypt import Bcrypt
from config import Database

bcrypt = Bcrypt()
Database.initialize()

def criar_usuario_rapido(usuario, senha, nome):
    users_collection = Database.get_collection('users')
    
    if users_collection.find_one({'usuario': usuario}):
        return False, "Usuário já existe"
    
    senha_hash = bcrypt.generate_password_hash(senha).decode('utf-8')
    
    user_data = {
        'usuario': usuario,
        'senha': senha_hash,
        'nome': nome
    }
    
    result = users_collection.insert_one(user_data)
    return True, f"Usuário criado: {result.inserted_id}"

# Testar
sucesso, mensagem = criar_usuario_rapido('teste', '123', 'Teste User')
print(mensagem)
```

### 9. Troubleshooting

#### Erro: ModuleNotFoundError
```bash
# Reinstalar dependências
pip install -r requirements.txt --force-reinstall

# Ou instalar individualmente
pip install Flask pymongo Flask-Bcrypt python-dotenv
```

#### Erro: MongoDB Connection Failed
```bash
# Verificar se MongoDB está rodando
sudo systemctl status mongod

# Reiniciar MongoDB
sudo systemctl restart mongod

# Ver logs do MongoDB
sudo journalctl -u mongod -f
```

#### Erro: Port Already in Use
```bash
# Encontrar processo usando porta 5000
sudo lsof -i :5000

# Matar processo
sudo kill -9 <PID>

# Ou usar outra porta no app.py
```

### 10. Backup e Restauração

#### Backup do Banco de Dados
```bash
# Backup completo
mongodump --db flask_auth_db --out ./backup

# Backup apenas usuários
mongodump --db flask_auth_db --collection users --out ./backup
```

#### Restaurar Banco de Dados
```bash
# Restaurar completo
mongorestore --db flask_auth_db ./backup/flask_auth_db

# Restaurar apenas usuários
mongorestore --db flask_auth_db --collection users ./backup/flask_auth_db/users.bson
```

---

## 🎓 Dicas Avançadas

### Adicionar Campo Extra ao Usuário
```python
# Em create_user.py, modificar user_data:
user_data = {
    'usuario': usuario,
    'senha': senha_hash,
    'nome': nome or usuario,
    'email': 'usuario@email.com',  # Novo campo
    'ativo': True,                  # Novo campo
    'data_criacao': datetime.now()  # Novo campo
}
```

### Implementar Níveis de Acesso
```python
# Adicionar campo 'role' ao criar usuário
user_data = {
    'usuario': usuario,
    'senha': senha_hash,
    'nome': nome,
    'role': 'admin'  # ou 'user', 'moderator', etc.
}

# No app.py, criar decorator para verificar role
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get('role') != 'admin':
            flash('Acesso negado', 'danger')
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    return decorated_function
```

---

## 📞 Comandos de Referência Rápida

```bash
# Setup inicial
pip install -r requirements.txt
python3 test_connection.py
python3 create_user.py create admin senha123 "Admin"
python3 app.py

# Gerenciar usuários
python3 create_user.py list
python3 create_user.py create <user> <pass> [name]
python3 create_user.py delete <user>

# MongoDB
sudo systemctl start mongod
sudo systemctl status mongod
mongosh

# Testes
python3 test_connection.py
curl http://127.0.0.1:5000
```

---

**Nota**: Estes exemplos são para ambiente de desenvolvimento. Para produção, adicione mais segurança e validações.
