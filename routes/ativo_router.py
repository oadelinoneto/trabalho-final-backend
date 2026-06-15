from flask import Flask
from controllers import ativo_controller

def adicionar_rotas(app: Flask):
    app.add_url_rule(
        rule = '/ativos',
        endpoint = 'listar_ativos',
        view_func = ativo_controller.listar_ativos,
        methods = ['GET']
    )