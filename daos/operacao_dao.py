from database.db_avaliacao2 import SQLiteDB

class OperacaoDAO:
    
    def init(self):
        self.db = SQLiteDB()

    def create(self, operacao):
        query = "INSERT INTO operacoes (codigo_ativo, )"