from app.database import db
from datetime import datetime

class Cliente(db.Model):
    __tablename__ = 'clientes'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    tipo_pagamento = db.Column(db.String(50))

    def to_dict(self):
        return {'id': self.id, 'nome': self.nome, 'tipo_pagamento': self.tipo_pagamento}

class Quarto(db.Model):
    __tablename__ = 'quartos'
    id = db.Column(db.Integer, primary_key=True)
    disponibilidade = db.Column(db.Boolean, default=True)
    tipo_sala = db.Column(db.String(80))
    preco = db.Column(db.Numeric(10,2))

    def to_dict(self):
        return {'id': self.id, 'disponibilidade': self.disponibilidade, 'tipo_sala': self.tipo_sala, 'preco': float(self.preco) if self.preco is not None else None}

class Aluguel(db.Model):
    __tablename__ = 'alugueis'
    id = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    quarto_id = db.Column(db.Integer, db.ForeignKey('quartos.id'), nullable=False)
    data_inicio = db.Column(db.DateTime, default=datetime.utcnow)
    valor = db.Column(db.Numeric(10,2))
    pago = db.Column(db.Boolean, default=False)

    cliente = db.relationship('Cliente', backref=db.backref('alugueis', lazy=True))
    quarto = db.relationship('Quarto', backref=db.backref('alugueis', lazy=True))

    def to_dict(self):
        return {'id': self.id, 'cliente_id': self.cliente_id, 'quarto_id': self.quarto_id, 'data_inicio': self.data_inicio.isoformat(), 'valor': float(self.valor) if self.valor is not None else None, 'pago': self.pago}
