##
## EPITECH PROJECT, 2023
## B-MAT-400-TLS-4-1-201yams-mickael1.peireto
## File description:
## full_calculation
##

from coef_binomial import binomial_probability

def rec_loop_chance(need_three, need_two):
    total = 0
    if need_three > 0:
        total += rec_loop_chance(need_three - 1, need_two)
    if need_two > 0:
        total += rec_loop_chance(need_three, need_two - 1)
    if need_three == 0 and need_two == 0:
        return (1 + total)
    return total


# @brief find the number of combination that end up in a full
# @param the number already of the expected full (3)
# @param the number already of the expected full of (2)
# @return the total number of different cases that end up in full
def get_chance(already_good, already_good2):
    total_chance = rec_loop_chance((3 - already_good), (2 - already_good2))
    return total_chance




# @brief Function to calculate the probability of a full and display it
# @param dice_list List of the dice
# @param expected Expected value for the three of a kind
# @param expected2 Expected value for the pair
# @return nothing
def full(dice_list, expected, expected2):
    already_good = 0
    already_good2 = 0
    already_bad = 0
    not_thrown = 0

    for i in range(0, 5):
        if dice_list[i] == expected:
            already_good += 1
        elif dice_list[i] == expected2:
            already_good2 += 1
        elif dice_list[i] == "0":
            not_thrown += 1
        else:
            already_bad += 1
    if already_good == 3 and already_good2 == 2:
        print("Chances to get a " + expected + " full of " + expected2 + ": 100.00%")
        return()
    if already_good > 3:
        not_thrown += already_good - 3
        already_good = 3
    if already_good2 > 2:
        not_thrown += already_good2 - 2
        already_good2 = 2
    total_outcome = 6 ** (5 - (already_good + already_good2))
    chance = get_chance(already_good, already_good2)
    proba = chance / total_outcome
    print("Chances to get a " + expected + " full of " + expected2 + ": " + str(round(proba * 100, 2)) + "%")
    return()
