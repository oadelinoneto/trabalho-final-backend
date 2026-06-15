from flask import render_template

def listar_ativos():
    return render_template('ativos/lista_ativo.html')