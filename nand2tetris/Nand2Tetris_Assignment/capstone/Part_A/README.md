# Part A – Build the Computer
**Nand to Tetris – I (ETCCNT301) — School of Engineering & Technology, K.R. Mangalam University**  
**Student Name:** Pulkit Bhardwaj | **Roll Number:** 2501730443 | **Personal Number K:** 43  

---

## 1. Overview
In Part A, the physical architecture of the 16-bit Hack computer is constructed from lower-level chips (ALU, registers, program counter, and RAM) into three primary hierarchical chips:
1. **`Memory.hdl`**: The complete data memory address space (RAM16K, Screen, Keyboard).
2. **`CPU.hdl`**: The 16-bit Von Neumann Central Processing Unit.
3. **`Computer.hdl`**: The top-level Hack computer integrating CPU, Memory, and ROM32K.

---

## 2. Chip Architecture & Details

### A. `Memory.hdl`
- **Total Address Space:** 32,768 words (15-bit address bus).
  - `0x0000` to `0x3FFF` (0 to 16383): Data **RAM16K**
  - `0x4000` to `0x5FFF` (16384 to 24575): **Screen** memory map (8K words / 256 rows × 32 words)
  - `0x6000` (24576): **Keyboard** memory-mapped register (1 word)
- **Routing Logic:**
  - A `DMux4Way` routes the input `load` signal using `address[13..14]`:
    - `00` or `01` $\to$ enables `RAM16K` write (`loadRam = l0 | l1`)
    - `10` $\to$ enables `Screen` write (`l2`)
    - `11` $\to$ invalid for writing; used for keyboard input
  - A `Mux4Way16` selects output from `ramOut`, `ramOut`, `scrOut`, or `kbdOut` based on `address[13..14]`.

### B. `CPU.hdl`
- **Instruction Decoding:**
  - `instruction[15] == 0`: **A-instruction** (loads 15-bit constant into A-register).
  - `instruction[15] == 1`: **C-instruction** (computes ALU operation, directs outputs, and evaluates jumps).
- **Registers:**
  - **A-Register:** Loaded if A-instruction (`!instruction[15]`) OR if C-instruction with destination bit $d_1$ (`instruction[5]`).
  - **D-Register:** Loaded if C-instruction with destination bit $d_2$ (`instruction[4]`).
  - **ALU Y-Input Mux:** Selects between A-Register ($a=0$) and external data input `inM` ($a=1$, `instruction[12]`).
- **ALU Execution:**
  - Controlled by 6 computation bits `instruction[6..11]` (`zx`, `nx`, `zy`, `ny`, `f`, `no`).
  - Outputs `outM` (written to memory if $d_3$ / `instruction[3]` is set) and status flags `zr` (out == 0) and `ng` (out < 0).
- **Program Counter (PC) Jump Logic:**
  - Derives positive condition: `pos = !zr & !ng`.
  - Evaluates jump bits against ALU status:
    - `jgt = j3 & pos` (`instruction[0]`)
    - `jeq = j2 & zr` (`instruction[1]`)
    - `jlt = j1 & ng` (`instruction[2]`)
  - Loads PC if `(jgt | jeq | jlt) & isC`; increments otherwise; clears to 0 on `reset == 1`.

### C. `Computer.hdl`
- Interconnects:
  - `ROM32K(address=pc, out=instruction)`
  - `CPU(inM=memOut, instruction=instruction, reset=reset, outM=outM, writeM=writeM, addressM=addressM, pc=pc)`
  - `Memory(in=outM, load=writeM, address=addressM, out=memOut)`

---

## 3. Verification & Test Screenshots
The hardware chips were tested in the Nand2Tetris **Hardware Simulator** using official test scripts:
- `CPU.tst` $\to$ Verified with `cpu_test_result.png` (Comparison ended successfully).
- `Memory.tst` $\to$ Verified with `memory_test_result.png` (Comparison ended successfully).
- `ComputerAdd.tst`, `ComputerMax.tst`, `ComputerRect.tst` $\to$ Verified with `computer_test_result.png` (Comparison ended successfully).

---

## 4. Files in Part A
- `CPU.hdl`: Hack CPU implementation
- `Memory.hdl`: Complete Hack memory space chip
- `Computer.hdl`: Hack computer top-level chip
- `cpu_test_result.png`: Hardware simulator test screenshot for CPU
- `memory_test_result.png`: Hardware simulator test screenshot for Memory
- `computer_test_result.png`: Hardware simulator test screenshot for Computer
