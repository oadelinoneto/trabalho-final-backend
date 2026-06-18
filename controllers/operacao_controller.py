from flask import render_template, request
from models.operacao import Operacao
from models.ativo import Ativo

def exibir_form_operacao():
    ativo = Ativo({})
    ativos_registrados = ativo.get_all()

    context = {
        'ativos' : ativos_registrados
    }
    return render_template('operacoes/form_operacao.html', context = context)

def salvar_operacao():
    data = request.values
    operacao = Operacao(data=data)
    operacao.validate()
    
