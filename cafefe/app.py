from flask import Flask, render_template, redirect, request
import requests
import psycopg2




def ligar_banco():
    banco=psycopg2.connect(
        host="localhost",
        dbname="cafe",
        user="postgres",
        password="senai",
        port="5432"
    )
    return banco

BASE_URL = "https://coffee.alexflipnote.dev/random.json"

app = Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html', Titulo ="API Imagens")
@app.route('/cadastro')
def cadastro():
    solicitacao = requests.get(BASE_URL)
    dados = solicitacao.json()
    print(dados)
    imagem = dados["file"]
    return render_template('cadastro.html', Titulo = "API Imagens - Cadastro", imagem = imagem)
@app.route('/galeria')
def galeria():
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute('''SELECT * FROM imagemcafe''')
    dados= cursor.fetchall()
    banco.close()
    return render_template('galeria.html', Titulo = "API Imagens - Galeria", imagens = dados)

@app.route('/criar', methods=['POST'])
def criar():
    descricao = request.form['descricao']
    url = request.form['url']
    banco=ligar_banco()
    cursor= banco.cursor()
    cursor.execute('''INSERT INTO imagemcafe
                    (descricao, url) VALUES (%s, %s)''',
                   (descricao, url))
    banco.commit()
    banco.close()
    return redirect('/galeria')

@app.route('/excluir/<int:id>')
def excluir(id):
    banco = ligar_banco()
    cursor = banco.cursor()
    cursor.execute('''DELETE FROM imagemcafe WHERE id=%s''', (id,))
    banco.commit()
    return redirect('/galeria')


if __name__ == '__main__':
    app.run()

