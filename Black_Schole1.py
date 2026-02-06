import math 
from scipy.stats import norm

def black_scholes(S, K, r, vol, T):

    d1 = (math.log(S/K) + (r + 0.5*vol**2)*T)/(vol*math.sqrt(T))
    d2 = ( d1 - (vol*math.sqrt(T)))
    C = S*norm.cdf(d1) - K*math.exp(-r*T)*norm.cdf(d2)
    P = K*math.exp(-r*T)*norm.cdf(-d2) - S*norm.cdf(-d1) 
    return d1, d2, C, P
while True:

    print("---- Bull-Shit Calculator ----")

    S = float(input("Underlying Value: "))
    K = float(input("Strike Price: "))
    r = float(input("Risk Free Rate: "))
    vol = float(input("volativity (Standard deviation): "))
    print("(1 T is 1 year, 0.5 T is 6 months )")
    T = float(input("Time Until Maturity: "))
    if vol <= 0 or T <= 0:
        print("Volativity and time must be positive.")
        continue


    d1, d2, C, P = black_scholes(S, K, r, vol, T)

    print("d1: ", round(d1,3))
    print("d2: ", round(d2,3))
    print("Call option Price", round(C,3))
    print("Put option Price", round(P,3) )

    again = input("Run again?: ")
    if again.lower() !="y":
        print("BYE BYE")
        break




