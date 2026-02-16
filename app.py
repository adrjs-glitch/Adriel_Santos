from flask import Flask, render_template
from flask import request
import sqlite3

app= Flask(__name__)

def ativar_banco():
    conexao =sqlite3.connect('meubanco.db')
    conexao.row_factory =sqlite3.Row
    conexao.execute('CREATE TABLE IF NOT EXISTS usuarios(id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, email TEXT, idade INTEGER, sexo TEXT, data_cadastro DATETIME DEFAULT CURRENT_TIMESTAMP)')
    conexao.commit()
    return conexao

@app.route('/')
def index():
    db= ativar_banco()
    usuarios = db.execute('SELECT * FROM usuarios').fetchall()
    db.close()
    return render_template('index.html', lista=usuarios)

@app.route('/salvar', methods=['POST'])
def salvar():
    nome= request.form.get('nome_usuario')
    email= request.form.get('email_usuario')
    idade= request.form.get('idade_usuario')
    sexo= request.form.get('sexo_usuario')

    db= ativar_banco()
    db.execute('INSERT INTO usuarios(nome, email, idade, sexo) VALUES(?,?,?,?)', (nome, email, idade, sexo))
    db.commit()
    db.close()
    return "Dados salvos com sucesso! <a href='/'>Voltar</a>"

@app.route ('/perfil/<int:id>')
def perfil(id):
    db = ativar_banco()
    usuario = db.execute('SELECT *FROM usuarios WHERE id = ?', (id,)).fetchone()
    db.close()
    return f'''<h1>Perfil de {usuario['nome']}</h1>
    <p>Email: {usuario['email']}</p>
    <p>Idade: {usuario['idade']}</p>
    <p>Sexo: {usuario['sexo']}</p>
    <a href="/">Voltar</a><p>Cadastro em:{usuario['data_cadastro']}</p>'''
    

if __name__ == '__main__':
    app.run(debug=True)