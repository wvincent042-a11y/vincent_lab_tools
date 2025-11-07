# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Name:         Vincent Wong
# Section:      579
# Assignment:   10.3 Team
# Date:         09/10/2025
#

from math import*

unit = float(input("Please enter the quantity to be converted:"))

#conversions
conversions = [
    {
        'from_unit': 'pounds force',
        'to_unit': 'newtons',
        'factor': 4.448222,
        'formula': lambda x: x * 4.448222
    },
    {
        'from_unit': 'meters',
        'to_unit': 'feet',
        'factor': 3.28084,
        'formula': lambda x: x * 3.28084
    },
    {
        'from_unit': 'atmospheres',
        'to_unit': 'kilopascals',
        'factor': 101.325,
        'formula': lambda x: x * 101.325
    },
    {
        'from_unit': 'watts',
        'to_unit': 'BTU per hour',
        'factor': 3.412142,
        'formula': lambda x: x * 3.412142
    },
    {
        'from_unit': 'liters per second',
        'to_unit': 'US gallons per minute',
        'factor': 15.850323141489,
        'formula': lambda x: x * 15.850323141489
    },
    {
        'from_unit': 'degrees Celsius',
        'to_unit': 'degrees Fahrenheit',
        'formula': lambda x: (x * 9/5) + 32
    }
]

for i, conv in enumerate(conversions):
    result = conv['formula'](unit)
    print(f"{unit:.2f} {conv['from_unit']} is equivalent to {result:.2f} {conv['to_unit']}")
