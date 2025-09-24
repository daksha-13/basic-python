#D Flip-Flop:
def d_flip_flop(d, clock):
    if clock == 1:
        q = d
    else:
        q = 0
    return q

#JK Flip-Flop:
def jk_flip_flop(j, k, clock, q):
    if clock == 1:
        if j == 1 and k == 0:
            q = 1
        elif j == 0 and k == 1:
            q = 0
        elif j == 1 and k == 1:
            q = ~q
    return q

#T Flip-Flop:
def t_flip_flop(t, clock, q):
    if clock == 1:
        if t == 1:
            q = ~q
    return q

#D latch:
def d_latch(d, enable):
    if enable == 1:
        q = d
    else:
        q = q
    return q

#SR latch:
def sr_latch(s, r, enable):
    if enable == 1:
        if s == 1 and r == 0:
            q = 1
        elif s == 0 and r == 1:
            q = 0
        elif s == 0 and r == 0:
            q = q
    else:
        q = q
    return q

print(d_flip_flop(1, 0)) # Output: 0
print(d_flip_flop(0, 1)) # Output: 0
print(d_flip_flop(1, 1)) # Output: 1