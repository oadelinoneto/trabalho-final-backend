from daos.ativo_dao import AtivoDAO

class Ativo:
    lista_ativos = []

    def __init__(self,data):
        self.data = data
        self.erros = []

    def save(self):
        ativoDAO = AtivoDAO()
        resultado = ativoDAO.create(self)
        if resultado == 1:
            return True
        return False


    def get_one(self, codigo):
        ativoDAO = AtivoDAO()
        resultado = ativoDAO.read_one(codigo)
        return resultado

    def get_all(self):
        ativoDAO = AtivoDAO()
        resultado = ativoDAO.read_all()
        return resultado

    def validate(self):
        codigo = self.data.get('codigo')
        cnpj = self.data.get('cnpj')
        nome = self.data.get('nome')

        if not codigo:
            self.erros.append('sem código informado')
        if not cnpj:
            self.erros.append('sem CNPJ informado')
        if not nome:
            self.erros.append('sem nome informado')


    # testes do código
        if len(codigo) > 6:
            self.erros.append('código deve conter no máximo 6 caracteres')
        
        numeros = 0
        for caractere in codigo:
            if caractere.isdigit():
                numeros += 1
        if numeros > 2 or numeros == 0:
            self.erros.append('código deve conter no máximo 2 números e no mínimo 1 número')

        letras = 0

        for caractere in codigo:
            if caractere.isalpha():
                letras += 1

                if not caractere.isupper():
                    self.erros.append('código deve conter apenas letras maiúsculas')

        if letras != 4:
            self.erros.append('código deve conter  4 letras')
        
    # teste do cnpj
        if len(cnpj) != 14:
            self.erros.append('cnpj deve conter 14 caracteres')
        
        for caractere in cnpj:
            if not caractere.isdigit():
                self.erros.append('cnpj deve conter apenas números')

    # teste do nome

        if len(nome) > 30:
            self.erros.append('nome deve conter no máximo 30 caracteres')

        if len(self.erros) == 0:
            data_validada = {
                'codigo': codigo,
                'cnpj': cnpj,
                'nome': nome
            }

            self.data = data_validada