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