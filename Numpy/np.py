import numpy as np 

#array 1d tipo float, se nao passar detecta automatico
vetor1 = np.array([1, 2, 3, 4], dtype = np.float64)

#alterar tipo
arr_int = vetor1.astype(np.int64)

print(f'formato do vetor: {vetor1.shape}')
print(f'dimensoes do vetor {vetor1.ndim}')
print(f'tamanho do vetor: {vetor1.size}')

vetor2 = np.array([[1, 2, 3, 4], [4, 5, 6, 7]])

print(f'formato do vetor: {vetor2.shape}')
print(f'dimensoes do vetor {vetor2.ndim}')
print(f'tamanho do vetor: {vetor2.size}')

#criando um array 3d(tensor) com np.arange
#                 profundidade, linhas, colunas)
vetor3d = np.arange(24).reshape(4, 3, 2)

print(vetor3d)
print(f'formato do vetor: {vetor3d.shape}')
print(f'dimensoes do vetor {vetor3d.ndim}')
print(f'tamanho do vetor: {vetor3d.size}')

# array 4d                       (2 blocos, 3 "planos", 4 linhas, 5 colunas)
tensor_4d = np.arange(120).reshape(2, 3, 4, 5)
print(tensor_4d)

# fatiamento

maior_10 = tensor_4d[tensor_4d > 10]
print(maior_10)

# resultado com linha indice par e coluna indice impar
matrizz = np.arange(25).reshape(5, 5)
resultado = matrizz[::2, 1::2]
print(resultado)

# ================= operaçoes matematicas ==================#

precos = np.array([10, 20, 30])
desconto_90 = precos * 0.90
print(desconto_90)
raiz_quadrada = np.sqrt(precos)
print(raiz_quadrada)

# ========= agregaçoes estatisticas ========= #
print(f"matrizz: {matrizz}")

print(f"media: {matrizz.mean():.2f}")
print(f"maximo: {matrizz.max():.2f}")
print(f"minimo: {matrizz.min():.2f}")
print(f"soma: {matrizz.sum():.2f}")

print(f"media por aluno(linha): {matrizz.mean(axis = 1).round(2)}") #arredonda para duas casas decimais
print(f"media por prova(coluna): {matrizz.mean(axis = 0).round(2)}") #arredonda para duas casas decimais

# ==== matrizes ==== #

matriz2 = np.arange(12).reshape(3, 4)
outra_matriz = np.arange(4).reshape(1, 4)
matriz_3 = np.arange(4).reshape(1, 4)
soma = matriz2 + outra_matriz
print(matriz_3)
matriz_arrumada = matriz_3.reshape(4, 1)
print(matriz2)
print(matriz_arrumada)
soma2 = matriz2 + matriz_3
print(soma2)

# transpondo a matriz(trocando linha por coluna(Pivo))
matriz_transposta = matriz2.T
print(matriz_transposta)

# achatando matriz para 1d
array_achatado = matriz_transposta.flatten()
print(array_achatado)

# produto de matrizes (matricial)
matriz_um = np.arange(9).reshape(3, 3)
matriz_dois = np.arange(9, 18).reshape(3, 3)
print(matriz_dois)
result_produto = matriz_um @ matriz_dois
# result_produto = np.dot(matriz_um, matriz_dois)
print(result_produto)

# produto normal entre matrizes
r = matriz_um * matriz_dois
print(r)