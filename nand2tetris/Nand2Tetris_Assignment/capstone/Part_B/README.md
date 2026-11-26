# Part B – Custom Hack Assembler in Python
**Nand to Tetris – I (ETCCNT301) — School of Engineering & Technology, K.R. Mangalam University**  
**Student Name:** Pulkit Bhardwaj | **Roll Number:** 2501730443 | **Personal Number K:** 43  

---

## 1. Overview
In Part B, a two-pass assembler is implemented in Python (`assembler.py`) to convert Hack assembly language programs (`.asm`) into 16-bit binary machine code (`.hack`).

### Extra Feature for K = 43 ($K \pmod 3 = 1$):
- **Formula:** $43 \pmod 3 = 1$
- **Assigned Feature:** **"For a wrong line, print a clear message with the line number (e.g. Line 7: invalid instruction) instead of crashing."**
- **Implementation:** The assembler tracks original 1-based line numbers and rigorously validates A-instructions and C-instructions. If an error is detected (such as an illegal variable name, unknown computation mnemonic, invalid destination, out-of-range constant, or malformed jump condition), the assembler captures all errors and prints clear, informative line-numbered error messages instead of terminating with an unhandled Python exception.

---

## 2. Two-Pass Architecture

### Pass 1: Symbol Collection & Line Tracking
- Reads the `.asm` source file line by line, preserving the original line index.
- Strips whitespace and comments (`//...`).
- When a label declaration `(LABEL)` is encountered:
  - Validates the label name against the identifier specification.
  - Adds the label to the symbol table mapped to the current `rom_address`.
  - Does **not** increment the ROM address counter.
- When an executable instruction is encountered, stores the cleaned instruction with its original line number and increments `rom_address`.

### Pass 2: Binary Code Generation & Dynamic Allocation
- Re-scans the recorded instructions:
  - **A-instructions (`@value`):**
    - Numeric constant (0..32767): Encoded as `0` + 15-bit binary representation.
    - Predefined symbol or known label: Resolves directly to its memory/ROM address.
    - New user variable: Dynamically allocated to RAM addresses starting at `16` ($16, 17, 18, \dots$).
  - **C-instructions (`dest=comp;jump`):**
    - Parses optional `dest=`, mandatory `comp`, and optional `;jump`.
    - Validates each against canonical Hack specifications (with support for commutative operations `D+A`/`A+D`, `D+M`/`M+D`, `D&M`/`M&D`, `D|M`/`M|D`).
    - Constructs the 16-bit binary instruction: `111 + comp[7] + dest[3] + jump[3]`.

---

## 3. How to Run

### Assemble a Hack Program:
```powershell
python assembler.py <path/to/program.asm>
```
*Example:*
```powershell
python assembler.py ../Part_C/Box.asm
```
*Output:*
```
Assembled successfully: ../Part_C/Box.hack (52 instructions)
Symbols exported to: ../Part_C/symbols.txt
```

### Test Error Catching ($K \pmod 3 = 1$ Feature):
```powershell
python assembler.py tests/test_invalid.asm
```
*Output:*
```
--- Assembler Error Report (K mod 3 = 1 Feature) ---
  Line 5: invalid instruction 'invalid_instruction_here' (unknown computation 'invalid_instruction_here')
  Line 6: invalid instruction 'D=D+D' (unknown computation 'D+D')
  Line 7: invalid instruction '@123bad_var' (illegal symbol name '123bad_var')
  Line 8: invalid instruction 'D;INVALID_JUMP' (unknown jump condition 'INVALID_JUMP')

Assembly halted: 4 error(s) found. No output file written.
```

---

## 4. Benchmark Validation
The assembler was tested against official benchmark programs in `tests/`:
- `Add.asm` $\to$ `Add.hack` (6 instructions, exact match)
- `Max.asm` $\to$ `Max.hack` (16 instructions, exact match)
- `Rect.asm` $\to$ `Rect.hack` (25 instructions, exact match)
- `test_invalid.asm` $\to$ verified error reporting without crash.
