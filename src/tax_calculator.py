from src.operations import Operation, Portfolio

class CapitalGainsCalculator:
    def __init__(self):
        self.portfolio = Portfolio()

    def process_operations(self, operations):
        taxes = []
        for op_dict in operations:
            op = Operation(
                operation=op_dict["operation"],
                unit_cost=op_dict["unit-cost"],
                quantity=op_dict["quantity"]
            )
            tax = self.portfolio.process(op)
            taxes.append({"tax": float(tax)})
        return taxes
