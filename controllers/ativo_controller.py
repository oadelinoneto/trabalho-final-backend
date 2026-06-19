from flask import render_template, request

from models.ativo import Ativo

def listar_ativos():
    ativo = Ativo({})
    lista_de_ativos = ativo.get_all()
    context = {
        'ativos' : lista_de_ativos
    }
    return render_template('ativos/lista_ativo.html', context = context)

def exibir_formulario_novo_ativo():
    return render_template('ativos/novo_ativo.html')

def salvar_ativo():
    data = request.values
    ativo = Ativo(data = data)
    ativo.validate()

    if len(ativo.erros) == 0:
        ativo.save()
        context = {
            "ativo" : ativo.data,
        }
        return render_template('ativos/novo_ativo_resultado.html', context = context)

    else:
        context = {
            "erros" : ativo.erros,
        }
        return render_template('ativos/erros_ativo.html', context = context)

def exibir_pesquisa():
    return render_template('ativos/pesquisa.html')
    
def processar_pesquisa():
    codigo = request.args.get('codigo')
    ativo = Ativo({})
    resultado = ativo.get_one(codigo)

    if resultado:
        context = resultado
        return render_template('ativos/resultado_pesquisa.html', context = context)
    
    else:
        ativo.erros.append('Ativo não encontrado')
        context = {
            'erros': ativo.erros
        }
        return render_template('ativos/erros_ativo.html', context = context)