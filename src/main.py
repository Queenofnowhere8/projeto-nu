import sys
import json
from tax_calculator import CapitalGainsCalculator

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            break
        try:
            operations = json.loads(line)
            calculator = CapitalGainsCalculator()
            result = calculator.process_operations(operations)
            print(json.dumps(result))
        except Exception as e:
            print(f"Erro ao processar entrada: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()