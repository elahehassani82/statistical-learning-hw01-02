# ==================== HW2 - Q1 ====================
outcomes = [1, 2, 3, 4, 5, 6]
primes   = [2, 3, 5]    # 1 is not prime

A  = [x for x in outcomes if x % 2 == 0]    # even
B  = [x for x in outcomes if x in primes]   # prime
AB = [x for x in A if x in B]               # intersection

P_A  = len(A)  / len(outcomes)
P_B  = len(B)  / len(outcomes)
P_AB = len(AB) / len(outcomes)
P_A_given_B = P_AB / P_B    # valid since P(B) > 0

print("A =", A)
print("B =", B)
print("A and B =", AB)
print("P(A)   =", round(P_A, 4))
print("P(B)   =", round(P_B, 4))
print("P(AB)  =", round(P_AB, 4))
print("P(A|B) =", round(P_A_given_B, 4))

# ==================== HW2 - Q2 ====================
import statistics

x1 = [2, 4, 6]
x2 = [2, 4, 8]

for name, data in [("x1", x1), ("x2", x2)]:
    m  = statistics.mean(data)
    v  = statistics.variance(data)    # sample variance (n-1)
    sd = statistics.stdev(data)       # sample std
    print(f"{name} = {data}")
    print(f"  mean     = {m:.2f} cm")
    print(f"  variance = {v:.2f} cm^2")
    print(f"  stdev    = {sd:.2f} cm")