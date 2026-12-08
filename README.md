# Python Diagonal Difference

[English](#english) | [Italiano](#italiano)

## English

A small Python exercise for calculating the absolute difference between the sums of a square matrix's diagonals. It revises an incomplete attempt from [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas), based on HackerRank's [Diagonal Difference](https://www.hackerrank.com/challenges/diagonal-difference/problem) challenge. The code here is a revised implementation.

### Usage

Python 3 is required; no third-party packages are needed. Pass a non-empty square matrix of integers as JSON:

```bash
python3 diagonal.py '[[2,4,1],[9,3,7],[6,0,8]]'
# 3
```

The result is the absolute difference between `2 + 3 + 8` and `1 + 3 + 6`. Invalid JSON, non-square matrices, empty matrices and non-integer values produce an error.

## Italiano

Un piccolo esercizio Python per calcolare la differenza assoluta tra le somme delle diagonali di una matrice quadrata. Rivede un tentativo incompleto presente in [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas), basato sulla sfida [Diagonal Difference](https://www.hackerrank.com/challenges/diagonal-difference/problem) di HackerRank. Il codice qui è un'implementazione rivista.

### Utilizzo

È necessario Python 3; non servono pacchetti di terze parti. Inserire una matrice quadrata non vuota di interi in formato JSON:

```bash
python3 diagonal.py '[[2,4,1],[9,3,7],[6,0,8]]'
# 3
```

Il risultato è la differenza assoluta tra `2 + 3 + 8` e `1 + 3 + 6`. JSON non valido, matrici non quadrate o vuote e valori non interi producono un errore.
