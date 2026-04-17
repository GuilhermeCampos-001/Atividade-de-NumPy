'''

# Importando as instalações
import numpy as np
import pandas as pd

# Verificação se as instalações estão funcionando
print(np.__version__)
print(pd.__version__)

# Criação da lista
notas = [7.0, 8.0, 9.0, 10.0]

# Analizar a lista criada
notas_array = np.array(notas)

# Print da lista
print(type(notas))
print(type(notas_array))
print(notas_array)

# Print das notas da lista + 1
print(notas_array + 1)

# Arange (sequência com intervalo entre números)
a=np.arange(10)
print(a)

b=np.arange(2, 10, 2)
print(b)

c=np.arange(0, 1, 0.2)
print(c)

# Linspace (sequência com quantidade limitada de números)
d=np.linspace(0, 1, 5)
print(d)

d=np.linspace(0, 10, 4)
print(d)

# Nova lista criada
precos = np.array([29.90, 45.50, 12.00, 67.80])

# Aumentar todos os preços em 10%
novos_precos = precos * 1.10
print(novos_precos)  # [32.89 50.05 13.2  74.58]
 
# Desconto de R$ 5 em todos
com_desconto = precos - 5
print(com_desconto)  # [24.9  40.5   7.   62.8 ]

# Operações entre dois arrays
quantidades = np.array([2, 1, 5, 3])
precos = np.array([29.90, 45.50, 12.00, 67.80])
 
total_por_item = quantidades * precos
print(total_por_item)  # [ 59.8   45.5   60.   203.4 ]
print(total_por_item.sum())  # 368.7

# Funções dentro de um array
dados = np.array([4, 7, 2, 9, 5, 1, 8])
 
print(dados.sum())    # 36    (soma total)
print(dados.mean())   # ~5.14 (média)
print(dados.min())    # 1     (menor valor)
print(dados.max())    # 9     (maior valor)
print(dados.std())    # ~2.67 (desvio padrão)

'''

# Atividades NumPy

# Questão 01
'''
import numpy as np
a=np.arange(1, 11)

print(a)             # Imprime o array completo
print(a.shape)       # Retorna uma tupla com as dimensões do array
print(a[::2])        # Print dos números da lista de 2 em 2
print(a[::-1])       # Inverte a ordem dos números
print(a.sum())       # Soma todos os elementos do array
print(a.mean())      # Calcula a média aritmética dos elementos: 5.5
print(a[a > 5])      # Print dos números maiores que 5
print(a[a % 3 == 0]) # Print dos números múltiplos de 3
'''

# Questão 02
'''
import numpy as np

notas = np.array([7.5, 6.0, 8.5, 7.0])

# (A)
media=notas.mean()
print(media)

# (B)
maior_nota = notas.max()
menor_nota = notas.min()

print(maior_nota)
print(menor_nota)

# (C)
notas_acima_da_media = notas[notas > media]
quantidade = len(notas_acima_da_media)

print(quantidade)

# (D)
notas_arredondadas = np.round(notas)
print(notas_arredondadas)
'''

#Questão 03
'''
import numpy as np

# (A)
precos = np.array([19.90, 35.50, 42.00, 8.90, 120.00, 55.00])

# (B)
precos_com_desconto = precos * 0.85
print("Novos preços com desconto:", precos_com_desconto)

# (C)
caros_com_desconto = precos_com_desconto[precos_com_desconto > 30]
print("Produtos que ainda custam mais de R$ 30:", caros_com_desconto)

# (D)
total_compra = precos_com_desconto.sum()
print(total_compra)
'''

#Questão 04
'''
import numpy as np

temperaturas = np.array([22, 25, 19, 30, 28, 21]) 

# (A)
media = temperaturas.mean() 
print("Média:", media)

# (B)
acima_media = temperaturas[temperaturas > media]
print("Acima da média:", acima_media)

# (C)
fahrenheit = temperaturas * 9/5 + 32
print("Em Fahrenheit:", fahrenheit)
'''