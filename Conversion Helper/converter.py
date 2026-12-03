"""
This Program converts units

Author: Jon Yamamoto
Date: December 02 2026
"""



"""
 Takes user input for the type of unit then the beggining unit then the value then the result unit and returns them.
"""
from unittest import result


def user_input():

    type =input("What type of unit would you like to convert Length(L), Mass(M), or Temperature(T)? ")
    while type != "L" and type != "M" and type != "T":
        print("Invalid input. Please enter L, M, or T.")
        type = input("What type of unit would you like to convert Length(L), Mass(M), or Temperature(T)? ")
    if type == "L":
        Beginning_unit = input("What is the beginning unit? (inches(I), feet(F), yards(Y), miles(MI), millimeters(MM), centimeters(CM), meters(M), kilometers(KM)) ")
        while Beginning_unit != "I" and Beginning_unit != "F" and Beginning_unit != "Y" and Beginning_unit != "MI" and Beginning_unit != "MM" and Beginning_unit != "CM" and Beginning_unit != "M" and Beginning_unit != "KM":
            print("Invalid input. Please enter I, F, Y, MI, MM, CM, M, or KM.")
            Beginning_unit = input("What is the beginning unit? (inches(I), feet(F), yards(Y), miles(MI), millimeters(MM), centimeters(CM), meters(M), kilometers(KM)) ")
        value = float(input("What is the value you would like to convert? "))
        while value.is_integer() and value < 0:
                print("Invalid input. Please enter a positive value.")
                value = float(input("What is the value you would like to convert? "))
        result_unit = input("What is the result unit? (inches(I), feet(F), yards(Y), miles(MI), millimeters(MM), centimeters(CM), meters(M), kilometers(KM)) ")
        while result_unit != "I" and result_unit != "F" and result_unit != "Y" and result_unit != "MI" and result_unit != "MM" and result_unit != "CM" and result_unit != "M" and result_unit != "KM":
            print("Invalid input. Please enter I, F, Y, MI, MM, CM, M, or KM.")
            result_unit = input("What is the result unit? (inches(I), feet(F), yards(Y), miles(MI), millimeters(MM), centimeters(CM), meters(M), kilometers(KM)) ")
    if type == "M":
        Beginning_unit = input("What is the beginning unit? (ounces(O), pounds(P), tons(T), milligrams(MG), grams(G), kilograms(KG)) ")
        while Beginning_unit != "O" and Beginning_unit != "P" and Beginning_unit != "T" and Beginning_unit != "MG" and Beginning_unit != "G" and Beginning_unit != "KG":
            print("Invalid input. Please enter O, P, T, MG, G, or KG.")
            Beginning_unit = input("What is the beginning unit? (ounces(O), pounds(P), tons(T), milligrams(MG), grams(G), kilograms(KG)) ")
        value = float(input("What is the value you would like to convert? "))
        while value.is_integer() and value < 0:
            print("Invalid input. Please enter a positive value.")
            value = float(input("What is the value you would like to convert? "))
        result_unit = input("What is the result unit? (ounces(O), pounds(P), tons(T), milligrams(MG), grams(G), kilograms(KG)) ")
        while result_unit != "O" and result_unit != "P" and result_unit != "T" and result_unit != "MG" and result_unit != "G" and result_unit != "KG":
            print("Invalid input. Please enter O, P, T, MG, G, or KG.")
            result_unit = input("What is the result unit? (ounces(O), pounds(P), tons(T), milligrams(MG), grams(G), kilograms(KG)) ")
    if type == "T":
        Beginning_unit = input("What is the beginning unit? (Celsius(C), Fahrenheit(F), Kelvin(K)) ")
        while Beginning_unit != "C" and Beginning_unit != "F" and Beginning_unit != "K":
            print("Invalid input. Please enter C, F, or K.")
            Beginning_unit = input("What is the beginning unit? (Celsius(C), Fahrenheit(F), Kelvin(K)) ")
        value = float(input("What is the value you would like to convert? "))
        while value.is_integer() and value < 0:
                print("Invalid input. Please enter a positive value.")
                value = float(input("What is the value you would like to convert? "))
        result_unit = input("What is the result unit? (Celsius(C), Fahrenheit(F), Kelvin(K)) ")
        while result_unit != "C" and result_unit != "F" and result_unit != "K":
            print("Invalid input. Please enter C, F, or K.")
            result_unit = input("What is the result unit? (Celsius(C), Fahrenheit(F), Kelvin(K)) ")
    return type, value, Beginning_unit, result_unit

"""
This function converts units of measurement based on the type and units provided.

type: The type of unit to convert (L for length, M for mass, T for temperature)
value: The value to convert
Beginning_unit: The unit to convert from
result_unit: The unit to convert to

returns the converted value.
"""
def convert_units(type, value, Beginning_unit, result_unit):
    if type == "L":
        if Beginning_unit == "I":
            if result_unit == "F":
                result = value / 12
            elif result_unit == "Y":
                result = value / 36
            elif result_unit == "MI":
                result = value / 63360
            elif result_unit == "MM":
                result = value * 25.4
            elif result_unit == "CM":
                result = value * 2.54
            elif result_unit == "M":
                result = value * 0.0254
            elif result_unit == "KM":
                result = value * 0.0000254
        elif Beginning_unit == "F":
            if result_unit == "I":
                result = value * 12
            elif result_unit == "Y":
                result = value / 3
            elif result_unit == "MI":
                result = value / 5280
            elif result_unit == "MM":
                result = value * 304.8
            elif result_unit == "CM":
                result = value * 30.48
            elif result_unit == "M":
                result = value * 0.3048
            elif result_unit == "KM":
                result = value * 0.0003048
        if Beginning_unit == "Y":
            if result_unit == "I":
                result = value * 36
            elif result_unit == "F":
                result = value * 3
            elif result_unit == "MI":
                result = value / 1760
            elif result_unit == "MM":
                result = value * 914.4
            elif result_unit == "CM":
                result = value * 91.44
            elif result_unit == "M":
                result = value * 0.9144
            elif result_unit == "KM":
                result = value * 0.0009144
        if Beginning_unit == "MI":
            if result_unit == "I":
                result = value * 63360
            elif result_unit == "F":
                result = value * 5280
            elif result_unit == "Y":
                result = value * 1760
            elif result_unit == "MM":
                result = value * 1.609e+6
            elif result_unit == "CM":
                result = value * 160934
            elif result_unit == "M":
                result = value * 1609.34
            elif result_unit == "KM":
                result = value * 1.60934
        if Beginning_unit == "MM":
            if result_unit == "I":
                result = value / 25.4
            elif result_unit == "F":
                result = value / 304.8
            elif result_unit == "Y":
                result = value / 914.4
            elif result_unit == "MI":
                result = value / 1.609e+6
            elif result_unit == "CM":
                result = value / 10
            elif result_unit == "M":
                result = value / 1000
            elif result_unit == "KM":
                result = value / 1e+6
        if Beginning_unit == "CM":
            if result_unit == "I":
                result = value / 2.54
            elif result_unit == "F":
                result = value / 30.48
            elif result_unit == "Y":
                result = value / 91.44
            elif result_unit == "MI":
                result = value / 160934
            elif result_unit == "MM":
                result = value * 10
            elif result_unit == "M":
                result = value / 100
            elif result_unit == "KM":
                result = value / 100000
        if Beginning_unit == "M":
            if result_unit == "I":
                result = value / 0.0254
            elif result_unit == "F":
                result = value / 0.3048
            elif result_unit == "Y":
                result = value / 0.9144
            elif result_unit == "MI":
                result = value / 1609.34
            elif result_unit == "MM":
                result = value * 1000
            elif result_unit == "CM":
                result = value * 100
            elif result_unit == "KM":
                result = value / 1000
        if Beginning_unit == "KM":
            if result_unit == "I":
                result = value / 0.0000254
            elif result_unit == "F":
                result = value / 0.0003048
            elif result_unit == "Y":
                result = value / 0.0009144
            elif result_unit == "MI":
                result = value / 1.60934
            elif result_unit == "MM":
                result = value * 1e+6
            elif result_unit == "CM":
                result = value * 100000
            elif result_unit == "M":
                result = value * 1000
        if Beginning_unit == result_unit:
            result = value
    if type == "M":
        if Beginning_unit == "O":
            if result_unit == "P":
                result = value / 16
            elif result_unit == "T":
                result = value / 32000
            elif result_unit == "MG":
                result = value * 28349.5
            elif result_unit == "G":
                result = value * 28.3495
            elif result_unit == "KG":
                result = value * 0.0283495
        if Beginning_unit == "P":
            if result_unit == "O":
                result = value * 16
            elif result_unit == "T":
                result = value / 2000
            elif result_unit == "MG":
                result = value * 453592
            elif result_unit == "G":
                result = value * 453.592
            elif result_unit == "KG":
                result = value * 0.453592
        if Beginning_unit == "T":
            if result_unit == "O":
                result = value * 32000
            elif result_unit == "P":
                result = value * 2000
            elif result_unit == "MG":
                result = value * 9.072e+8
            elif result_unit == "G":
                result = value * 907184
            elif result_unit == "KG":
                result = value * 907.184
        if Beginning_unit == "MG":
            if result_unit == "O":
                result = value / 28349.5
            elif result_unit == "P":
                result = value / 453592
            elif result_unit == "T":
                result = value / 9.072e+8
            elif result_unit == "G":
                result = value / 1000
            elif result_unit == "KG":
                result = value / 1e+6
        if Beginning_unit == "G":
            if result_unit == "O":
                result = value / 28.3495
            elif result_unit == "P":
                result = value / 453.592
            elif result_unit == "T":
                result = value / 907184
            elif result_unit == "MG":
                result = value * 1000
            elif result_unit == "KG":
                result = value / 1000
        if Beginning_unit == "KG":
            if result_unit == "O":
                result = value / 0.0283495
            elif result_unit == "P":
                result = value / 0.453592
            elif result_unit == "T":
                result = value / 907.184
            elif result_unit == "MG":
                result = value * 1e+6
            elif result_unit == "G":
                result = value * 1000
        if Beginning_unit == result_unit:
            result = value
    if type == "T":
        if Beginning_unit == "C":
            if result_unit == "F":
                result = (value * 9/5) + 32
            elif result_unit == "K":
                result = value + 273.15
        if Beginning_unit == "F":
            if result_unit == "C":
                result = (value - 32) * 5/9
            elif result_unit == "K":
                result = (value - 32) * 5/9 + 273.15
        if Beginning_unit == "K":
            if result_unit == "C":
                result = value - 273.15
            elif result_unit == "F":
                result = (value - 273.15) * 9/5 + 32
        if Beginning_unit == result_unit:
            result = value 
    return "Your result is: " + str(result) + " " + result_unit
