# A Python program called stair-climb.py
# That uses a recursive function ways(stairs) to count
# And print every distinct path up a staircase of any height — using only 1-step and 2-step moves.
# Running ways(4) returns 5; ways(5) returns 8.


def climb(n):
    if n == 1:
        return 1
    if n == 2:
        return 2
    if n == 3:
        return 3
    return climb(n-1) + climb(n - 2)

a = int(input("Enter the number here: "))


print(climb(a))


