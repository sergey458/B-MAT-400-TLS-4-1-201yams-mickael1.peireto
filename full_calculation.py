##
## EPITECH PROJECT, 2023
## B-MAT-400-TLS-4-1-201yams-mickael1.peireto
## File description:
## full_calculation
##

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
