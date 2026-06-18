from database.db_avaliacao2 import SQLiteDB

class AtivoDAO:
    
    def __init__(self):
        self.db = SQLiteDB()

    def create(self, ativo):
        query = "INSERT INTO ativos (codigo, cnpj, nome) VALUES (?, ?, ?)"
        codigo = ativo.data['codigo']
        cnpj = ativo.data['cnpj']
        nome = ativo.data['nome']
        values = (codigo, cnpj, nome)
        self.db.conectar()
        resultado = self.db.executar(query, values)
        self.db.desconectar()
        return resultado
    
    def read_one(self, codigo):
        from models.ativo import Ativo
        query = "SELECT codigo, cnpj, nome FROM ativos WHERE codigo = ?"
        values = (codigo,)
        self.db.conectar()
        resultado = self.db.consultar(query, values)

        if resultado:
            linha = resultado[0]
            codigo = linha["codigo"]
            cnpj = linha["cnpj"]
            nome = linha["nome"]

            data = {
                'codigo' : codigo,
                'cnpj' : cnpj,
                'nome' : nome
            } 
            ativo_encontrado = Ativo(data)
            return ativo_encontrado
        self.db.desconectar()
        return None
    
    def read_all(self):
        from models.ativo import Ativo
        query = "SELECT codigo, cnpj, nome FROM ativos"
        self.db.conectar()
        resultado = self.db.consultar(query)
        lista_ativos = []
        
        if resultado:
            for linha in resultado:
                codigo = linha["codigo"]
                cnpj = linha["cnpj"]
                nome = linha["nome"]

                data = {
                    'codigo' : codigo,
                    'cnpj' : cnpj,
                    'nome' : nome
                } 

                ativo_encontrado = Ativo(data)
                lista_ativos.append(ativo_encontrado)
            return lista_ativos
        self.db.desconectar()
        return None