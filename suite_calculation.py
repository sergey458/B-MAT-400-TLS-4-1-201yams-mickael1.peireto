##
## EPITECH PROJECT, 2023
## B-MAT-400-TLS-4-1-201yams-mickael1.peireto
## File description:
## suite_calculation
##

from coef_binomial import factoriel

def straight(dice_list, expected):
    already_good = 0
    already_bad = 0
    j = 0

    for i in range (len(dice_list)):
        if dice_list[i] == "0":
            already_bad += 1
        elif dice_list[i] == "1" and expected == "6":
            already_bad += 1
        elif dice_list[i] == "6" and expected == "5":
            already_bad += 1
        else:
            j = 0
            bad = 0
            while j < i:
                if dice_list[i] == dice_list[j]:
                    already_bad += 1
                    bad = 1
                j += 1
            if bad == 0:
                already_good += 1
    if already_good == 5:
        print("Chances to get a " + expected + " straight: 100.00%")
        return()
    
    fact = factoriel(5 - already_good) 
    total_outcome = 6 ** (5 - already_good)
    proba = fact / total_outcome
    print("Chances to get a " + expected + " straight: " + str(round(proba * 100, 2)) + "%")

    return
