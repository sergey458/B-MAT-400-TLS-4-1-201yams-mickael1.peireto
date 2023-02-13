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
import math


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


def errorhandling():
    if len(sys.argv) >= 2 and sys.argv[1] == "-h":
        print_help()
        return (0)
    if len(sys.argv) != 7:
        return (84)
    return (1)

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
    print(dice_list)
    return (dice_list)

def main():
    result_error_handling = errorhandling()
    if result_error_handling != 1:
        return (result_error_handling)
    main_yams(list_dice(), sys.argv[6])
    return (0)

exit (main())
