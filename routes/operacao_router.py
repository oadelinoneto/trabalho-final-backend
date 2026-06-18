from flask import Flask
from controllers import operacao_controller

def adicionar_rotas(app: Flask):

    app.add_url_rule(
        rule='/operacoes/nova_operacao',
        endpoint='operacao_form',
        view_func=operacao_controller.exibir_form_operacao,
        methods = ['GET']
    )

    app.add_url_rule(
        rule='/operacoes/salvar_operacao',
        endpoint='processar_operacao',
        view_func=operacao_controller.salvar_operacao,
        methods = ['POST'] 
    )

