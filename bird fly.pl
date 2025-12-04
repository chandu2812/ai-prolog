% Facts defining which birds can fly and which cannot
can_fly(sparrow).
can_fly(pigeon).
can_fly(eagle).
can_fly(parrot).

cannot_fly(penguin).
cannot_fly(ostrich).
cannot_fly(kiwi).

% Rule to determine if a bird can fly
bird_flying_status(Bird, can_fly) :-
    can_fly(Bird), !.

bird_flying_status(Bird, cannot_fly) :-
    cannot_fly(Bird), !.

bird_flying_status(_, unknown).   % if bird not in database
