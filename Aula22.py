import pandas as pd
import numpy as np
# Dados fornecidos
dados = {
'vendas': [10, 15, 20, 25, 30, 35, 40, 45, 50, 55],
'custos': [5, 8, 12, 18, 22, 28, 32, 38, 42, 48]
 }
df = pd.DataFrame(dados)
arrV = np.array([10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
arrC = np.array([5, 8, 12, 18, 22, 28, 32, 38, 42, 48])

# MÉDIA de vendas
média_vendas=df['vendas'].mean()
print("A média de vendas é : ",média_vendas)
print ("===========================================================")


# MÉDIA de custos
média_custos=df['custos'].mean()
print("A média de custos é : ",média_custos)
print ("===========================================================")


# MÉDIA de vendas através da biblioteca Numpy (q usa array)
média_vendas_N = np.mean (arrV)
print("A média de vendas usando a biblioteca Numpy é : ",média_vendas_N)
print ("===========================================================")


# MÉDIA de custos através da biblioteca Numpy (q usa array)
média_custos_N = np.mean (arrC)
print("A média de custos usando a biblioteca Numpy é : ",média_custos_N)
print ("===========================================================")


# VARIÂNCIA  POPULACIONAL

# VARIÂNCIA POPULACIONAL de vendas
VariânciaPop_vendas=df['vendas'].var(ddof=0)
print("A variância populacional de vendas é : ",VariânciaPop_vendas)
print ("===========================================================")


# VARIÂNCIA POPULACIONAL de vendas através da biblioteca Numpy (q usa array)
VariânciaPop_vendas_N = np.var(arrV)
print("A variância populacional de vendas usando a biblioteca Numpy é : ",VariânciaPop_vendas_N)
print ("===========================================================")


# VARIÂNCIA POPULACIONAL de custos
VariânciaPop_custos=df['custos'].var(ddof=0)
print("A variância populacional de custos é : ",VariânciaPop_custos)
print ("===========================================================")


# VARIÂNCIA POPULACIONAL de vendas através da biblioteca Numpy (q usa array)
VariânciaPop_custos_N = np.var(arrC)
print("A variância populacional de custos usando a biblioteca Numpy é : ",VariânciaPop_custos_N)
print ("===========================================================")


# VARIÂNCIA  AMOSTRAL

# VARIÂNCIA AMOSTRAL de vendas
VarAmostr_vendas=df['vendas'].var(ddof=1)
print("A variância amostral de vendas é : ",VarAmostr_vendas)
print ("===========================================================")


# VARIÂNCIA AMOSTRAL de vendas através da biblioteca Numpy (q usa array)
VarAmostr_vendasN=np.var(arrV,ddof=1)
print("A variância amostral de vendas usando a biblioteca Numpy é : ",VarAmostr_vendasN)
print ("===========================================================")


# VARIÂNCIA AMOSTRAL de custos
VarAmostr_custos=df['custos'].var(ddof=1)
print("A variância amostral de custos é : ",VarAmostr_custos)
print ("===========================================================")


# VARIÂNCIA AMOSTRAL de custos através da biblioteca Numpy (q usa array)
VarAmostr_custosN=np.var(arrC,ddof=1)
print("A variância amostral de custos usando a biblioteca Numpy é : ",VarAmostr_custosN)
print ("===========================================================")



# DESVIO PADRÃO POPULACIONAL


# ********************************************************************************************
# DESVIO PADRÃO POPULACIONAL de vendas
DesvPadr_Pop_vendas=df['vendas'].std(ddof=0)
print("O Desvio Padrão populacional de vendas é : ",DesvPadr_Pop_vendas)
print ("===========================================================")


# DESVIO PADRÃO POPULACIONAL de vendas através da biblioteca Numpy (q usa array)
DesvPadr_Pop_vendas_N = np.std(arrV)
print("O Desvio Padrão populacional de vendas usando a biblioteca Numpy é : ",DesvPadr_Pop_vendas_N)
print ("===========================================================")


# DESVIO PADRÃO POPULACIONAL de custos
DesvPadr_Pop_custos=df['custos'].std(ddof=0)
print("O Desvio Padrão populacional de custos é : ",DesvPadr_Pop_custos)
print ("===========================================================")


# DESVIO PADRÃO POPULACIONAL de custos através da biblioteca Numpy (q usa array)
DesvPadr_Pop_custos_N = np.std(arrC)
print("A variância populacional de custos usando a biblioteca Numpy é : ",DesvPadr_Pop_custos_N)
print ("===========================================================")


# ********************************************************************************************
# DESVIO PADRÃO AMOSTRAL


# DESVIO PADRÃO AMOSTRAL de vendas
DesvPadr_Amostr_vendas=df['vendas'].std(ddof=1)
print("O Desvio Padrão amostral de vendas é : ",DesvPadr_Amostr_vendas)
print ("===========================================================")


# DESVIO PADRÃO AMOSTRAL de vendas através da biblioteca Numpy (q usa array)
DesvPadr_Amostr_vendas_N = np.std(arrV,ddof=1)
print("O Desvio Padrão amostral de vendas usando a biblioteca Numpy é : ",DesvPadr_Amostr_vendas_N)
print ("===========================================================")


# DESVIO PADRÃO AMOSTRAL de custos
DesvPadr_Amostr_custos=df['custos'].std(ddof=1)
print("O Desvio Padrão amostral de custos é : ",DesvPadr_Amostr_custos)
print ("===========================================================")


# DESVIO PADRÃO AMOSTRAL de custos através da biblioteca Numpy (q usa array)
DesvPadr_Amostr_custos_N = np.std(arrC,ddof=1)
print("O Desvio Padrão amostral de custos usando a biblioteca Numpy é : ",DesvPadr_Amostr_custos_N)
print ("===========================================================")



# COEFICIENTE DE VARIAÇÃO POPULACIONAL


# ********************************************************************************************
# COEFICIENTE DE VARIAÇÃO POPULACIONAL de vendas


# OBSERVAÇÃO IMPORTANTE: Pelo Pandas (Dataframe) a fórmula do coef de var "puxa" o valor do DP amostral, mas o Numpy puxa o DP populac.
# Então, para obtermos resultados iguais usando cada uma das bibliotecas, devemos informar q o DP do Pandas será o populacional (colocar ddof=0). 
# Ou, se quisermos calcular o CV amostral, deixar o DP amostral ( q é o std() ) pelo Pandas , e definir q é o DP amostral pelo Numpy (colocar ddof=1 depois do array)


CV_Pop_vendas= (df['vendas'].std(ddof=0) / df['vendas'].mean()) * 100

# Coloquei ddof=0 como parâmetro do std para definir q o DP é o populacional. Se tivesse deixado sem parâmetro, ele pegaria o DP amostral.

print("O Coeficiente de Variação populacional de vendas é : ",CV_Pop_vendas)
print ("===========================================================")


# COEFICIENTE DE VARIAÇÃO POPULACIONAL de vendas através da biblioteca Numpy (q usa array)
CV_Pop_vendas_N = (np.std(arrV) / np.mean(arrV)) * 100
print("O Coeficiente de Variação populacional de vendas usando a biblioteca Numpy é : ",CV_Pop_vendas_N)
print ("===========================================================")


# COEFICIENTE DE VARIAÇÃO POPULACIONAL de custos
CV_Pop_custos=(df['custos'].std(ddof=0) / df['custos'].mean()) * 100
print("O Coeficiente de Variação populacional de custos é : ",CV_Pop_custos)
print ("===========================================================")


# COEFICIENTE DE VARIAÇÃO POPULACIONAL de custos através da biblioteca Numpy (q usa array)
CV_Pop_custos_N = (np.std(arrC) / np.mean(arrC)) * 100
print("O Coeficiente de Variação populacional de custos usando a biblioteca Numpy é : ",CV_Pop_custos_N)
print ("===========================================================")





# COEFICIENTE DE VARIAÇÃO AMOSTRAL


# ********************************************************************************************
# COEFICIENTE DE VARIAÇÃO AMOSTRAL de vendas


# OBSERVAÇÃO IMPORTANTE: Pelo Pandas (Dataframe) a fórmula do coef de var "puxa" o valor do DP amostral, mas o Numpy puxa o DP populac.
# Então, para obtermos resultados iguais usando cada uma das bibliotecas, devemos informar q o DP do Pandas será o populacional (colocar ddof=0). 
# Ou, se quisermos calcular o CV amostral, deixar o DP amostral ( q é o std() ) pelo Pandas , e definir q é o DP amostral pelo Numpy (colocar ddof=1 depois do array)


CV_Amostr_vendas= (df['vendas'].std() / df['vendas'].mean()) * 100

# Deixei std sem parâmetro, para ele pegar o DP amostral.

print("O Coeficiente de Variação amostral de vendas é : ",CV_Amostr_vendas)
print ("===========================================================")


# COEFICIENTE DE VARIAÇÃO AMOSTRAL de vendas através da biblioteca Numpy (q usa array)
# Preciso colocar ddof=1 para ele entender q tem q pegar o Desvio Padrão amostral. Senão, ele pega o populacional.

CV_Amostr_vendas_N = (np.std(arrV,ddof=1) / np.mean(arrV)) * 100
print("O Coeficiente de Variação amostral de vendas usando a biblioteca Numpy é : ",CV_Amostr_vendas_N)
print ("===========================================================")


# COEFICIENTE DE VARIAÇÃO AMOSTRAL de custos
CV_Amostr_custos=(df['custos'].std() / df['custos'].mean()) * 100
print("O Coeficiente de Variação amostral de custos é : ",CV_Amostr_custos)
print ("===========================================================")


# COEFICIENTE DE VARIAÇÃO AMOSTRAL de custos através da biblioteca Numpy (q usa array)
CV_Amostr_custos_N = (np.std(arrC,ddof=1) / np.mean(arrC)) * 100
print("O Coeficiente de Variação populacional de custos usando a biblioteca Numpy é : ",CV_Amostr_custos_N)
print ("===========================================================")


# ********************************************************************************************
#                               BOX PLOT  
# ********************************************************************************************


# Calculando os Quartis DE VENDAS
q1_vendas = np.percentile(arrV, 25)
# q2 = np.percentile(dados, 50) # Mediana
# q3 = np.percentile(dados, 75)
# Encontrando o IQR
# iqr = q3 - q1
# # limite superior
# Q3 +1.5 * IQR

print ("===========================================================")
print ("=================QUARTIS DE VENDAS==========================================")
print ("O primeiro quartil de vendas é : ", q1_vendas)


# ********************************************************************************************
#                               CÁLCULO DA DISTÂNCIA
# ********************************************************************************************


# CÁLCULO DA DISTÂNCIA POPULAC REF A DADOS DE VENDAS
Distância_Vendas = VariânciaPop_vendas / (média_vendas ** 2)

# Observação importante:  **2 DA LINHA ACIMA INDICA q deve elevar "média_vendas" ao quadrado

Distância_percentual_Vendas = Distância_Vendas * 100 

print ("=========================== DISTÂNCIA ================================")
print ("A distância Pop (variável vendas) é : ",Distância_Vendas)
print ("A distância Pop % (variável vendas) é : ",Distância_percentual_Vendas)
print ("===========================================================")


# CÁLCULO DA DISTÂNCIA POPULAC REF A DADOS DE CUSTOS
Distância_Custos = VariânciaPop_custos / (média_custos ** 2)

# Observação importante:  **2 DA LINHA ACIMA INDICA q deve elevar "média_vendas" ao quadrado

Distância_percentual_Custos = Distância_Custos * 100 

print("A distância Pop (variável custos) é : ",Distância_Custos)
print("A distância Pop % (variável custos) é : ",Distância_percentual_Custos)
print ("===========================================================")



# ********************************************************************************************
#  BOX PLOT  - VIDE ACIMA (CÁLCULO ANTES DA DISTÂNCIA)
# ********************************************************************************************


