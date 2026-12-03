# day1.py
# AOC 2026
## me :-)

part1 = -1
part2 = -1

file = open('AOC_2026/my.txt', 'r')

# map of all numbers
numbers = {}

# read moves
line = file.readline().strip()
while line != "":

    number = int( line )

    if number in numbers:
        numbers[number] += 1
    else:
        numbers[number] = 1

    line = file.readline().strip()
    # end loop

file.close()

print( numbers )
for key, value in numbers.items():
    print( key, value )
print()

# part1 - 3 highest frequencies
sorted_by_value = dict(sorted(numbers.items(), key=lambda item: item[1], reverse=True))
print( sorted_by_value )

count = 0
for key, value in sorted_by_value.items():
    print( key, value )
    if count == 0:
        part1 = key
    elif count == 1 or count == 2:
        part1 = part1 * key
    else:
        break
    count = count + 1

# part2 - 3 lowest frequencies

# Ascending (lowest to highest)

sorted_by_value_asc = dict(sorted(numbers.items(), key=lambda item: item[1]))
print( sorted_by_value_asc )


count = 0
for key, value in sorted_by_value_asc.items():
    print( key, value )
    if count == 0:
        part2 = key
    elif count == 1 or count == 2:
        part2 = part2 * key
    else:
        break
    count = count + 1


# --- part 1 ---
print()
print("Part 1:", part1)
print("Part 2:", part2)
