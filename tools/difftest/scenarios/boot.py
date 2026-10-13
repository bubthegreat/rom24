"""The boot-alignment scenario (parity wave 4, Task 9).

No reseed: the first rngcheck counts every draw since ROM_SEED, so it
covers boot_db (area loading, the first reset_area of every area,
create_mobile and create_object) plus the imp's creation and login. A
count that differs means boot draws differently.
"""


def steps(s):
    s.make_imp("Harnessimp")
    s.rngcheck()
