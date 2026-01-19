p=int(input("Enetr Principle Amount:"))
r=int(input("Enetr Rate of Interest:"))
t=int(input("Enetr Time Taken:"))
si=(p*r*t)/100
ci=p*((1+r/100)**t)-p
print("Simple Interest:",si)
print("Compound Interest:",ci)