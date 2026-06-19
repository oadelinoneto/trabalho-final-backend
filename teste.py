# rota abre form 
# -> manda valores pro controller ( multidict) faz objeto com os valores recebidos 
# -> validate valida data do objeto transforma valores em um dicionario e armazena no objeto 
# -> se nao tiver erros faz .save() 
# ->  .save() chama a funçao de salvar do DAO 
# -> DAO tenta salvar, se der certo retorna True e mostra o novo ativo se nao retorna pagina de erro 