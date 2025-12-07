% --- Very simple Greedy Best-First Search (Prolog) ---
% Graph: edge(From,To,Cost).  Heuristic: heuristic(Node,H).
% This uses heuristic only (greedy). Not guaranteed optimal.

% Example graph
edge(a,b,1).
edge(a,c,1).
edge(b,d,1).
edge(c,e,1).
edge(d,g,1).
edge(e,g,1).

% Heuristics (smaller = closer to goal g)
heuristic(a,6).
heuristic(b,4).
heuristic(c,3).
heuristic(d,2).
heuristic(e,2).
heuristic(g,0).

% Public predicate: best_first(Start,Goal,Path)
best_first(Start, Goal, Path) :-
    best([[Start]], Goal, RevPath),
    reverse(RevPath, Path).

% core search: Open is list of paths (each path: [Node,...])
best(Open, Goal, Path) :-
    select_best(Open, BestPath, RestOpen),
    BestPath = [Node|_],
    ( Node == Goal ->
        Path = BestPath
    ;
        findall([Next|BestPath],
                ( edge(Node, Next, _), \+ member(Next, BestPath) ),
                NewPaths),
        append(RestOpen, NewPaths, Open2),
        best(Open2, Goal, Path)
    ).

% choose path whose head node has lowest heuristic
select_best(Open, Best, Rest) :-
    map_list_to_pairs(head_h, Open, Pairs),
    keysort(Pairs, Sorted),
    Sorted = [_Key-Best | RestPairs],
    pairs_values(RestPairs, Rest).

head_h([H|_], Val) :-
    ( heuristic(H, Val) -> true ; Val = 10000 ).

pairs_values(Pairs, Values) :-
    pairs_values_acc(Pairs, [], Vrev),
    reverse(Vrev, Values).
pairs_values_acc([], Acc, Acc).
pairs_values_acc([_K-V|T], Acc, Out) :- pairs_values_acc(T, [V|Acc], Out).
