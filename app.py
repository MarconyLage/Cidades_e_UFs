from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_bcrypt import Bcrypt
from config import Config, Database
from functools import wraps

app = Flask(__name__)
app.config.from_object(Config)
bcrypt = Bcrypt(app)

# Inicializa conexão com MongoDB
Database.initialize()


def login_required(f):
    """Decorator para proteger rotas que requerem autenticação"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'usuario' not in session:
            flash('Por favor, faça login para acessar esta página.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


@app.route('/')
def index():
    """Rota inicial - redireciona para login ou dashboard"""
    if 'usuario' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Rota de login"""
    if 'usuario' in session:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        usuario = request.form.get('usuario', '').strip()
        senha = request.form.get('senha', '')
        
        # Validação básica
        if not usuario or not senha:
            flash('Por favor, preencha todos os campos.', 'danger')
            return render_template('login.html')
        
        # Busca usuário no MongoDB
        users_collection = Database.get_collection('users')
        user = users_collection.find_one({'usuario': usuario})
        
        if user and bcrypt.check_password_hash(user['senha'], senha):
            # Login bem-sucedido
            session['usuario'] = usuario
            session['nome'] = user.get('nome', usuario)
            flash(f'Bem-vindo(a), {session["nome"]}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            # Credenciais inválidas
            flash('Usuário ou senha incorretos.', 'danger')
    
    return render_template('login.html')


@app.route('/dashboard')
@login_required
def dashboard():
    """Página principal após login"""
    return render_template('dashboard.html', usuario=session.get('nome', session.get('usuario')))


@app.route('/logout')
@login_required
def logout():
    """Rota de logout"""
    usuario = session.get('nome', 'Usuário')
    session.clear()
    flash(f'Até logo, {usuario}!', 'info')
    return redirect(url_for('login'))


@app.errorhandler(404)
def page_not_found(e):
    """Tratamento de erro 404"""
    return render_template('login.html'), 404


@app.errorhandler(500)
def internal_error(e):
    """Tratamento de erro 500"""
    flash('Ocorreu um erro interno. Por favor, tente novamente.', 'danger')
    return redirect(url_for('login'))


if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 Iniciando aplicação Flask...")
    print("="*50)
    print("\n📌 Acesse: http://127.0.0.1:5000")
    print("📌 Para sair: Ctrl+C\n")
    app.run(debug=True, host='0.0.0.0', port=5000)
