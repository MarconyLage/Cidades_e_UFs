#!/usr/bin/env python3
"""
Script de teste para verificar a configuração do sistema
"""
import sys

def test_imports():
    """Testa se todas as dependências estão instaladas"""
    print("🔍 Testando importações...")
    try:
        import flask
        print(f"  ✓ Flask {flask.__version__}")
    except ImportError:
        print("  ✗ Flask não instalado")
        return False
    
    try:
        import pymongo
        print(f"  ✓ PyMongo {pymongo.__version__}")
    except ImportError:
        print("  ✗ PyMongo não instalado")
        return False
    
    try:
        import flask_bcrypt
        print("  ✓ Flask-Bcrypt instalado")
    except ImportError:
        print("  ✗ Flask-Bcrypt não instalado")
        return False
    
    try:
        import dotenv
        print("  ✓ Python-dotenv instalado")
    except ImportError:
        print("  ✗ Python-dotenv não instalado")
        return False
    
    return True


def test_mongodb():
    """Testa conexão com MongoDB"""
    print("\n🔍 Testando conexão MongoDB...")
    try:
        from config import Database
        if Database.initialize():
            print("  ✓ Conexão com MongoDB estabelecida")
            
            # Testa operação básica
            test_collection = Database.get_collection('test')
            test_collection.insert_one({'test': True})
            test_collection.delete_one({'test': True})
            print("  ✓ Operações básicas funcionando")
            return True
        else:
            print("  ✗ Falha ao conectar com MongoDB")
            return False
    except Exception as e:
        print(f"  ✗ Erro: {e}")
        return False


def test_files():
    """Verifica se todos os arquivos necessários existem"""
    print("\n🔍 Verificando arquivos...")
    import os
    
    files = [
        'app.py',
        'config.py',
        'create_user.py',
        'requirements.txt',
        'templates/base.html',
        'templates/login.html',
        'templates/dashboard.html',
        'static/css/style.css'
    ]
    
    all_exist = True
    for file in files:
        if os.path.exists(file):
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} não encontrado")
            all_exist = False
    
    return all_exist


def test_bcrypt():
    """Testa funcionalidade do bcrypt"""
    print("\n🔍 Testando criptografia bcrypt...")
    try:
        from flask_bcrypt import Bcrypt
        bcrypt = Bcrypt()
        
        senha = "teste123"
        hash_senha = bcrypt.generate_password_hash(senha).decode('utf-8')
        
        if bcrypt.check_password_hash(hash_senha, senha):
            print("  ✓ Hash e verificação funcionando")
            return True
        else:
            print("  ✗ Verificação de hash falhou")
            return False
    except Exception as e:
        print(f"  ✗ Erro: {e}")
        return False


def main():
    """Executa todos os testes"""
    print("\n" + "="*60)
    print("🧪 TESTE DE CONFIGURAÇÃO - Sistema Flask + MongoDB")
    print("="*60 + "\n")
    
    results = {
        'Importações': test_imports(),
        'Arquivos': test_files(),
        'Bcrypt': test_bcrypt(),
        'MongoDB': test_mongodb()
    }
    
    print("\n" + "="*60)
    print("📊 RESUMO DOS TESTES")
    print("="*60)
    
    for test_name, result in results.items():
        status = "✅ PASSOU" if result else "❌ FALHOU"
        print(f"  {test_name}: {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "="*60)
    if all_passed:
        print("🎉 TODOS OS TESTES PASSARAM!")
        print("✓ Sistema pronto para uso")
        print("\n💡 Próximos passos:")
        print("   1. Criar usuário: python3 create_user.py")
        print("   2. Iniciar app: python3 app.py")
        print("   3. Acessar: http://127.0.0.1:5000")
    else:
        print("⚠️  ALGUNS TESTES FALHARAM")
        print("✗ Verifique os erros acima e corrija antes de continuar")
        print("\n💡 Dicas:")
        print("   - Instale dependências: pip install -r requirements.txt")
        print("   - Inicie MongoDB: sudo systemctl start mongod")
    print("="*60 + "\n")
    
    return 0 if all_passed else 1


if __name__ == '__main__':
    sys.exit(main())
