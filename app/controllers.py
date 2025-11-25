from flask import request
from flask_restx import Api, Resource, fields, Namespace
from flask_cors import cross_origin
from app.database import db
from app.models import Cliente, Quarto, Aluguel
from app.services import alugar_quarto, pagar_aluguel

# ⬅️ CONFIGURAÇÃO CORRETA PARA FLASK-RESTX
api = Api(
    title='Room Rental API', 
    version='1.0', 
    description='API para gerenciar clientes e quartos',
    doc='/docs'  # Opcional: define a rota da documentação
)

# Habilita CORS para toda a API
@api.documentation
@cross_origin()
def custom_ui():
    return api.render_doc()

ns = Namespace('api', description='Operações')
api.add_namespace(ns)

cliente_model = ns.model('Cliente', {
    'id': fields.Integer(readonly=True),
    'nome': fields.String(required=True, description='Nome do cliente'),
    'tipo_pagamento': fields.String(description='Tipo de pagamento')
})

quarto_model = ns.model('Quarto', {
    'id': fields.Integer(readonly=True),
    'disponibilidade': fields.Boolean,
    'tipo_sala': fields.String,
    'preco': fields.Float
})

aluguel_model = ns.model('Aluguel', {
    'id': fields.Integer(readonly=True),
    'cliente_id': fields.Integer(required=True),
    'quarto_id': fields.Integer(required=True),
    'valor': fields.Float,
    'pago': fields.Boolean
})

# ⬅️ DECORATOR GLOBAL PARA TODAS AS ROTAS
def add_cors(resource):
    for method in ['get', 'post', 'put', 'delete']:
        if hasattr(resource, method):
            setattr(resource, method, cross_origin()(getattr(resource, method)))
    return resource

@ns.route('/clientes')
@add_cors  # ⬅️ Aplica CORS a toda a classe
class ClienteList(Resource):
    @ns.marshal_list_with(cliente_model)
    def get(self):
        return [c.to_dict() for c in Cliente.query.all()]

    @ns.expect(cliente_model, validate=True)
    @ns.marshal_with(cliente_model, code=201)
    def post(self):
        data = request.json
        c = Cliente(nome=data['nome'], tipo_pagamento=data.get('tipo_pagamento'))
        db.session.add(c)
        db.session.commit()
        return c.to_dict(), 201

@ns.route('/clientes/<int:id>')
@add_cors  # ⬅️ Aplica CORS a toda a classe
class ClienteDetail(Resource):
    @ns.marshal_with(cliente_model)
    def get(self, id):
        c = Cliente.query.get_or_404(id)
        return c.to_dict()

    @ns.expect(cliente_model)
    @ns.marshal_with(cliente_model)
    def put(self, id):
        c = Cliente.query.get_or_404(id)
        data = request.json
        c.nome = data.get('nome', c.nome)
        c.tipo_pagamento = data.get('tipo_pagamento', c.tipo_pagamento)
        db.session.commit()
        return c.to_dict()

    def delete(self, id):
        c = Cliente.query.get_or_404(id)
        db.session.delete(c)
        db.session.commit()
        return {'message': 'Removido'}, 204

@ns.route('/quartos')
@add_cors  # ⬅️ Aplica CORS a toda a classe
class QuartoList(Resource):
    @ns.marshal_list_with(quarto_model)
    def get(self):
        return [q.to_dict() for q in Quarto.query.all()]

    @ns.expect(quarto_model, validate=True)
    @ns.marshal_with(quarto_model, code=201)
    def post(self):
        data = request.json
        q = Quarto(disponibilidade=data.get('disponibilidade', True), tipo_sala=data.get('tipo_sala'), preco=data.get('preco'))
        db.session.add(q)
        db.session.commit()
        return q.to_dict(), 201

@ns.route('/quartos/<int:id>')
@add_cors  # ⬅️ Aplica CORS a toda a classe
class QuartoDetail(Resource):
    @ns.marshal_with(quarto_model)
    def get(self, id):
        q = Quarto.query.get_or_404(id)
        return q.to_dict()

    @ns.expect(quarto_model)
    @ns.marshal_with(quarto_model)
    def put(self, id):
        q = Quarto.query.get_or_404(id)
        data = request.json
        q.disponibilidade = data.get('disponibilidade', q.disponibilidade)
        q.tipo_sala = data.get('tipo_sala', q.tipo_sala)
        q.preco = data.get('preco', q.preco)
        db.session.commit()
        return q.to_dict()

    def delete(self, id):
        q = Quarto.query.get_or_404(id)
        db.session.delete(q)
        db.session.commit()
        return {'message': 'Removido'}, 204

@ns.route('/aluguel')
@add_cors  # ⬅️ Aplica CORS a toda a classe
class Alugar(Resource):
    @ns.expect(aluguel_model, validate=True)
    def post(self):
        data = request.json
        aluguel, err = alugar_quarto(data['cliente_id'], data['quarto_id'])
        if err:
            return {'message': err}, 400
        return aluguel.to_dict(), 201

@ns.route('/pagamento')
@add_cors  # ⬅️ Aplica CORS a toda a classe
class Pagamento(Resource):
    @ns.expect(ns.model('PagamentoReq', {'aluguel_id': fields.Integer(required=True)}))
    def post(self):
        data = request.json
        aluguel, err = pagar_aluguel(data['aluguel_id'])
        if err:
            return {'message': err}, 400
        return aluguel.to_dict(), 200