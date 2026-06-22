from models.ativo import Ativo
from daos.operacao_dao import OperacaoDAO

class Operacao:
    
    def __init__(self, data):
        self.data = data
        self.erros = []

    def save(self):
        operacaoDAO = OperacaoDAO()
        resultado  = operacaoDAO.create(self)

        if resultado == 1:
            return True
        else:
            return False
        

    def delete(self, id):
        operacaoDAO = OperacaoDAO()
        resultado = operacaoDAO.delete(id)

        if resultado == 1:
            return True
        else:
            return False

    def update_data(self, id, data):
        operacaoDAO = OperacaoDAO()
        resultado = operacaoDAO.update(id, data)

        if resultado == 1:
            return True
        else:
            return False

    def get_one(self, id):
        operacaoDAO = OperacaoDAO()
        resultado = operacaoDAO.read_one(id)
        return resultado

    def get_by_code(self, codigo):
        operacaoDAO = OperacaoDAO()
        resultado = operacaoDAO.read_by_code(codigo)
        return resultado

    def get_all(self):
        operacaoDAO = OperacaoDAO()
        resultado = operacaoDAO.read_all()
        return resultado

    def validate(self):
        # quantidade
        quantidade = self.data.get('quantidade')

        if quantidade is None:
            self.erros.append('quantidade não informada')

        if quantidade.isdigit() == False:
            self.erros.append('quantidade deve ser um número inteiro')
        else:
            if int(quantidade) <= 0:
                self.erros.append('quantidade deve ser maior que zero')

        # valor unitario
        valor_unitario = self.data.get('valor_unitario')
        if valor_unitario is None:
            self.erros.append('valor unitário não informado')


        # codigo ativo
        codigo_ativo = self.data.get('codigo_ativo')
        if codigo_ativo is None:
            self.erros.append('código do ativo não informado')

        ativo = Ativo({})
        resultado = ativo.get_one(codigo_ativo)

        if resultado == None:
            self.erros.append('código do ativo não encontrado')


        # tipo de operação
        tipo_operacao = self.data.get('tipo_operacao')
        if tipo_operacao is None:
            self.erros.append('tipo de operação não informado')

        if tipo_operacao != 'COMPRA' and tipo_operacao != 'VENDA':
            self.erros.append('tipo de operação deve ser COMPRA ou VENDA')

        if len(self.erros) == 0:
            valor_unitario = float(valor_unitario)
            quantidade = int(quantidade)
            
            if tipo_operacao == 'COMPRA':
                valor_bruto = round(quantidade * valor_unitario, 2)
                taxa_b3 = round(((quantidade * valor_unitario) * 0.03), 2)
                valor_liquido = round((valor_bruto + taxa_b3), 2)

                data_validade = {
                    'tipo_da_operacao' : tipo_operacao,
                    'codigo_ativo' : codigo_ativo,
                    'quantidade' : quantidade,
                    'valor_unitario' : valor_unitario,
                    'valor_bruto' :valor_bruto,
                    'taxa_b3' : taxa_b3,
                    'valor_liquido' : valor_liquido
                }

                self.data = data_validade

            else:
                    valor_bruto = round(quantidade * valor_unitario, 2)
                    taxa_b3 = round(((quantidade * valor_unitario) * 0.03), 2)
                    valor_liquido = round((valor_bruto - taxa_b3), 2)

                    data_validade = {
                        'tipo_da_operacao' : tipo_operacao,
                        'codigo_ativo' : codigo_ativo,
                        'quantidade' : quantidade,
                        'valor_unitario' : valor_unitario,
                        'valor_bruto' :valor_bruto,
                        'taxa_b3' : taxa_b3,
                        'valor_liquido' : valor_liquido
                }
                    self.data = data_validade
