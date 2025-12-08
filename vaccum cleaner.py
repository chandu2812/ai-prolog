def vacuum_cleaner(location, state):
    print("Initial Location:", location)
    print("Room Status:", state)

    if location == 'A':
        if state['A'] == 'Dirty':
            print("Action: Clean A")
            state['A'] = 'Clean'
        print("Action: Move to B")
        if state['B'] == 'Dirty':
            print("Action: Clean B")
            state['B'] = 'Clean'

    elif location == 'B':
        if state['B'] == 'Dirty':
            print("Action: Clean B")
            state['B'] = 'Clean'
        print("Action: Move to A")
        if state['A'] == 'Dirty':
            print("Action: Clean A")
            state['A'] = 'Clean'

    print("Final State:", state)


# Example run
state = {'A': 'Dirty', 'B': 'Dirty'}
vacuum_cleaner('A', state)
