# Mínimos Quadrados

Implementação em Python do **Método dos Mínimos Quadrados (MMQ)** para regressão linear simples, aplicada a uma base de dados de salário em função dos anos de experiência profissional. O cálculo é feito "na mão", sem funções prontas de regressão.

Projeto desenvolvido no **IPRJ - UERJ** (Instituto Politécnico do Rio de Janeiro, Universidade do Estado do Rio de Janeiro).

## Base de dados

- **Fonte:** [Salary, no Kaggle](https://www.kaggle.com/datasets/rsadiq/salary/data)
- **Arquivo:** `Salary.csv`
- **Observações:** 35
- **Variáveis:**
  - `YearsExperience`: anos de experiência (variável independente, $x$)
  - `Salary`: salário (variável dependente, $y$)

## Como funciona

O programa ajusta aos dados a reta

$$y = ax + b$$

escolhendo os coeficientes que minimizam a soma dos quadrados dos resíduos. Os coeficientes são calculados diretamente pelas expressões

$$a = \frac{n\sum x_i y_i - \sum x_i \sum y_i}{n\sum x_i^2 - \left(\sum x_i\right)^2}, \qquad b = \frac{\sum y_i - a\sum x_i}{n}$$

em que $n$ é o número de observações.

Em seguida, a qualidade do ajuste é avaliada por três medidas:

| Medida | Definição |
|---|---|
| Coeficiente de determinação ($R^2$) | $R^2 = 1 - \dfrac{SQ_{res}}{SQ_{tot}}$ |
| Coeficiente de correlação ($r$) | $r = \sqrt{R^2}$ (com o sinal de $a$) |
| Erro padrão da estimativa ($s$) | $s = \sqrt{\dfrac{SQ_{res}}{n-2}}$ |

sendo $SQ_{res} = \sum (y_i - \hat{y}_i)^2$ a soma dos quadrados dos resíduos e $SQ_{tot} = \sum (y_i - \bar{y})^2$ a soma total dos quadrados.

Por fim, o programa exibe um gráfico com os pontos e a reta de regressão.

## Requisitos

- Python 3.8 ou superior
- [pandas](https://pandas.pydata.org/)
- [matplotlib](https://matplotlib.org/)

```bash
pip install pandas matplotlib
```

## Como executar

Com o `Salary.csv` na mesma pasta do script:

```bash
python mmq.py
```

## Resultados

Saída do programa:

| Coeficiente | Valor |
|---|---|
| Angular ($a$) | 8731,94 |
| Linear ($b$) | 28859,53 |
| Correlação ($r$) | 0,9824 |
| Determinação ($R^2$) | 0,9652 |
| Erro padrão ($s$) | 6093,31 |

Equação da reta:

$$y = 8731{,}94\,x + 28859{,}53$$

Cada ano adicional de experiência está associado a um aumento médio de cerca de 8.732 no salário, e a reta explica aproximadamente 96,5% da variação dos salários na base.

![Gráfico da regressão linear simples](grafico.png)

## Estrutura do repositório

```
.
├── mmq.py        # código da regressão e do gráfico
├── Salary.csv    # base de dados
├── grafico.png   # gráfico gerado pelo código
└── README.md
```

## Autores

- Alessandro Cardinot Bernardo da Silveira
- Gabriel de Oliveira Lima
