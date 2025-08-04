from flask import Flask, render_template

app = Flask(__name__)

# Dados de exemplo para os produtos
produtos = [
    {"id": 1, "nome": "Cristais genesis | Quantidade: 12.600", "preco": 749.99, "imagem": "cristaG2.png"},
    {"id": 2, "nome": "Robux | Quantidade: 1360 ", "preco": 87.81, "imagem": "robux.jpeg"},
    {"id": 3, "nome": " Rp's | Quantidade: 33.600", "preco": 299.90, "imagem": "rps2.png"},
    {"id": 4, "nome": "v-bucks | Quantidade: 400", "preco": 149.49, "imagem": "vbucks.png"},
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/produtos')
def mostrar_produtos():
    return render_template('produtos.html', produtos=produtos)

@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

@app.route('/contato')
def contato():
    return render_template('contato.html')

if __name__ == '__main__':
    app.run(debug=True)