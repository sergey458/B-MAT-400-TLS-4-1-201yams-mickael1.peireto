##
## EPITECH PROJECT, 2023
## B-MAT-400-TLS-4-1-201yams-mickael1.peireto
## File description:
## four_calcultation
##

from math import factorial as f
from coef_binomial import coef_binomial

def four(dice_list, expected):
    already_good = 0
    already_bad = 0
    not_thrown = 0

    for i in range(0, 5):
        if dice_list[i] == expected:
            already_good += 1
        elif dice_list[i] == "0":
            not_thrown += 1
        else:
            already_bad += 1
    if already_good >= 4:
        print("Chances to get a " + expected + " four-of-a-kind: 100.00%")
    else:
        chance = 1
        p = 1 / 6
        i = 0
        while i < not_thrown + already_bad:
            n = (not_thrown + already_bad)
            k = 4 - (already_good + i)
            c_binomial = coef_binomial(not_thrown + already_bad, 4 - already_good) ##coef_binomial(n, k)
            chance *= c_binomial * p ** k * (1-p) ** (n-k) ##c_binomial * p^k * (1-p)^(n-k)
            i += 1
        print("Chances to get a " + expected + " four-of-a-kind: " + str(round(chance * 100, 2)) + "%")
    return()
