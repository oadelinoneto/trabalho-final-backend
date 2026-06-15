from flask import render_template, request

from models.ativo import Ativo

def listar_ativos():
    return render_template('ativos/lista_ativo.html')

def exibir_formulario_novo_ativo():
    return render_template('ativos/novo_ativo.html')

def salvar_ativo():
    data = request.values
    ativo = Ativo(data = data)
    