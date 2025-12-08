import itertools

def solve_cryptarithm():
    # SEND + MORE = MONEY
    letters = ('S','E','N','D','M','O','R','Y')

    # All possible permutations of digits 0-9 for 8 unique letters
    for perm in itertools.permutations(range(10), len(letters)):
        mapping = dict(zip(letters, perm))

        # First letters of SEND and MORE cannot be zero
        if mapping['S'] == 0 or mapping['M'] == 0:
            continue

        # Convert SEND, MORE, MONEY into integers
        send = mapping['S']*1000 + mapping['E']*100 + mapping['N']*10 + mapping['D']
        more = mapping['M']*1000 + mapping['O']*100 + mapping['R']*10 + mapping['E']
        money = mapping['M']*10000 + mapping['O']*1000 + mapping['N']*100 + mapping['E']*10 + mapping['Y']

        if send + more == money:
            print("Solution Found!")
            print("SEND =", send)
            print("MORE =", more)
            print("MONEY =", money)
            print("Mapping:", mapping)
            return

    print("No solution found.")

# Run program
solve_cryptarithm()
