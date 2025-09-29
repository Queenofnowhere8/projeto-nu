from operations import Operation, Portfolio

class CapitalGainsCalculator:
    def process_operations(self, operations_json):
        portfolio = Portfolio()
        results = []
        for op_data in operations_json:
            op = Operation(**op_data)
            tax = portfolio.process(op)
            results.append({"tax": round(tax, 2)})
        return results
