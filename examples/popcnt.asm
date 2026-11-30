; 13 = 0b1101 has three set bits.
LOAD 100, 13
LOAD 0, 100
POPCNT 0, 200
; Zero has no set bits.
LOAD 101, 0
LOAD 0, 101
POPCNT 0, 201
; Largest 27-bit constant has 27 set bits.
LOAD 102, 134217727
LOAD 0, 102
POPCNT 0, 202
