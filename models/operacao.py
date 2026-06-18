from daos.operacao_dao import OperacaoDAO


class Operacao:
    
    def __init__(self, data):
        self.data = data
        self.errors = []

    def save(self):
        operacaoDAO = OperacaoDAO()
        resultado  = operacaoDAO.create(self)

        if resultado == 1:
            return True
        else:
            return False


    def get_one(self, codigo: str):
        pass

    def get_all(self):
        pass

    def validate(self):
        tipo_operacao = self.data.get('tipo_operacao')
        quantidade = self.data.get('quantidade')
        valor_unitario = self.data.get('valor_unitario')
        codigo_ativo = self.data.get('codigo_ativo')
        
        