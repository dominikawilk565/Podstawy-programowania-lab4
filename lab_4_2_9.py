import math
import keyword

def funkcje(obiekt):
    return [nazwa for nazwa in dir(obiekt)
            if callable(getattr(obiekt, nazwa)) and not nazwa.startswith("_")]

print("math:   ", funkcje(math))
print("tuple:  ", funkcje(tuple))
print("keyword:", funkcje(keyword))