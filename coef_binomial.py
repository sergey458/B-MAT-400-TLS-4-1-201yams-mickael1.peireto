##
## EPITECH PROJECT, 2023
## B-MAT-400-TLS-4-1-201yams-mickael1.peireto
## File description:
## coef_binomial
##

from math import factorial as f

def coef_binomial(n, k):
    return f(n) / (f(k) * f(n - k))
