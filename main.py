from flask import Flask
from routes import index_router, ativo_router, operacao_router


from database.db_avaliacao2 import SQLiteDB

db = SQLiteDB()
db.conectar()
db.executar_script_sql('database/db_avaliacao2.sql')
db.desconectar()


app = Flask(__name__)

index_router.adicionar_rotas(app)
ativo_router.adicionar_rotas(app)
operacao_router.adicionar_rotas(app)