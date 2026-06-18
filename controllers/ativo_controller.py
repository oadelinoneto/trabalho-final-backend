from flask import render_template, request

from models.ativo import Ativo

def listar_ativos():
    ativo = Ativo({})
    lista_de_ativos = ativo.get_all()
    context = {
        'ativos' : lista_de_ativos
    }
    return render_template('ativos/lista_ativo.html', context = context)
    
    """
                data_validada = {
                'codigo': codigo,
                'cnpj': cnpj,
                'nome': nome
            }
    """

def exibir_formulario_novo_ativo():
    return render_template('ativos/novo_ativo.html')
# rota abre form 
# -> manda valores pro controller ( multidict) faz objeto com os valores recebidos 
# -> validate valida data do objeto transforma valores em um dicionario e armazena no objeto 
# -> se nao tiver erros faz .save() 
# ->  .save() chama a funçao de salvar do DAO 
# -> DAO tenta salvar, se der certo retorna True e mostra o novo ativo se nao retorna pagina de erro 
def salvar_ativo():
    data = request.values
    ativo = Ativo(data = data)
    ativo.validate()

    if len(ativo.erros) == 0:
        resultado = ativo.save()

        if resultado == True:
            context = {
                "ativo" : ativo.data,
            }
            return render_template('ativos/novo_ativo_resultado.html', context = context)
        else:
            return render_template('ativos/nenhum_registrado.html')
    else:
        context = {
            "errors" : ativo.erros,
        }
        return render_template('ativos/novo_ativo.html', context = context)

def exibir_pesquisa():
    return render_template('ativos/pesquisa.html')
    
def processar_pesquisa():
    codigo = request.args.get('codigo')
    ativo = Ativo({})
    resultado = ativo.get_one(codigo)
    if resultado == None:
        return render_template('ativos/nenhum_registrado.html')
    else:
        context = resultado
        return render_template('ativos/resultado_pesquisa.html', context = context)