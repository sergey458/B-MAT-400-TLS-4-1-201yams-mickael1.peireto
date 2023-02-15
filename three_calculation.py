##
## EPITECH PROJECT, 2023
## B-MAT-400-TLS-4-1-201yams-mickael1.peireto
## File description:
## three_calculation
##

from coef_binomial import binomial_probability

# @brief Function to calculate the probability of a three of a kind and display it
# @param dice_list List of the dice
# @param expected Expected value
# @return nothing
def three(dice_list, expected):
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

    proba = 0
    if already_good >= 3:
        print("Chances to get a " + expected + " three-of-a-kind: 100.00%")
        return()
    for j in range(1, 6 - already_good):
        if j + already_good < 3:
            pass
        else:
            proba += binomial_probability(j, (5 - already_good), 1/6)
    print("Chances to get a " + expected + " three-of-a-kind: " + str(round(proba * 100, 2)) + "%")
    return()
