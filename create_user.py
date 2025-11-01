#!/usr/bin/env python3
"""
Script para criar usuários no banco de dados MongoDB
"""
from flask_bcrypt import Bcrypt
from config import Database
import sys

bcrypt = Bcrypt()


def create_user(usuario, senha, nome=None):
    """
    Cria um novo usuário no banco de dados
    
    Args:
        usuario (str): Nome de usuário (login)
        senha (str): Senha em texto plano (será criptografada)
        nome (str): Nome completo do usuário (opcional)
    """
    try:
        # Inicializa conexão
        if not Database.initialize():
            print("❌ Erro: Não foi possível conectar ao MongoDB")
            return False
        
        users_collection = Database.get_collection('users')
        
        # Verifica se usuário já existe
        if users_collection.find_one({'usuario': usuario}):
            print(f"⚠️  Usuário '{usuario}' já existe no banco de dados")
            return False
        
        # Criptografa a senha
        senha_hash = bcrypt.generate_password_hash(senha).decode('utf-8')
        
        # Cria documento do usuário
        user_data = {
            'usuario': usuario,
            'senha': senha_hash,
            'nome': nome or usuario
        }
        
        # Insere no banco
        result = users_collection.insert_one(user_data)
        
        if result.inserted_id:
            print(f"✅ Usuário '{usuario}' criado com sucesso!")
            print(f"   Nome: {user_data['nome']}")
            print(f"   ID: {result.inserted_id}")
            return True
        else:
            print("❌ Erro ao criar usuário")
            return False
            
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False


def list_users():
    """Lista todos os usuários cadastrados"""
    try:
        if not Database.initialize():
            print("❌ Erro: Não foi possível conectar ao MongoDB")
            return
        
        users_collection = Database.get_collection('users')
        users = list(users_collection.find({}, {'senha': 0}))
        
        if not users:
            print("📋 Nenhum usuário cadastrado")
            return
        
        print(f"\n📋 Usuários cadastrados ({len(users)}):")
        print("-" * 60)
        for user in users:
            print(f"  • Usuário: {user['usuario']}")
            print(f"    Nome: {user.get('nome', 'N/A')}")
            print(f"    ID: {user['_id']}")
            print("-" * 60)
            
    except Exception as e:
        print(f"❌ Erro: {e}")


def delete_user(usuario):
    """Remove um usuário do banco de dados"""
    try:
        if not Database.initialize():
            print("❌ Erro: Não foi possível conectar ao MongoDB")
            return False
        
        users_collection = Database.get_collection('users')
        result = users_collection.delete_one({'usuario': usuario})
        
        if result.deleted_count > 0:
            print(f"✅ Usuário '{usuario}' removido com sucesso!")
            return True
        else:
            print(f"⚠️  Usuário '{usuario}' não encontrado")
            return False
            
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False


def main():
    """Função principal com menu interativo"""
    print("\n" + "="*60)
    print("🔐 GERENCIADOR DE USUÁRIOS - Flask + MongoDB")
    print("="*60)
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == 'list':
            list_users()
        elif command == 'delete' and len(sys.argv) > 2:
            delete_user(sys.argv[2])
        elif command == 'create' and len(sys.argv) > 3:
            usuario = sys.argv[2]
            senha = sys.argv[3]
            nome = sys.argv[4] if len(sys.argv) > 4 else None
            create_user(usuario, senha, nome)
        else:
            print("\n📖 Uso:")
            print("  python create_user.py create <usuario> <senha> [nome]")
            print("  python create_user.py list")
            print("  python create_user.py delete <usuario>")
    else:
        # Modo interativo
        print("\n1️⃣  Criar novo usuário")
        print("2️⃣  Listar usuários")
        print("3️⃣  Remover usuário")
        print("0️⃣  Sair")
        
        opcao = input("\nEscolha uma opção: ").strip()
        
        if opcao == '1':
            print("\n➕ CRIAR NOVO USUÁRIO")
            usuario = input("Usuário (login): ").strip()
            senha = input("Senha: ").strip()
            nome = input("Nome completo (opcional): ").strip()
            
            if usuario and senha:
                create_user(usuario, senha, nome if nome else None)
            else:
                print("❌ Usuário e senha são obrigatórios")
                
        elif opcao == '2':
            list_users()
            
        elif opcao == '3':
            print("\n➖ REMOVER USUÁRIO")
            usuario = input("Usuário a remover: ").strip()
            if usuario:
                delete_user(usuario)
            else:
                print("❌ Nome de usuário é obrigatório")
                
        elif opcao == '0':
            print("\n👋 Até logo!")
        else:
            print("❌ Opção inválida")
    
    print()


if __name__ == '__main__':
    main()
