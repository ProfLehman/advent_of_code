# day3.py
# AOC 2026
## me :-)

part1 = 0
part2 = 0

#file = open('AOC_2026/day3/sample1.txt', 'r')
file = open('AOC_2026/day3/part1.txt', 'r')

# map of all numbers
data = {}

# read grid and create data map
line = file.readline().strip()

maxCol = len(line)-1
maxRow = -1
row = -1

while line != "":
    maxRow = maxRow + 1

    col = 0
    while col <= maxCol:
        tile = line[col]
        if tile == "#":
            data[(maxRow,col)] = True
        col = col + 1

    line = file.readline().strip()
    # end loop
file.close()

# process datamap to count squares

for key in data.keys():
    r = key[0]
    c = key[1]

    lastRowCheck = maxRow - r
    lastcolCheck = maxCol - c
    distance = min( lastRowCheck, lastcolCheck) + 150
    #print( "New Key at ", r, c, "lr:", lastRowCheck, "lc:", lastcolCheck, "  d: ", distance)

    d = 1
    while d <= distance:

        #part 1
        #print(r, c, d, end=" - ")
        if data.get((r,c+d), False):
            if data.get((r+d,c+d), False):
                if data.get((r+d,c), False):
                    part1 = part1 + 1


        #part 2 look at all rotations
        # check all rotations at current distance
        #print("*** distance: ", d)
        x = d
        y = 0
        trial = 1
        while trial <= d:

            r1 = r
            c1 = c
            """print( f"trial {d} for key at {r1}, {c1}")
            print( "offsets ", x, y, " distance: ", x)
            print( "A", r1, c1)
            print( "B", r1+y, c1+x)
            print( "C", r1+x+y, c1-y+x)
            print( "D", r1+x, c1-y)
            print()
            """
            if data.get((r1+y,c1+x), False):
                if data.get((r1+x+y,c1-y+x), False):
                    if data.get((r1+x,c1-y), False):
                        part2 = part2 + 1

            x = x - 1
            y = y + 1
            trial = trial + 1



        # check next distance for current position
        d = d + 1
 
#debug information
#print( data )
print()
print( f"Rows are 0 to {maxRow}")
print( f"Columns are 0 to {maxCol}")
print()

# --- part 1 ---
print()
print("Part 1:", part1)
print("Part 2:", part2)
