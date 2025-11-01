# 🚀 Início Rápido - Sistema de Login Flask + MongoDB

## ⚡ Passos para Executar

### 1️⃣ Instalar Dependências
```bash
pip install -r requirements.txt
```

### 2️⃣ Verificar MongoDB
```bash
# Verificar se está rodando
sudo systemctl status mongod

# Se não estiver, iniciar
sudo systemctl start mongod
```

### 3️⃣ Configurar Ambiente (Opcional)
```bash
# Copiar arquivo de exemplo
cp .env.example .env

# Editar se necessário (opcional para teste local)
nano .env
```

### 4️⃣ Criar Usuário de Teste
```bash
# Opção 1: Modo interativo
python3 create_user.py

# Opção 2: Comando direto
python3 create_user.py create admin senha123 "Administrador"
```

### 5️⃣ Executar Aplicação
```bash
python3 app.py
```

### 6️⃣ Acessar no Navegador
```
http://127.0.0.1:5000
```

**Login:** admin  
**Senha:** senha123

---

## 📋 Comandos Úteis

### Gerenciar Usuários
```bash
# Criar usuário
python3 create_user.py create usuario senha "Nome Completo"

# Listar todos os usuários
python3 create_user.py list

# Remover usuário
python3 create_user.py delete usuario
```

### Testar Conexão MongoDB
```bash
python3 -c "from config import Database; Database.initialize()"
```

---

## 🎯 Estrutura de Arquivos Criados

```
✓ app.py              - Aplicação Flask principal
✓ config.py           - Configuração e conexão MongoDB
✓ create_user.py      - Script para gerenciar usuários
✓ requirements.txt    - Dependências Python
✓ .env.example        - Template de configuração
✓ templates/          - Templates HTML
  ├── base.html       - Template base
  ├── login.html      - Página de login
  └── dashboard.html  - Área autenticada
✓ static/css/         - Estilos CSS
  └── style.css       - Estilos da aplicação
```

---

## ✅ Checklist de Verificação

- [ ] MongoDB instalado e rodando
- [ ] Dependências Python instaladas
- [ ] Usuário de teste criado
- [ ] Aplicação Flask iniciada
- [ ] Login realizado com sucesso

---

## 🐛 Problemas Comuns

### MongoDB não conecta
```bash
sudo systemctl restart mongod
```

### Porta 5000 ocupada
Edite `app.py` linha final e mude para outra porta:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Módulo não encontrado
```bash
pip install -r requirements.txt --force-reinstall
```

---

## 📚 Documentação Completa

Veja `README_FLASK.md` para documentação detalhada.
