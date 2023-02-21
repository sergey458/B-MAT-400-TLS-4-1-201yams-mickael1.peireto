##
## EPITECH PROJECT, 2023
## B-MAT-400-TLS-4-1-201yams-mickael1.peireto
## File description:
## coef_binomial
##

from math import pow as power

# @brief Function to calculate the factorial of a number
# @param fact Number to calculate the factorial
# @return Factorial of the number
def factoriel(fact):
    if fact == 0:
        return 1
    else:
        return fact * factoriel(fact - 1)

# @brief Function to calculate the binomial coefficient
# @param n Number of trials
# @param k Number of successes
# @return Binomial coefficient
def binomial(n, k):
    coef = 1
    for i in range(1, k+1):
        coef *= (n - i + 1)
        coef /= i
    return coef

## @brief Function to calculate the probability of a binomial distribution
## @param k Number of successes
## @param n Number of trials
## @param s Probability of success
## @return Probability of the binomial distribution
def binomial_probability(k, n, p):
    s = power(p, k) * power(1-p, n-k) * binomial(n, k)
    return s
