from flask import Flask
from controllers import ativo_controller

def adicionar_rotas(app: Flask):
    app.add_url_rule(
        rule = '/ativos',
        endpoint = 'listar_ativos',
        view_func = ativo_controller.listar_ativos,
        methods = ['GET']
    )

    app.add_url_rule(
        rule = '/ativos/novo',
        endpoint = 'criar_ativo',
        view_func = ativo_controller.exibir_formulario_novo_ativo,
        methods = ['GET']
    )

    app.add_url_rule(
        rule = '/ativos/salvar',
        endpoint = 'salvar_ativo',
        view_func = ativo_controller.salvar_ativo,
        methods = ['POST']
    )

    app.add_url_rule(
        rule = '/ativos/pesquisar_ativo',
        endpoint = 'ativo_encontrado',
        view_func = ativo_controller.exibir_pesquisa,
        methods = ['GET']
    )

    app.add_url_rule(
        rule = '/ativos/resultado_pesquisa',
        endpoint = 'ativo_resultado',
        view_func= ativo_controller.processar_pesquisa,
        methods = ['GET']
    )