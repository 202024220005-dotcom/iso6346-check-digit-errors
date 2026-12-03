# Erros não detectados pelo dígito de controle da ISO 6346

Script em Python que verifica, de forma exaustiva, quais erros de registro o dígito de controle dos códigos de contêiner (norma ISO 6346, aritmética módulo 11) detecta e quais não detecta.

Material suplementar do artigo *Por que o contêiner tem um dígito a mais? Aritmética modular e detecção de erros no código de identificação de contêineres*, submetido à revista Professor de Matemática Online (PMO/SBM).

## Autores

- Mateus Mendes Magela — Instituto Federal do Espírito Santo (Ifes) — [ORCID 0000-0003-1834-5720](https://orcid.org/0000-0003-1834-5720)
- Pedro Paulo Zucarato — Instituto Federal do Espírito Santo (Ifes) — [ORCID 0009-0008-3031-4920](https://orcid.org/0009-0008-3031-4920)
- Erivelto Fioresi de Sousa — Instituto Federal do Espírito Santo (Ifes) — [ORCID 0000-0002-0470-1926](https://orcid.org/0000-0002-0470-1926)

## Como executar

Requer apenas Python 3, sem bibliotecas externas:

```bash
python3 verificacao_iso6346.py
```

## Resultados

| Classe de erro | Casos examinados | Não detectados |
|---|---|---|
| Substituição de um algarismo do número de série | 540 | 0 |
| Transposição de algarismos adjacentes do número de série | 450 | 0 |
| Substituição de uma letra por outra (pares de letras) | 325 | 22 |
| Troca de posição entre dois algarismos quaisquer do número de série | 1.350 | 0 |
| Troca entre os pares de algarismos das posições 5–6 e 9–10 | 9.900 | 810 (8,2%) |

A saída completa está em [`resultados.txt`](resultados.txt).

---

**English summary.** Exhaustive check of which recording errors the ISO 6346 container check digit (modulo 11) fails to detect. All single-digit substitutions and adjacent transpositions in the serial number are detected; 22 letter pairs whose values are congruent modulo 11 and 810 of 9,900 swaps between the digit pairs at positions 5–6 and 9–10 are not.

## Licença

MIT.
