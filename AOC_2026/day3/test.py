

d = 2

# check all rotations at current distance
x = d
y = 0
trial = 1
while trial <= d:

    r = 0
    c = 0
    print( x, y)
    print( "A", r, c)
    print( "B", r+y, c+x)
    print( "C", r+x+y, c-y+x)
    print( "D", r+x, c-y)
    print()

    x = x - 1
    y = y + 1
    trial = trial + 1


