##
## EPITECH PROJECT, 2023
## B-MAT-400-TLS-4-1-201yams-mickael1.peireto
## File description:
## yams_calculation
##

def yams(dice_list, expected):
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
    if already_good == 5:
        print("Chances to get a " + expected + " yams: 100.00%")
    else:
        chance = 1.00
        range_cnt = not_thrown + already_bad
        for i in range(0, range_cnt):
            chance *= 1 / 6
        print("Chances to get a " + expected + " yams: " + str(round(chance * 100, 2)) + "%")
