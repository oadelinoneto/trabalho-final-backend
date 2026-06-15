from flask import Flask
from routes import index_router

app = Flask(__name__)
index_router.adicionar_rotas(app)
