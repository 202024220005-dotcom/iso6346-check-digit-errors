"""Verificação exaustiva das classes de erro do dígito de controle da ISO 6346.

Reproduz os números da Tabela 4 do artigo. Execução: python3 verificacao_iso6346.py
"""
import itertools
import string

# Valores das letras: começam em 10 e omitem os múltiplos de 11
VALOR = {}
v = 10
for letra in string.ascii_uppercase:
    if v % 11 == 0:
        v += 1
    VALOR[letra] = v
    v += 1

PESO = [2 ** i for i in range(10)]  # posições 1 a 10


def digito_controle(codigo):
    """Dígito de controle dos 10 primeiros caracteres (resto 10 vira 0)."""
    s = sum((VALOR[c] if c.isalpha() else int(c)) * PESO[i] for i, c in enumerate(codigo[:10]))
    return s % 11 % 10


SERIE = range(4, 10)  # índices das posições 5 a 10 (número de série)

# 1) Substituição de um algarismo do número de série
casos = [(i, x, y) for i in SERIE for x in range(10) for y in range(10) if x != y]
nao = [c for c in casos if (c[2] - c[1]) * PESO[c[0]] % 11 == 0]
print("Substituição de um algarismo:", len(casos), "casos,", len(nao), "não detectados")

# 2) Transposição de algarismos adjacentes do número de série
casos = [(i, x, y) for i in range(4, 9) for x in range(10) for y in range(10) if x != y]
nao = [c for c in casos if (PESO[c[0]] - PESO[c[0] + 1]) * (c[2] - c[1]) % 11 == 0]
print("Transposição adjacente:", len(casos), "casos,", len(nao), "não detectados")

# 3) Substituição de uma letra por outra (pares não ordenados)
pares = list(itertools.combinations(string.ascii_uppercase, 2))
nao = [p for p in pares if (VALOR[p[0]] - VALOR[p[1]]) % 11 == 0]
print("Substituição de letras:", len(pares), "pares,", len(nao), "não detectados:", nao)

# 4) Troca do par das posições 5-6 (a, b) com o par das posições 9-10 (c, d)
casos = [t for t in itertools.product(range(10), repeat=4) if t[:2] != t[2:]]
nao = [(a, b, c, d) for a, b, c, d in casos if ((a - c) + 2 * (b - d)) % 11 == 0]
print("Troca de pares 5-6 / 9-10:", len(casos), "casos,", len(nao), "não detectados",
      f"({100 * len(nao) / len(casos):.1f}%)")

# Exemplos de Kiogora et al. (2024)
for c in ("CFMU511704", "MRKU953040", "MRUU953040", "SUDU307007", "SUDU077030"):
    print(c, "-> dígito de controle", digito_controle(c))
