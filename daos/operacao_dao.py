from database.db_avaliacao2 import SQLiteDB

class OperacaoDAO:
    
    def __init__(self):
        self.db = SQLiteDB()

    def create(self, operacao):                       
        query = "INSERT INTO operacoes (tipo_operacao, codigo_ativo, quantidade, valor_unitario, valor_bruto, taxas, valor_liquido) VALUES (?, ?, ?, ?, ?, ?, ?)"
        tipo_operacao = operacao.data['tipo_da_operacao']
        codigo_ativo = operacao.data['codigo_ativo']
        quantidade = operacao.data['quantidade']
        valor_unitario = operacao.data['valor_unitario']
        valor_bruto = operacao.data['valor_bruto']
        taxas = operacao.data['taxa_b3']
        valor_liquido = operacao.data['valor_liquido']
        values = (tipo_operacao, codigo_ativo, quantidade, valor_unitario, valor_bruto, taxas, valor_liquido)
        self.db.conectar()
        resultado = self.db.executar(query, values)
        self.db.desconectar()
        return resultado
    

    def update(self, id, data):
        query = "UPDATE operacoes SET tipo_operacao = ?, codigo_ativo = ?, quantidade = ?, valor_unitario = ?, valor_bruto = ?, taxas = ?, valor_liquido = ? WHERE id = ?"
        tipo_operacao = data['tipo_da_operacao']
        codigo_ativo = data['codigo_ativo']
        quantidade = data['quantidade']
        valor_unitario = data['valor_unitario']
        valor_bruto = data['valor_bruto']
        taxas = data['taxa_b3']
        valor_liquido = data['valor_liquido']
        values = (tipo_operacao, codigo_ativo, quantidade, valor_unitario, valor_bruto, taxas, valor_liquido, id)
        self.db.conectar()
        resultado = self.db.executar(query, values)
        self.db.desconectar()
        return resultado
    
    def delete(self, id):
        query = "DELETE FROM operacoes WHERE id = ?"
        values = (id,)
        self.db.conectar()
        resultado = self.db.executar(query, values)
        self.db.desconectar()
        return resultado

    def read_one(self, id):
        from models.operacao import Operacao
        query = "SELECT id, tipo_operacao, codigo_ativo, quantidade, valor_unitario, valor_bruto, taxas, valor_liquido, data FROM operacoes WHERE id = ?"
        values = (id,)
        self.db.conectar()
        resultado = self.db.consultar(query, values)

        if resultado:
            linha = resultado[0]
            id = linha["id"]
            tipo_operacao = linha["tipo_operacao"]
            codigo_ativo = linha["codigo_ativo"]
            quantidade = linha["quantidade"]
            valor_unitario = linha["valor_unitario"]
            valor_bruto = linha["valor_bruto"]
            taxas = linha["taxas"]
            valor_liquido = linha["valor_liquido"]
            data_operacao = linha["data"]

            data = {
                'id' : id,
                'tipo_da_operacao' : tipo_operacao,
                'codigo_ativo' : codigo_ativo,
                'quantidade' : quantidade,
                'valor_unitario' : valor_unitario,
                'valor_bruto' :valor_bruto,
                'taxa_b3' : taxas,
                'valor_liquido' : valor_liquido,
                'data' : data_operacao
            } 
            
            operacao_encontrada = Operacao(data)
            return operacao_encontrada
        self.db.desconectar()
        return None
    
    def read_by_code(self, codigo):
        from models.operacao import Operacao
        query = "SELECT id, tipo_operacao, codigo_ativo, quantidade, valor_unitario, valor_bruto, taxas, valor_liquido, data FROM operacoes WHERE codigo_ativo = ?"
        values = (codigo,)
        self.db.conectar()
        resultado=self.db.consultar(query, values)
        lista_operacoes_por_codigo = []

        if resultado:
            for linha in resultado:
                id = linha["id"]
                tipo_operacao = linha["tipo_operacao"]
                codigo_ativo = linha["codigo_ativo"]
                quantidade = linha["quantidade"]
                valor_unitario = linha["valor_unitario"]
                valor_bruto = linha["valor_bruto"]
                taxas = linha["taxas"]
                valor_liquido = linha["valor_liquido"]
                data_operacao = linha["data"]

                data = {
                    'id' : id,
                    'tipo_da_operacao' : tipo_operacao,
                    'codigo_ativo' : codigo_ativo,
                    'quantidade' : quantidade,
                    'valor_unitario' : valor_unitario,
                    'valor_bruto' :valor_bruto,
                    'taxa_b3' : taxas,
                    'valor_liquido' : valor_liquido,
                    'data' : data_operacao
                } 

                operacao_encontrada = Operacao(data)
                lista_operacoes_por_codigo.append(operacao_encontrada)

        self.db.desconectar()
        return lista_operacoes_por_codigo
    
    def read_all(self):
        from models.operacao import Operacao
        query = "SELECT id, tipo_operacao, codigo_ativo, quantidade, valor_unitario, valor_bruto, taxas, valor_liquido, data FROM operacoes"
        self.db.conectar()
        resultado = self.db.consultar(query)
        lista_operacoes = []
        
        if resultado:
            for linha in resultado:
                id = linha["id"]
                tipo_operacao = linha["tipo_operacao"]
                codigo_ativo = linha["codigo_ativo"]
                quantidade = linha["quantidade"]
                valor_unitario = linha["valor_unitario"]
                valor_bruto = linha["valor_bruto"]
                taxas = linha["taxas"]
                valor_liquido = linha["valor_liquido"]
                data_operacao = linha["data"]

                data = {
                    'id' : id,
                    'tipo_da_operacao' : tipo_operacao,
                    'codigo_ativo' : codigo_ativo,
                    'quantidade' : quantidade,
                    'valor_unitario' : valor_unitario,
                    'valor_bruto' :valor_bruto,
                    'taxa_b3' : taxas,
                    'valor_liquido' : valor_liquido,
                    'data' : data_operacao
                } 

                operacao_encontrada = Operacao(data)
                lista_operacoes.append(operacao_encontrada)

        self.db.desconectar()
        return lista_operacoes