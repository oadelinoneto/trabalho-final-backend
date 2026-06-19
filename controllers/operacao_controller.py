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
    
    if len(operacao.erros) == 0:
        operacao.save()
        context = {
            'operacao' : operacao.data
            }
        return render_template('operacoes/resultado_operacao.html', context = context)

    else:
        context = {
            'erros' : operacao.erros
        }
        return render_template('operacoes/erros_operacao.html', context = context)
    
def pesquisar_operacao():
    return render_template('operacoes/pesquisa_operacao.html')

def resultado_pesquisa_operacao():
    id = request.args.get('id')
    operacao = Operacao({})
    resultado = operacao.get_one(id)

    if resultado:
        context = resultado
        return render_template('operacoes/resultado_pesquisa_operacao.html', context = context)
    
    else:
        operacao.erros.append('Operação não encontrada')
        context = {
            'erros': operacao.erros
        }
        return render_template('operacoes/erros_operacao.html', context = context)
    
def listar_operacoes():
    operacao = Operacao({})
    lista_de_operacoes = operacao.get_all()
    context = {
        'operacoes' : lista_de_operacoes
    }
    return render_template('operacoes/lista_operacao.html', context = context)