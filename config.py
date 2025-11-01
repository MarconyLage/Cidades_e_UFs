import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Configurações da aplicação Flask"""
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
    MONGO_DB_NAME = os.getenv('MONGO_DB_NAME', 'flask_auth_db')


class Database:
    """Gerenciador de conexão com MongoDB"""
    client = None
    db = None
    
    @staticmethod
    def initialize():
        """Inicializa a conexão com o MongoDB"""
        try:
            Database.client = MongoClient(Config.MONGO_URI)
            Database.db = Database.client[Config.MONGO_DB_NAME]
            # Testa a conexão
            Database.client.server_info()
            print(f"✓ Conectado ao MongoDB: {Config.MONGO_DB_NAME}")
            return True
        except Exception as e:
            print(f"✗ Erro ao conectar ao MongoDB: {e}")
            return False
    
    @staticmethod
    def get_collection(collection_name):
        """Retorna uma coleção do banco de dados"""
        if Database.db is None:
            Database.initialize()
        return Database.db[collection_name]
