# -*- coding: utf-8 -*-
"""
Created on Wed Nov 11 02:32:09 2026

@author: Sunny
"""

i = 65000
d = 200000

low = 0
high = 1
s = 0

r = (high + low) / 2

while abs((i * (1 + r/12)**36) - d) >= 100:
    
    if (i * (1 + r/12)**36) >= d:
        high = r
    else:
        low = r
    
    r = (high+low) / 2
    
    s += 1
    print(r)
    
print(s)
        