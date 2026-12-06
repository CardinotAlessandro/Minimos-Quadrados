import pandas as pd
import matplotlib.pyplot as plt

dados = pd.read_csv('Salary.csv')

x = dados['YearsExperience'].tolist()
y = dados['Salary'].tolist()

sum_x = sum(x)
sum_y = sum(y)
sum_xy = sum([x[i] * y[i] for i in range(len(x))])
sum_x_squared = sum([i ** 2 for i in x])
n = len(x)


a = (n * sum_xy - sum_x * sum_y) / (n * sum_x_squared - sum_x ** 2)
b = (sum_y - a * sum_x) / n

print(f"Coeficiente angular (a): {a}")
print(f"Coeficiente linear (b): {b}")
print(f"y = {a} x + {b}")

y_pred = [a * i + b for i in x]
y_media = sum_y / n
ss_res = sum([(y[i] - y_pred[i]) ** 2 for i in range(n)])
ss_tot = sum([(y[i] - y_media) ** 2 for i in range(n)])
r2 = 1 - ss_res / ss_tot
r = r2 ** 0.5
s = (ss_res / (n - 2)) ** 0.5
 
print(f"Coeficiente de correlacao (r): {r}")
print(f"Coeficiente de determinacao (R2): {r2}")
print(f"Erro padrao da estimativa (s): {s}")


plt.scatter(x, y, color='blue', label='Dados')
plt.plot(x, [a * i + b for i in x], color='red', label='Reta de regressão')
plt.xlabel('Anos de Experiência')
plt.ylabel('Salário')
plt.title('Regressão Linear Simples')
plt.legend()
plt.show()
