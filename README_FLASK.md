# 🔐 Sistema de Login Flask + MongoDB

Sistema completo de autenticação web desenvolvido com Flask e MongoDB, incluindo validação de usuários, hash de senhas com bcrypt e interface moderna e responsiva.

## 📋 Características

- ✅ Autenticação segura com Flask
- ✅ Validação de credenciais no MongoDB
- ✅ Hash de senhas com bcrypt
- ✅ Gerenciamento de sessões
- ✅ Interface moderna e responsiva
- ✅ Mensagens flash para feedback ao usuário
- ✅ Proteção de rotas com decorators
- ✅ Script utilitário para gerenciar usuários

## 🛠️ Tecnologias Utilizadas

- **Flask 3.0.0** - Framework web
- **PyMongo 4.6.0** - Driver MongoDB para Python
- **Flask-Bcrypt 1.0.1** - Criptografia de senhas
- **Python-dotenv 1.0.0** - Gerenciamento de variáveis de ambiente
- **MongoDB** - Banco de dados NoSQL

## 📁 Estrutura do Projeto

```
/vercel/sandbox/
├── app.py                      # Aplicação Flask principal
├── config.py                   # Configurações e conexão MongoDB
├── create_user.py              # Script para gerenciar usuários
├── requirements.txt            # Dependências Python
├── .env.example               # Template de variáveis de ambiente
├── templates/
│   ├── base.html              # Template base
│   ├── login.html             # Página de login
│   └── dashboard.html         # Página após autenticação
└── static/
    └── css/
        └── style.css          # Estilos CSS
```

## 🚀 Instalação e Configuração

### 1. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 2. Configurar MongoDB

Certifique-se de que o MongoDB está instalado e rodando:

```bash
# Verificar se MongoDB está rodando
sudo systemctl status mongod

# Iniciar MongoDB (se necessário)
sudo systemctl start mongod
```

### 3. Configurar Variáveis de Ambiente

Copie o arquivo `.env.example` para `.env` e ajuste as configurações:

```bash
cp .env.example .env
```

Edite o arquivo `.env`:

```env
MONGO_URI=mongodb://localhost:27017/
MONGO_DB_NAME=flask_auth_db
SECRET_KEY=sua_chave_secreta_super_segura_aqui
FLASK_ENV=development
```

### 4. Criar Usuário de Teste

Use o script `create_user.py` para criar usuários:

```bash
# Modo interativo
python create_user.py

# Modo comando direto
python create_user.py create admin senha123 "Administrador"

# Listar usuários
python create_user.py list

# Remover usuário
python create_user.py delete admin
```

## ▶️ Executar a Aplicação

```bash
python app.py
```

A aplicação estará disponível em: **http://127.0.0.1:5000**

## 🔑 Como Usar

1. **Criar um usuário** usando o script `create_user.py`
2. **Acessar** http://127.0.0.1:5000
3. **Fazer login** com as credenciais criadas
4. **Navegar** pela área autenticada (dashboard)
5. **Fazer logout** quando terminar

## 🎨 Funcionalidades da Interface

### Página de Login
- Formulário com validação
- Mensagens de erro/sucesso
- Design moderno e responsivo
- Ícones SVG integrados

### Dashboard (Área Logada)
- Informações do usuário
- Cards informativos
- Botão de logout
- Interface intuitiva

## 🔒 Segurança

- **Senhas criptografadas** com bcrypt
- **Sessões seguras** com Flask sessions
- **Validação de entrada** em todos os formulários
- **Proteção de rotas** com decorator `@login_required`
- **Secret key** configurável via variável de ambiente

## 📊 Estrutura do Banco de Dados

### Coleção: `users`

```json
{
  "_id": ObjectId("..."),
  "usuario": "admin",
  "senha": "$2b$12$...",  // Hash bcrypt
  "nome": "Administrador"
}
```

## 🧪 Testando a Aplicação

### Teste Manual

1. Criar usuário de teste:
```bash
python create_user.py create teste senha123 "Usuário Teste"
```

2. Iniciar aplicação:
```bash
python app.py
```

3. Acessar http://127.0.0.1:5000 e fazer login

### Verificar Conexão MongoDB

```python
python -c "from config import Database; Database.initialize()"
```

## 🐛 Solução de Problemas

### MongoDB não conecta
```bash
# Verificar status
sudo systemctl status mongod

# Reiniciar serviço
sudo systemctl restart mongod
```

### Erro de importação
```bash
# Reinstalar dependências
pip install -r requirements.txt --force-reinstall
```

### Porta 5000 em uso
Edite `app.py` e altere a porta:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

## 📝 Rotas da Aplicação

| Rota | Método | Descrição | Autenticação |
|------|--------|-----------|--------------|
| `/` | GET | Redireciona para login ou dashboard | Não |
| `/login` | GET, POST | Página de login | Não |
| `/dashboard` | GET | Área autenticada | Sim |
| `/logout` | GET | Encerra sessão | Sim |

## 🎯 Próximos Passos (Melhorias Sugeridas)

- [ ] Adicionar registro de novos usuários via web
- [ ] Implementar recuperação de senha
- [ ] Adicionar níveis de permissão (admin, user)
- [ ] Criar API REST para autenticação
- [ ] Implementar autenticação JWT
- [ ] Adicionar testes automatizados
- [ ] Implementar rate limiting
- [ ] Adicionar logs de auditoria

## 📄 Licença

Este projeto é de código aberto e está disponível para uso educacional.

## 👨‍💻 Autor

Desenvolvido como exemplo de sistema de autenticação Flask + MongoDB.

---

**Nota**: Este é um projeto educacional. Para ambientes de produção, considere adicionar mais camadas de segurança, como HTTPS, CSRF protection, rate limiting, e validações adicionais.
