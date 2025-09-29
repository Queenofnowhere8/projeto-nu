from decimal import Decimal, ROUND_HALF_UP

def to_decimal(value):
    #quantize arrendonda para ter 2 casas decimais
    #roud_half_up para arrendondar para cima
    return Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

class Operation:
    def __init__(self, operation, unit_cost, quantity):
        self.operation = operation
        self.unit_cost = to_decimal(unit_cost)
        self.quantity = int(quantity)

class Portfolio:
    def __init__(self):
        self.quantidade_total = 0
        self.preco_medio = Decimal("0.00")
        self.perda = Decimal("0.00")

    def process(self, op: Operation):
        if op.operation == "buy":
            return self._buy(op)
        elif op.operation == "sell":
            return self._sell(op)
        else:
            raise ValueError("Tipo de operação inválida")

    def _buy(self, op: Operation):
        custo_total = self.preco_medio * self.quantidade_total + op.unit_cost * op.quantity
        self.quantidade_total += op.quantity
        self.preco_medio = (custo_total / self.quantidade_total).quantize(Decimal("0.01"))
        return Decimal("0.00")

    def _sell(self, op: Operation):
        if op.quantity > self.quantidade_total:
            raise ValueError("você está tentando vender mais ações do que possui")

        self.quantidade_total -= op.quantity

        valor_total = op.unit_cost * op.quantity
        custo_total = self.preco_medio * op.quantity
        lucro = valor_total - custo_total

        tax = Decimal("0.00")

        if valor_total <= Decimal("20000.00"):
            if lucro < 0:
                #abs serve para ignorar o sinal pois quando pega diferença ele pode retornar negativo
                self.perda += abs(lucro)
            elif self.perda >= lucro:
                self.perda -= lucro
            else:
                self.perda = Decimal("0.00")
            return tax

        if lucro < 0:
            self.perda += abs(lucro)
        else:
            if self.perda >= lucro:
                self.perda -= lucro
            else:
                lucro_taxavel = lucro - self.perda
                self.perda = Decimal("0.00")
                tax = (lucro_taxavel * Decimal("0.20")).quantize(Decimal("0.01"))

        return tax