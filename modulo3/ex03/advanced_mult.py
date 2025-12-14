#!/usr/bin/env python3
i = 0 #contador vertical
j = 0 #contador horizontla

while i <= 10:
    while j <= 10:
        print("Table of " + str(i) + ": " + str(j*0) 
              + " " + str(j*1) + " " + str(j*2) + " " 
              + str(j*3) + " " + str(j*4) + " " + str(j*5) 
              + " " + str(j*6) + " " + str(j*7) + " " + str(j*8) + " " + str(j*9) + " " + str(j*10))
        j += 1
        i += 1