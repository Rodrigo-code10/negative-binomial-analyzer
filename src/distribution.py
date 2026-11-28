import math

def BinNeg_igual(r, p, k):
    if r < 1 or not 0 < p <= 1:
        return 0
    
    if k < r:
        return 0
    
    return (math.comb((k-1),(r-1))) * (p**r) * (1-p)**(k-r)

# Valores de operando
# 0 - x < k
# 1 - x <= k
# 2 - x > k
# 3 - x >= k

def BinNeg_Operandos(op, r, p, k):
    if r < 1 or not 0 < p <= 1:
        return 0

    if op not in (0, 1, 2, 3):
        return 0

    inicio = r
    fin = k if op in (1, 2) else k - 1

    valor = 0
    for i in range(inicio, fin + 1):
        valor += BinNeg_igual(r, p, i)

    if op in (2, 3):
        valor = 1 - valor

    return valor

def media(r, p):
    return r / p

def varianza(r, p):
    return (r * (1-p)) / (p**2)

def desv_estandar(r, p):
    return math.sqrt(varianza(r, p))

def alfa_3(r, p):
    if (p == 1):
        print("La asimetría no está definida cuando p = 1")
        return None
    return (2-p) / math.sqrt(r * (1-p))

def alfa_4(r, p):
    if (p == 1):
        print("La curtosis no está definida cuando p = 1")
        return None
    return 3 + (p**2 / (r * (1-p)) ) + 6/r


######### PRUEBAS #############
# Parámetros de prueba
r = 3
p = 0.5
k = 2

print(" BINOMIAL NEGATIVA ")

# Probabilidad exacta
print(f"P(X = {k}):", BinNeg_igual(r, p, k))

# Probabilidades acumuladas y complementarias
print(f"P(X < {k}):", BinNeg_Operandos(0, r, p, k))
print(f"P(X <= {k}):", BinNeg_Operandos(1, r, p, k))
print(f"P(X > {k}):", BinNeg_Operandos(2, r, p, k))
print(f"P(X >= {k}):", BinNeg_Operandos(3, r, p, k))

print("\n ESTADÍSTICOS ")
print("Media:", media(r, p))
print("Varianza:", varianza(r, p))
print("Desviación estándar:", math.sqrt(varianza(r, p)))
print("Asimetría:", alfa_3(r, p))
print("Curtosis:", alfa_4(r, p))