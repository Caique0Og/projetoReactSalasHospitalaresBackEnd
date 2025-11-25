from app.models import Cliente, Quarto, Aluguel
from app.database import db
from decimal import Decimal

def alugar_quarto(cliente_id, quarto_id):
    cliente = Cliente.query.get(cliente_id)
    if not cliente:
        return None, 'Cliente não encontrado'
    quarto = Quarto.query.get(quarto_id)
    if not quarto:
        return None, 'Quarto não encontrado'
    if not quarto.disponibilidade:
        return None, 'Quarto indisponível'
    aluguel = Aluguel(cliente_id=cliente.id, quarto_id=quarto.id, valor=quarto.preco, pago=False)
    quarto.disponibilidade = False
    db.session.add(aluguel)
    db.session.commit()
    return aluguel, None

def pagar_aluguel(aluguel_id):
    aluguel = Aluguel.query.get(aluguel_id)
    if not aluguel:
        return None, 'Aluguel não encontrado'
    if aluguel.pago:
        return aluguel, 'Já está pago'
    aluguel.pago = True
    # liberar quarto (opcional: depende de regras de negócio)
    aluguel.quarto.disponibilidade = True
    db.session.commit()
    return aluguel, None
