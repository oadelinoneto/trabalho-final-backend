from database.db_avaliacao2 import SQLiteDB

class AtivoDAO:
    
    def init(self):
        self.db = SQLiteDB()

    def create(self, ativo):
        query = "INSERT INTO ativos (codigo, nome) VALUES (?, ?)"
        codigo = ativo.data['codigo']
        nome = ativo.data['nome']