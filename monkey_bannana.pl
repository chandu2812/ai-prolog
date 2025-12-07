% Monkey Banana Problem (Simple Version)

% Facts
location(monkey, door).
location(box, window).
location(banana, ceiling).

% Moves
move(monkey, door, window).
move(monkey, window, middle).
move(box, window, middle).

% Actions
climb(monkey, box).
grasp(monkey, banana).

% Rule: monkey can get banana
can_get_banana :-
    location(monkey, door),
    move(monkey, door, window),
    move(box, window, middle),
    move(monkey, window, middle),
    climb(monkey, box),
    grasp(monkey, banana),
    write('Monkey got the banana!').
