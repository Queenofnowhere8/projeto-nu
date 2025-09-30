# Calculadora de Imposto sobre Operações com Ações

Este projeto em Python  calcula o imposto a
 ser pago sobre lucros ou prejuízos de operações no mercado financeiro de ações

---

## Estrutura do Projeto

```
.
├── main.py                      # Entrada do programa (stdin)
├── tax_calculator.py            # Lógica principal (Portfolio + Operation)
├── README.md                    # Este arquivo
```

---

##  Como Executar

O programa lê operações em formato JSON via **entrada padrão** (`stdin`) e imprime o resultado no formato esperado.

### Pré-requisitos

* Python 3.7+
* Nenhuma dependência externa (apenas biblioteca padrão)

### Executando

1. Baixe os arquivos:

   ```bash
   aquivo anexo
   ```

2. Execute o script com entrada via `echo` ou redirecionamento de arquivo:

   #### Exemplo:

   ```bash
   [{"operation": "buy", "unit-cost": 10.00, "quantity": 100}, {"operation": "sell", "unit-cost": 15.00, "quantity": 50}]' | python main.py
   ```
---

## Formato da Entrada

A entrada deve ser uma **lista de operações** no formato JSON, com cada operação contendo:

* `"operation"`: `"buy"` ou `"sell"`
* `"unit-cost"`: preço unitário da ação
* `"quantity"`: quantidade de ações

### Exemplo:

```json
[
  {"operation": "buy", "unit-cost": 10.00, "quantity": 100},
  {"operation": "buy", "unit-cost": 12.00, "quantity": 50},
  {"operation": "sell", "unit-cost": 15.00, "quantity": 80}
]
```

---

## Saída Esperada

A saída será uma lista de objetos JSON com o imposto devido para cada operação de venda (compras não geram imposto):

### Exemplo:

```json
[
  {"tax": 0.00},
  {"tax": 0.00},
  {"tax": 60.00}
]
```

---

## Lógica de Cálculo de Imposto

A lógica segue as regras básicas do imposto de renda sobre operações com ações:

* **Compras** ajustam o preço médio.
* **Vendas** geram imposto de 20% sobre o lucro **somente se:**

  * O valor total da venda > R$ 20.000,00.
  * Há lucro após compensar prejuízos anteriores.

Outros pontos:

* Prejuízos são acumulados e compensam lucros futuros.
* Arredondamento sempre para 2 casas decimais com `ROUND_HALF_UP`.

---

## Sobre os Arquivos

### `main.py`

Lê as operações do `stdin`, transforma em objetos e executa o cálculo via `CapitalGainsCalculator`.

### `tax_calculator.py`

Contém as classes principais:

#### `Operation`

* Representa uma operação.
* Converte valores para `Decimal` com precisão de 2 casas.

#### `Portfolio`

* Armazena o estado da carteira: quantidade total, preço médio e prejuízo acumulado.
* Lida com as regras de compra, venda e cálculo de imposto.

---
