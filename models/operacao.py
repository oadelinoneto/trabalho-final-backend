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
        pass