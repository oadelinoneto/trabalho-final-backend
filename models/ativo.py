from daos import ativo_dao

class Ativo:
    lista_ativos = []

    def __init__(self,data):
        self.data = data
        self.erros = []

    def save(self):
        ativoDAO = ativo_dao.AtivoDAO()
        resultado  = ativoDAO.create(self)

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