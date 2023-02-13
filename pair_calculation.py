##
## EPITECH PROJECT, 2023
## B-MAT-400-TLS-4-1-201yams-mickael1.peireto
## File description:
## pair_calculation
##

def pair(dice_list, expected):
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
    if already_good >= 2:
        print("Chances to get a " + expected + " pair: 100.00%")
    else:
        chance = 1.00
        range_cnt = not_thrown + already_bad
        ##Find the chance to get at least (2 - already_good) time the expected value out of range_cnt dice
        for i in range(0, range_cnt - already_good):
            chance *= range_cnt / 6
    return()
