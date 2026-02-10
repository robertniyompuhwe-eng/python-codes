import numpy as np
def degreesToRadians(tc):
    tf=9/5*tc+32
    return tf
tc=float(input('enter the temperature in celsius:'))
print(f"the temperature in fahrenheit is :{degreesToRadians(tc):.2f}°f")