% Towers of Hanoi Program
% hanoi(N, Source, Auxiliary, Destination)
% N = number of disks

hanoi(0, _, _, _) :- !.   % base case: no moves

hanoi(N, Source, Auxiliary, Destination) :-
    N > 0,
    M is N - 1,
    hanoi(M, Source, Destination, Auxiliary),
    move(Source, Destination),
    hanoi(M, Auxiliary, Source, Destination).

move(S, D) :-
    write('Move disk from '), write(S),
    write(' to '), write(D), nl.
