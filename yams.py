##
## EPITECH PROJECT, 2023
## B-MAT-400-TLS-4-1-201yams-mickael1.peireto
## File description:
## yams
##

import sys
from pair_calculation import pair as paire
from three_calculation import three as brelan
from full_calculation import full as full
from suite_calculation import straight as suite
from four_calculation import four as carre
from yams_calculation import yams as yams


def print_help():
    print("USAGE")
    print("\t./201yams d1 d2 d3 d4 d5 c")
    print("")
    print("DESCRIPTION")
    print("\td1\tvalue of the first die (0 if not thrown)")
    print("\td2\tvalue of the second die (0 if not thrown)")
    print("\td3\tvalue of the third die (0 if not thrown)")
    print("\td4\tvalue of the fourth die (0 if not thrown)")
    print("\td5\tvalue of the fifth die (0 if not thrown)")
    print("\tc\texpected combination")

def print_error_message(error_code):
    if error_code == 2:
        print("ERROR: arg number")
    elif error_code == 3:
        print("ERROR: arg not digit")
    elif error_code == 4:
        print("ERROR: arg not in range")
    elif error_code == 5:
        print("ERROR: arg not command")
    elif error_code == 0:
        print("", end="")


def errorhandling():
    list = ["pair_", "three_", "four_", "straight_", "yams_"]
    list_nb = ["1", "2", "3", "4", "5", "6"]
    special = "full_"
    if len(sys.argv) >= 2 and sys.argv[1] == "-h":
        print_help()
        return (0)
    if len(sys.argv) != 7:
        return (2)
    for i in range(1, 6):
        if sys.argv[i].isdigit() is False:
            return (3)
        if int(sys.argv[i]) < 0 or int(sys.argv[i]) > 6:
            return (4)
    for i in list:
        for j in list_nb:
            if i == "straight_":
                if sys.argv[6] == i + j:
                    if int(j) >= 5:
                        return (1)
                    else:
                        return (4)
            elif sys.argv[6] == i + j:
                return (1)
    for i in list_nb:
        for j in list_nb:
            if i == j:
                pass
            elif sys.argv[6] == special + i + "_" + j:
                return (1)
    return (5)


def main_yams(dice_list, expected):
    if expected.startswith("pair_"):
        paire(dice_list, expected.split("_")[1])
    elif expected.startswith("three_"):
        brelan(dice_list, expected.split("_")[1])
    elif expected.startswith("four_"):
        carre(dice_list, expected.split("_")[1])
    elif expected.startswith("full_"):
        full(dice_list, expected.split("_")[1], expected.split("_")[2])
    elif expected.startswith("straight_"):
        suite(dice_list, expected.split("_")[1])
    else:
        yams(dice_list, expected.split("_")[1])

def list_dice():
    dice_list = []
    for i in range(1, 6):
        dice_list.append(sys.argv[i])
    return (dice_list)

def main():
    result_error_handling = errorhandling()
    if result_error_handling != 1:
        print_error_message(result_error_handling)
        return (result_error_handling)
    main_yams(list_dice(), sys.argv[6])
    return (0)

exit (main())
