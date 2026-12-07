"""
This Program converts units

Author: Jon Yamamoto
Date: December 02 2026
"""



"""
  Checks if the user input is a valid number and prompts the user to enter a valid number if it is not
"""
def _prompt_for_value():
    while True:
        try:
            return float(input("What is the value you would like to convert? "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

"""
 Takes user input for the type of unit then the beggining unit then the value then the result unit and returns them.
"""
def user_input():

    type =input("What type of unit would you like to convert Length(L), Mass(M), or Temperature(T)? ")
    while type.lower() != "l" and type.lower() != "m" and type.lower() != "t":
        print("Invalid input. Please enter L, M, or T.")
        type = input("What type of unit would you like to convert Length(L), Mass(M), or Temperature(T)? ")
    if type.upper() == "L":
        Beginning_unit = input("What is the beginning unit? (inches(I), feet(F), yards(Y), miles(MI), millimeters(MM), centimeters(CM), meters(M), kilometers(KM)) ")
        while Beginning_unit.lower() != "i" and Beginning_unit.lower() != "f" and Beginning_unit.lower() != "y" and Beginning_unit.lower() != "mi" and Beginning_unit.lower() != "mm" and Beginning_unit.lower() != "cm" and Beginning_unit.lower() != "m" and Beginning_unit.lower() != "km":
            print("Invalid input. Please enter I, F, Y, MI, MM, CM, M, or KM.")
            Beginning_unit = input("What is the beginning unit? (inches(I), feet(F), yards(Y), miles(MI), millimeters(MM), centimeters(CM), meters(M), kilometers(KM)) ")

        value = _prompt_for_value()

        result_unit = input("What is the result unit? (inches(I), feet(F), yards(Y), miles(MI), millimeters(MM), centimeters(CM), meters(M), kilometers(KM)) ")
        while result_unit.lower() != "i" and result_unit.lower() != "f" and result_unit.lower() != "y" and result_unit.lower() != "mi" and result_unit.lower() != "mm" and result_unit.lower() != "cm" and result_unit.lower() != "m" and result_unit.lower() != "km":
            print("Invalid input. Please enter I, F, Y, MI, MM, CM, M, or KM.")
            result_unit = input("What is the result unit? (inches(I), feet(F), yards(Y), miles(MI), millimeters(MM), centimeters(CM), meters(M), kilometers(KM)) ")
    if type.upper() == "M":
        Beginning_unit = input("What is the beginning unit? (ounces(O), pounds(P), tons(T), milligrams(MG), grams(G), kilograms(KG)) ")
        while Beginning_unit.lower() != "o" and Beginning_unit.lower() != "p" and Beginning_unit.lower() != "t" and Beginning_unit.lower() != "mg" and Beginning_unit.lower() != "g" and Beginning_unit.lower() != "kg":
            print("Invalid input. Please enter O, P, T, MG, G, or KG.")
            Beginning_unit = input("What is the beginning unit? (ounces(O), pounds(P), tons(T), milligrams(MG), grams(G), kilograms(KG)) ")
        value = _prompt_for_value()

        result_unit = input("What is the result unit? (ounces(O), pounds(P), tons(T), milligrams(MG), grams(G), kilograms(KG)) ")
        while result_unit.lower() != "o" and result_unit.lower() != "p" and result_unit.lower() != "t" and result_unit.lower() != "mg" and result_unit.lower() != "g" and result_unit.lower() != "kg":
            print("Invalid input. Please enter O, P, T, MG, G, or KG.")
            result_unit = input("What is the result unit? (ounces(O), pounds(P), tons(T), milligrams(MG), grams(G), kilograms(KG)) ")
    if type.upper() == "T":
        Beginning_unit = input("What is the beginning unit? (Celsius(C), Fahrenheit(F), Kelvin(K)) ")
        while Beginning_unit.lower() != "c" and Beginning_unit.lower() != "f" and Beginning_unit.lower() != "k":
            print("Invalid input. Please enter C, F, or K.")
            Beginning_unit = input("What is the beginning unit? (Celsius(C), Fahrenheit(F), Kelvin(K)) ")

        value = _prompt_for_value()

        result_unit = input("What is the result unit? (Celsius(C), Fahrenheit(F), Kelvin(K)) ")
        while result_unit.lower() != "c" and result_unit.lower() != "f" and result_unit.lower() != "k":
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
    result = 0
    type = type.upper()
    Beginning_unit = Beginning_unit.upper()
    result_unit = result_unit.upper()
    if type == "L":
        if Beginning_unit == "I":
            if result_unit == "F":
                print(str(value) + "/12 = ")
                result = value / 12
            elif result_unit == "Y":
                print(str(value) + "/36 = ")
                result = value / 36
            elif result_unit == "MI":
                print(str(value) + "/63360 = ")
                result = value / 63360
            elif result_unit == "MM":
                print(str(value) + "*25.4 = ")
                result = value * 25.4
            elif result_unit == "CM":
                print(str(value) + "*2.54 = ")
                result = value * 2.54
            elif result_unit == "M":
                print(str(value) + "*0.0254 = ")
                result = value * 0.0254
            elif result_unit == "KM":
                print(str(value) + "*0.0000254 = ")
                result = value * 0.0000254
        elif Beginning_unit == "F":
            if result_unit == "I":
                print(str(value) + "*12 = ")
                result = value * 12
            elif result_unit == "Y":
                print(str(value) + "/3 = ")
                result = value / 3
            elif result_unit == "MI":
                print(str(value) + "/5280 = ")
                result = value / 5280
            elif result_unit == "MM":
                print(str(value) + "*304.8 = ")
                result = value * 304.8
            elif result_unit == "CM":
                print(str(value) + "*30.48 = ")
                result = value * 30.48
            elif result_unit == "M":
                print(str(value) + "*0.3048 = ")
                result = value * 0.3048
            elif result_unit == "KM":
                print(str(value) + "*0.0003048 = ")
                result = value * 0.0003048
        if Beginning_unit == "Y":
            if result_unit == "I":
                print(str(value) + "*36 = ")
                result = value * 36
            elif result_unit == "F":
                print(str(value) + "*3 = ")
                result = value * 3
            elif result_unit == "MI":
                print(str(value) + "/1760 = ")
                result = value / 1760
            elif result_unit == "MM":
                print(str(value) + "*914.4 = ")
                result = value * 914.4
            elif result_unit == "CM":
                print(str(value) + "*91.44 = ")
                result = value * 91.44
            elif result_unit == "M":
                print(str(value) + "*0.9144 = ")
                result = value * 0.9144
            elif result_unit == "KM":
                print(str(value) + "*0.0009144 = ")
                result = value * 0.0009144
        if Beginning_unit == "MI":
            if result_unit == "I":
                print(str(value) + "*63360 = ")
                result = value * 63360
            elif result_unit == "F":
                print(str(value) + "*5280 = ")
                result = value * 5280
            elif result_unit == "Y":
                print(str(value) + "*1760 = ")
                result = value * 1760
            elif result_unit == "MM":
                print(str(value) + "*1.609e+6 = ")
                result = value * 1.609e+6
            elif result_unit == "CM":
                print(str(value) + "*160934 = ")
                result = value * 160934
            elif result_unit == "M":
                print(str(value) + "*1609.34 = ")
                result = value * 1609.34
            elif result_unit == "KM":
                print(str(value) + "*1.60934 = ")
                result = value * 1.60934
        if Beginning_unit == "MM":
            if result_unit == "I":
                print(str(value) + "/25.4 = ")
                result = value / 25.4
            elif result_unit == "F":
                print(str(value) + "/304.8 = ")
                result = value / 304.8
            elif result_unit == "Y":
                print(str(value) + "/914.4 = ")
                result = value / 914.4
            elif result_unit == "MI":
                print(str(value) + "/1.609e+6 = ")
                result = value / 1.609e+6
            elif result_unit == "CM":
                print(str(value) + "/10 = ")
                result = value / 10
            elif result_unit == "M":
                print(str(value) + "/1000 = ")
                result = value / 1000
            elif result_unit == "KM":
                print(str(value) + "/1e+6 = ")
                result = value / 1e+6
        if Beginning_unit == "CM":
            if result_unit == "I":
                print(str(value) + "/2.54 = ")
                result = value / 2.54
            elif result_unit == "F":
                print(str(value) + "/30.48 = ")
                result = value / 30.48
            elif result_unit == "Y":
                print(str(value) + "/91.44 = ")
                result = value / 91.44
            elif result_unit == "MI":
                print(str(value) + "/160934 = ")
                result = value / 160934
            elif result_unit == "MM":
                print(str(value) + "*10 = ")
                result = value * 10
            elif result_unit == "M":
                print(str(value) + "/100 = ")
                result = value / 100
            elif result_unit == "KM":
                print(str(value) + "/100000 = ")
                result = value / 100000
        if Beginning_unit == "M":
            if result_unit == "I":
                print(str(value) + "/0.0254 = ")
                result = value / 0.0254
            elif result_unit == "F":
                print(str(value) + "/0.3048 = ")
                result = value / 0.3048
            elif result_unit == "Y":
                print(str(value) + "/0.9144 = ")
                result = value / 0.9144
            elif result_unit == "MI":
                print(str(value) + "/1609.34 = ")
                result = value / 1609.34
            elif result_unit == "MM":
                print(str(value) + "*1000 = ")
                result = value * 1000
            elif result_unit == "CM":
                print(str(value) + "*100 = ")
                result = value * 100
            elif result_unit == "KM":
                print(str(value) + "/1000 = ")
                result = value / 1000
        if Beginning_unit == "KM":
            if result_unit == "I":
                print(str(value) + "/0.0000254 = ")
                result = value / 0.0000254
            elif result_unit == "F":
                print(str(value) + "/0.0003048 = ")
                result = value / 0.0003048
            elif result_unit == "Y":
                print(str(value) + "/0.0009144 = ")
                result = value / 0.0009144
            elif result_unit == "MI":
                print(str(value) + "/1.60934 = ")
                result = value / 1.60934
            elif result_unit == "MM":
                print(str(value) + "*1e+6 = ")
                result = value * 1e+6
            elif result_unit == "CM":
                print(str(value) + "*100000 = ")
                result = value * 100000
            elif result_unit == "M":
                print(str(value) + "*1000 = ")
                result = value * 1000
        if Beginning_unit == result_unit:
            result = value
    if type == "M":
        if Beginning_unit == "O":
            if result_unit == "P":
                print(str(value) + "/16 = ")
                result = value / 16
            elif result_unit == "T":
                print(str(value) + "/32000 = ")
                result = value / 32000
            elif result_unit == "MG":
                print(str(value) + "*28349.5 = ")
                result = value * 28349.5
            elif result_unit == "G":
                print(str(value) + "*28.3495 = ")
                result = value * 28.3495
            elif result_unit == "KG":
                print(str(value) + "*0.0283495 = ")
                result = value * 0.0283495
        if Beginning_unit == "P":
            if result_unit == "O":
                print(str(value) + "*16 = ")
                result = value * 16
            elif result_unit == "T":
                print(str(value) + "/2000 = ")
                result = value / 2000
            elif result_unit == "MG":
                print(str(value) + "*453592 = ")
                result = value * 453592
            elif result_unit == "G":
                print(str(value) + "*453.592 = ")
                result = value * 453.592
            elif result_unit == "KG":
                print(str(value) + "*0.453592 = ")
                result = value * 0.453592
        if Beginning_unit == "T":
            if result_unit == "O":
                print(str(value) + "*32000 = ")
                result = value * 32000
            elif result_unit == "P":
                print(str(value) + "*2000 = ")
                result = value * 2000
            elif result_unit == "MG":
                print(str(value) + "*9.072e+8 = ")
                result = value * 9.072e+8
            elif result_unit == "G":
                print(str(value) + "*907184 = ")
                result = value * 907184
            elif result_unit == "KG":
                print(str(value) + "*907.184 = ")
                result = value * 907.184
        if Beginning_unit == "MG":
            if result_unit == "O":
                print(str(value) + "/28349.5 = ")
                result = value / 28349.5
            elif result_unit == "P":
                print(str(value) + "/453592 = ")
                result = value / 453592
            elif result_unit == "T":
                print(str(value) + "/9.072e+8 = ")
                result = value / 9.072e+8
            elif result_unit == "G":
                print(str(value) + "/1000 = ")
                result = value / 1000
            elif result_unit == "KG":
                print(str(value) + "/1e+6 = ")
                result = value / 1e+6
        if Beginning_unit == "G":
            if result_unit == "O":
                print(str(value) + "/28.3495 = ")
                result = value / 28.3495
            elif result_unit == "P":
                print(str(value) + "/453.592 = ")
                result = value / 453.592
            elif result_unit == "T":
                print(str(value) + "/907184 = ")
                result = value / 907184
            elif result_unit == "MG":
                print(str(value) + "*1000 = ")
                result = value * 1000
            elif result_unit == "KG":
                print(str(value) + "/1000 = ")
                result = value / 1000
        if Beginning_unit == "KG":
            if result_unit == "O":
                print(str(value) + "/0.0283495 = ")
                result = value / 0.0283495
            elif result_unit == "P":
                print(str(value) + "/0.453592 = ")
                result = value / 0.453592
            elif result_unit == "T":
                print(str(value) + "/907.184 = ")
                result = value / 907.184
            elif result_unit == "MG":
                print(str(value) + "*1e+6 = ")
                result = value * 1e+6
            elif result_unit == "G":
                print(str(value) + "*1000 = ")
                result = value * 1000
        if Beginning_unit == result_unit:
            result = value
    if type == "T":
        if Beginning_unit == "C":
            if result_unit == "F":
                print(str(value) + "*9/5 + 32 = ")
                result = (value * 9/5) + 32
            elif result_unit == "K":
                print(str(value) + "+ 273.15 = ")
                result = value + 273.15
        if Beginning_unit == "F":
            if result_unit == "C":
                print(str(value) + "- 32 * 5/9 = ")
                result = (value - 32) * 5/9
            elif result_unit == "K":
                print(str(value) + "- 32 * 5/9 + 273.15 = ")
                result = (value - 32) * 5/9 + 273.15
        if Beginning_unit == "K":
            if result_unit == "C":
                print(str(value) + "- 273.15 = ")
                result = value - 273.15
            elif result_unit == "F":
                print(str(value) + "- 273.15 * 9/5 + 32 = ")
                result = (value - 273.15) * 9/5 + 32
        if Beginning_unit == result_unit:
            result = value 

    return "Your result is: " + str(result) + " " + result_unit

