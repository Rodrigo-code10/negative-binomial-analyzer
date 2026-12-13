import math

def BinNeg_Igual(r, p, k):
    if r < 1 or not 0 < p <= 1:
        return 0
    
    if k < r:
        return 0

    if p == 1:
        return 1.0 if k == r else 0.0

    # Cálculo logarítmico para evitar OverflowError con r y k grandes
    log_comb = math.lgamma(k) - math.lgamma(r) - math.lgamma(k - r + 1)
    log_prob = log_comb + r * math.log(p) + (k - r) * math.log(1 - p)
    return math.exp(log_prob)
    
    #return (math.comb((k-1),(r-1))) * (p**r) * (1-p)**(k-r)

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

    valor = 0.0
    for i in range(inicio, fin + 1):
        valor += BinNeg_Igual(r, p, i)

    if op in (2, 3):
        valor = 1.0 - valor

    return max(0.0, min(1.0, valor))
    #return valor

def BinNeg_Intervalo(op, r, p, k1, k2):
    if r < 1 or not 0 < p <= 1:
        return 0

    if op not in (0, 1, 2, 3):
        return 0

    if k1 > k2:
        return 0

    if k1 == k2:
        return BinNeg_Igual(r, p, k1) if op == 0 else 0

    if op == 0:     # k1 <= X <= k2
        return BinNeg_Operandos(1, r, p, k2) - BinNeg_Operandos(0, r, p, k1)
    elif op == 1:   # k1 < X < k2
        return BinNeg_Operandos(0, r, p, k2) - BinNeg_Operandos(1, r, p, k1)
    elif op == 2:   # k1 < X <= k2
        return BinNeg_Operandos(1, r, p, k2) - BinNeg_Operandos(1, r, p, k1)
    elif op == 3:   # k1 <= X < k2
        return BinNeg_Operandos(0, r, p, k2) - BinNeg_Operandos(0, r, p, k1)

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
#r = 3
#p = 0.5
#k1 = 3
#k2 = 6

#print(" BINOMIAL NEGATIVA ")

# Probabilidad exacta
#print(f"P(X = {k1}):", BinNeg_Igual(r, p, k1))

# Probabilidades acumuladas y complementarias
#print(f"P(X < {k1}):", BinNeg_Operandos(0, r, p, k1))
#print(f"P(X <= {k1}):", BinNeg_Operandos(1, r, p, k1))
#print(f"P(X > {k1}):", BinNeg_Operandos(2, r, p, k1))
#print(f"P(X >= {k1}):", BinNeg_Operandos(3, r, p, k1))

#print("Intervalo cerrado:", BinNeg_Intervalo(0, r, p, k1, k2))
#print("Intervalo abierto:", BinNeg_Intervalo(1, r, p, k1, k2))
#print("Semiabierto izquierdo:", BinNeg_Intervalo(2, r, p, k1, k2))
#print("Semiabierto derecho:", BinNeg_Intervalo(3, r, p, k1, k2))

#print("\n ESTADÍSTICOS ")
#print("Media:", media(r, p))
#print("Varianza:", varianza(r, p))
#print("Desviación estándar:", math.sqrt(varianza(r, p)))
#print("Asimetría:", alfa_3(r, p))
#print("Curtosis:", alfa_4(r, p))