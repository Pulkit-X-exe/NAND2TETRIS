// Test file with intentional syntax errors for K mod 3 = 1 verification
// File: test_invalid.asm
@SCREEN
M=D
invalid_instruction_here
D=D+D
@123bad_var
D;INVALID_JUMP
