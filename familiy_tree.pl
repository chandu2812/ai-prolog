% Gender facts
female(pam).
female(liz).
female(ann).
female(pat).

male(tom).
male(bob).
male(jim).

% Parent facts
parent(pam, bob).
parent(tom, bob).
parent(pam, liz).
parent(tom, liz).
parent(bob, ann).
parent(liz, pat).
parent(bob, jim).

% Mother relation
mother(M, C) :-
    female(M),
    parent(M, C).

% Father relation
father(F, C) :-
    male(F),
    parent(F, C).

% Grandfather relation
grandfather(GF, C) :-
    father(GF, P),
    parent(P, C).

% Grandmother relation
grandmother(GM, C) :-
    mother(GM, P),
    parent(P, C).

% Sister relation
sister(S, P) :-
    female(S),
    parent(F, S),
    parent(F, P),
    S \= P.

% Brother relation
brother(B, P) :-
    male(B),
    parent(F, B),
    parent(F, P),
    B \= P.
