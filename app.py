
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Modelo de usuário para cadastro
class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha = db.Column(db.String(60), nullable=False)

# Lista de produtos e imagens exemplo
produtos = {
    'Camiseta': [
        {'img': 'camiseta.jpg.jpeg', 'preco': 'R$ 38,70'},
        {'img': 'camiseta2.jpeg', 'preco': 'R$ 38,70'},
        {'img': 'camiseta3.jpeg', 'preco': 'R$ 38,70'},
        {'img': 'camiseta4.jpeg', 'preco': 'R$ 38,70'},
        {'img': 'camiseta5.jpeg', 'preco': 'aguardando'}
    ],
    'Jaleco': [
        {'img': 'jaleco1.jpeg', 'preco': 'R$ 76,70'},
        {'img': 'jaleco2.jpeg', 'preco': 'R$ 76,70'},
        {'img': 'jaleco3.jpeg', 'preco': 'R$ 76,70'},
        {'img': 'jaleco4.jpeg', 'preco': 'R$ 76,70'},
        {'img': 'jaleco5.jpg', 'preco': 'aguardando'}
    ],
    'Colete': [
        {'img': 'colete.jpg.jpeg', 'preco': 'R$ 109,70'},
        {'img': 'colete2.jpeg', 'preco': 'R$ 109,70'},
        {'img': 'colete3.jpeg', 'preco': 'R$ 109,70'},
        {'img': 'colete4.jpeg', 'preco': 'R$ 109,70'},
        {'img': 'colete5.jpeg', 'preco': 'aguardando'}
    ],
    'Calça': [
        {'img': 'calca1.jpeg', 'preco': 'R$ 69,70'},
        {'img': 'calca2.jpeg', 'preco': 'R$ 69,70'},
        {'img': 'calca3.jpeg', 'preco': 'R$ 69,70'},
        {'img': 'calca4.jpeg', 'preco': 'R$ 69,70'},
        {'img': 'calca5.jpeg', 'preco': 'aguardando'}
    ],
    'Camisa': [
        {'img': 'camisa1.jpeg', 'preco': 'R$ 55,70'},
        {'img': 'camisa2.jpeg', 'preco': 'R$ 55,70'},
        {'img': 'camisa3.jpeg', 'preco': 'R$ 55,70'},
        {'img': 'camisa4.jpeg', 'preco': 'R$ 55,70'},
        {'img': 'camisa5.jpeg', 'preco': 'R$ 55,70'},
        {'img': 'camisa6.jpeg', 'preco': 'R$ 55,70'},
        {'img': 'camisa7.jpeg', 'preco': 'aguardando'}
    ],
    'College': [
        {'img': 'college.jpg.jpeg', 'preco': 'R$ 188,70'},
        {'img': 'college2.jpeg', 'preco': 'R$ 188,70'},
        {'img': 'college3.jpeg', 'preco': 'R$ 188,70'},
        {'img': 'college4.jpg', 'preco': 'aguardando'},
        {'img': 'college5.jpg', 'preco': 'aguardando'}
    ],
    'Moleton': [
        {'img': 'moletom.jpg.jpeg', 'preco': 'R$ 119,70'},
        {'img': 'moleton2.jpeg', 'preco': 'R$ 119,70'},
        {'img': 'moleton3.jpeg', 'preco': 'R$ 119,70'},
        {'img': 'moleton4.jpg', 'preco': 'aguardando'},
        {'img': 'moleton5.jpeg', 'preco': 'aguardando'}
    ],
    'Casaco': [
        {'img': 'casaco1.jpeg', 'preco': 'R$ 159,90'},
        {'img': 'casaco2.jpeg', 'preco': 'aguardando'},
        {'img': 'casaco3.jpeg', 'preco': 'aguardando'},
        {'img': 'casaco4.jpeg', 'preco': 'aguardando'},
        {'img': 'casaco5.jpg', 'preco': 'aguardando'}
    ]
}

@app.route('/')
def index():
    produto_selecionado = request.args.get('produto')
    imagens = produtos.get(produto_selecionado, []) if produto_selecionado else []
    return render_template('index.html', produtos=produtos.keys(), produto_selecionado=produto_selecionado, imagens=imagens)

@app.route('/login')
def login():
    return render_template('login.html')


@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    mensagem = None
    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        senha = request.form.get('senha')
        if nome and email and senha:
            novo_usuario = Usuario(nome=nome, email=email, senha=senha)
            db.session.add(novo_usuario)
            db.session.commit()
            mensagem = 'Cadastro realizado com sucesso!'
    return render_template('cadastro.html', mensagem=mensagem)

# Rota de pagamento
@app.route('/pagamento')
def pagamento():
    produto = request.args.get('produto', '')
    preco = request.args.get('preco', '')
    imagem = request.args.get('imagem', '')
    return render_template('pagamento.html', produto=produto, preco=preco, imagem=imagem)

if __name__ == '__main__':
    app.run(debug=True)


