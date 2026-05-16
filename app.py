import flask
from flask import redirect, render_template
import database

app = flask.Flask(__name__)
database.criar_tabela()

@app.route('/')
def index():
    links = database.listar_links()
    return render_template('index.html', links=links)

@app.route('/encurtar', methods=['POST'])
def encurtar():
    url_longa = flask.request.get_json().get('url_longa')
    if url_longa:
        codinome_url = database.cria_codinome(url_longa)
        return flask.jsonify({"link_curto": f"http://localhost:5000/{codinome_url}"})
    return "URL longa é necessária", 400

@app.route('/<codinome>', methods=['GET'])
def redirecionar(codinome):
    url_longa = database.buscar_link(codinome)
    if url_longa:
        return redirect(url_longa)
    return "Link não encontrado", 404

@app.route('/links')
def listar():
    links = database.listar_links()
    return flask.jsonify([
        {"codinome": linha[0], "url": linha[1], "data": linha[2]}
        for linha in links
    ])

if __name__ == '__main__':
    app.run(debug=True)