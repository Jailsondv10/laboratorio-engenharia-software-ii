from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
import os

# Inicializa o aplicativo Flask
app = Flask(__name__)

# Configura a URL de conexão com o banco de dados
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todolist.db'
app.config['SECRET_KEY'] = 'chave_super_secreta'

# Inicializa o banco de dados com SQLAlchemy
db = SQLAlchemy(app)

# Modelo da Tarefa
class Tarefa(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    concluida = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f'<Tarefa {self.id}: {self.titulo}>'

# Rota principal
@app.route('/')
def index():
    tarefas = Tarefa.query.all()  # Pega todas as tarefas do banco
    return render_template('index.html', tarefas=tarefas)

# Rota para adicionar tarefa
@app.route('/adicionar', methods=['POST'])
def adicionar():
    titulo = request.form.get('titulo')  # Pega o título da tarefa do formulário

    if not titulo:
        flash('O título não pode ser vazio')  # Exibe mensagem de erro se não for fornecido
        return redirect(url_for('index'))

    # Cria uma nova tarefa no banco
    nova = Tarefa(titulo=titulo)
    db.session.add(nova)
    db.session.commit()  # Salva no banco
    return redirect(url_for('index'))

# Rota para alternar o status de conclusão da tarefa
@app.route('/alternar/<int:id>', methods=['POST'])
def alternar(id):
    tarefa = Tarefa.query.get_or_404(id)  # Encontra a tarefa ou retorna erro 404
    tarefa.concluida = not tarefa.concluida  # Alterna o status de concluída
    db.session.commit()  # Salva no banco
    return redirect(url_for('index'))

# Rota para deletar uma tarefa
@app.route('/deletar/<int:id>', methods=['POST'])
def deletar(id):
    tarefa = Tarefa.query.get_or_404(id)  # Encontra a tarefa ou retorna erro 404
    db.session.delete(tarefa)  # Deleta a tarefa
    db.session.commit()  # Salva no banco
    return redirect(url_for('index'))

# Criação do banco de dados (executa apenas uma vez)
if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Cria as tabelas do banco de dados
    app.run(debug=True)  # Inicia o servidor Flask
