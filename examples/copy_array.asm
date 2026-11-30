; Source array M[100:104] = [10, 20, 30, 40, 50].
LOAD 100, 10
LOAD 101, 20
LOAD 102, 30
LOAD 103, 40
LOAD 104, 50
; Cells 0 and 1 hold source and destination pointers.
LOAD 0, 100
LOAD 1, 200
; Cell 2 is a temporary value. Copy to M[200:204].
READ 0, 2, 0
WRITE 2, 0, 1
READ 0, 2, 1
WRITE 2, 1, 1
READ 0, 2, 2
WRITE 2, 2, 1
READ 0, 2, 3
WRITE 2, 3, 1
READ 0, 2, 4
WRITE 2, 4, 1
