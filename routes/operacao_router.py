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

    app.add_url_rule(
        rule='/operacoes/pesquisa_por_id',
        endpoint='pesquisar_operacao',
        view_func=operacao_controller.pesquisar_operacao,
        methods = ['GET']
    )

    app.add_url_rule(
        rule='/operacoes/resultado_pesquisa',
        endpoint='resultado_pesquisa_operacao',
        view_func=operacao_controller.resultado_pesquisa_operacao,
        methods = ['POST']
    )

    app.add_url_rule(
        rule='/operacoes/lista_operacao',
        endpoint='lista_operacao',
        view_func=operacao_controller.listar_operacoes,
        methods = ['GET']
    )

    app.add_url_rule(
        rule='/operacoes/pesquisa_por_ativo',
        endpoint='pesquisa_por_ativo',
        view_func=operacao_controller.pesquisar_por_ativo,
        methods = ['GET']
    )

    app.add_url_rule(
        rule='/operacoes/resultado_pesquisa_ativo',
        endpoint='resultado_por_ativo',
        view_func=operacao_controller.resultado_pesquisa_por_ativo,
        methods = ['POST']
    )

    app.add_url_rule(
        rule='/operacoes/form_editar_operacao',
        endpoint='editar_operacao',
        view_func=operacao_controller.form_editar_operacao,
        methods = ['GET']    
        )
    
    app.add_url_rule(
        rule='/operacoes/salvar_edicao',
        endpoint='salvar_edicao',
        view_func=operacao_controller.salvar_edicao,
        methods = ['POST']
    )

    app.add_url_rule(
        rule='/operacoes/confirmacao_excluir_operacao',
        endpoint='confirmacao_excluir_operacao',
        view_func=operacao_controller.confirmacao_excluir_operacao,
        methods = ['GET']
    )

    app.add_url_rule(
        rule='/operacoes/excluir_operacao',
        endpoint='excluir_operacao',
        view_func=operacao_controller.excluir_operacao,
        methods = ['POST']
    )