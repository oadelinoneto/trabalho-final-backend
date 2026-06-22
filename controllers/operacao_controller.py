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
        return render_template('operacoes/operacao_cadastrada.html', context = context)

    else:
        context = {
            'erros' : operacao.erros
        }
        return render_template('operacoes/erros_operacao.html', context = context)
    
def pesquisar_operacao():
    return render_template('operacoes/pesquisa_por_id.html')

def resultado_pesquisa_operacao():
    id = request.values.get('id')
    operacao = Operacao({})
    resultado = operacao.get_one(id)

    if resultado:
        context = resultado
        return render_template('operacoes/resultado_pesquisa_por_id.html', context = context)
    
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

def pesquisar_por_ativo():
    ativo = Ativo({})
    lista_ativos = ativo.get_all()

    context = {
        'ativos' : lista_ativos
    }

    return render_template('operacoes/pesquisa_por_ativos.html', context=context)

def resultado_pesquisa_por_ativo():
    codigo = request.values.get('codigo_ativo')
    operacao = Operacao({})
    lista_de_operacoes = operacao.get_by_code(codigo)

    context = {
        'operacoes' : lista_de_operacoes
    }

    return render_template('operacoes/resultado_pesquisa_por_ativo.html', context=context)

def form_editar_operacao():
    id = request.values.get('id')
    operacao = Operacao({})
    resultado = operacao.get_one(id)
    ativo = Ativo({})
    ativos_registrados = ativo.get_all()

    context = {
        'operacao' : resultado,
        'ativos' : ativos_registrados
    }

    return render_template('operacoes/edicao_de_operacao.html', context = context)

def salvar_edicao():
    id = request.values.get('id')
    data = request.values
    operacao = Operacao(data)
    operacao.validate()

    if len(operacao.erros) == 0:
        resultado = operacao.update_data(id, operacao.data)

        if resultado:
            operacao.data['id'] = id
            context = {
                'operacao' : operacao.data
            }
            return render_template('operacoes/operacao_atualizada.html', context = context)
        
        else:
            operacao.erros.append('Erro ao atualizar operação')
            context = {
                'erros' : operacao.erros
            }
            return render_template('operacoes/erros_operacao.html', context = context)

    else:
        context = {
            'erros' : operacao.erros
        }
        return render_template('operacoes/erros_operacao.html', context = context)

def confirmacao_excluir_operacao():
    id = request.values.get('id')
    context = {
        'id': id
    }
    return render_template('operacoes/confirmacao_excluir_operacao.html', context = context)    

def excluir_operacao():
    id = request.values.get('id')
    operacao = Operacao({})
    resultado = operacao.delete(id)

    if resultado:
        return render_template('operacoes/operacao_excluida.html')
    
    else:
        operacao.erros.append('Erro ao excluir operação')
        context = {
            'erros' : operacao.erros
        }
        return render_template('operacoes/erros_operacao.html', context = context)