# Nand to Tetris - Capstone Project: Make the Computer Draw a Box
**Course:** Nand to Tetris – I (ETCCNT301)  
**Institution:** School of Engineering & Technology, K.R. Mangalam University  
**Student Name:** Pulkit Bhardwaj  
**Roll Number:** 2501730443  
**Personal Number (K):** 43  

---

## Project Overview

This capstone project implements an end-to-end computer engineering system across three integrated phases:
1. **Part A - Computer Hardware Architecture (HDL):** Synthesizing the complete Hack computer platform (`CPU.hdl`, `Memory.hdl`, `Computer.hdl`) and passing all official test scripts (`Memory.tst`, `CPU.tst`, `ComputerAdd.tst`, `ComputerMax.tst`, `ComputerRect.tst`).
2. **Part B - Custom Python Assembler (`assembler.py`):** Authoring an autonomous two-pass assembler translating Hack assembly (`.asm`) into 16-bit binary machine code (`.hack`) with the required $K \pmod 3 = 1$ extra feature (line-number error reporting for invalid instructions without crashing).
3. **Part C - Interactive Box Application (`Box.asm` & `Box.hack`):** A Hack machine language program that polls the keyboard register in real time to render a personalized black rectangular box on the screen while any key is pressed, and clears it immediately upon release.

---

## Specifications for K = 43

| Parameter | Mathematical Rule / Formula | Calculated Value for K = 43 |
| :--- | :--- | :--- |
| **Personal Number $K$** | Last 2 digits of Roll Number (`2501730443`) | **$K = 43$** |
| **Assembler Extra Feature** | $K \pmod 3$ ($0$: `symbols.txt`, $1$: line error msg, $2$: warning) | **$43 \pmod 3 = 1$** (Line-number error reporting without crash) |
| **Box Vertical Start** | Row $K$ | **Row 43** |
| **Box Height** | Fixed specification: 20 rows | **20 rows** (Rows 43 to 62 inclusive) |
| **Box Width** | $16 \times ((K \pmod 4) + 1)$ pixels from left edge | $16 \times ((43 \pmod 4) + 1) = 16 \times 4 =$ **64 pixels** (4 words) |
| **Base Screen Address** | $\text{SCREEN} + 32 \times K$ (where $\text{SCREEN} = 16384$) | $16384 + (32 \times 43) =$ **17760** (`0x4560`) |
| **Words per Display Row** | Width / 16 bits per word | **4 words** (Words 0, 1, 2, 3 covering pixels 0..63) |

---

## Repository Structure

```
capstone/
├── Part_A/                         # Part A: Hardware Architecture
│   ├── CPU.hdl                     # Hack CPU implementation
│   ├── Memory.hdl                  # Complete Hack memory space (RAM, Screen, Keyboard)
│   ├── Computer.hdl                # Top-level computer chip (CPU + Memory + ROM32K)
│   ├── cpu_test_result.png         # Hardware Simulator test verification for CPU.hdl
│   ├── memory_test_result.png      # Hardware Simulator test verification for Memory.hdl
│   ├── computer_test_result.png    # Hardware Simulator test verification for Computer.hdl
│   └── README.md                   # Part A comprehensive technical documentation
│
├── Part_B/                         # Part B: Custom Python Assembler
│   ├── assembler.py                # Two-pass Python assembler (with K mod 3 = 1 feature)
│   ├── symbols.txt                 # Symbol table export (Labels, Variables, Predefined)
│   ├── tests/                      # Official test benchmarks
│   │   ├── Add.asm & Add.hack      # 6 instructions (exact match)
│   │   ├── Max.asm & Max.hack      # 16 instructions (exact match)
│   │   ├── Rect.asm & Rect.hack    # 25 instructions (exact match)
│   │   └── test_invalid.asm        # Verifies line-number error reporting without crash
│   └── README.md                   # Part B comprehensive technical documentation
│
├── Part_C/                         # Part C: Interactive Box Program
│   ├── Box.asm                     # Box drawing application in Hack assembly (K = 43)
│   ├── Box.hack                    # 16-bit binary machine code assembled from Box.asm
│   ├── box_emulator_result.png     # CPU Emulator verification running Box.hack (Row 43, 64x20)
│   └── README.md                   # Part C comprehensive technical documentation
│
└── Capstone_Report_Pulkit_2501730443.pdf # PDF Report inside capstone folder
```

---

## How to Run

### 1. Running the Assembler
To assemble `Box.asm` into `Box.hack`:
```bash
python capstone/Part_B/assembler.py capstone/Part_C/Box.asm
```
*Output:*
```
Assembled successfully: capstone/Part_C/Box.hack (52 instructions)
Symbols exported to: capstone/Part_C/symbols.txt
```

### 2. Testing the K mod 3 = 1 Error Feature
To verify that the assembler catches invalid instructions with line numbers instead of crashing:
```bash
python capstone/Part_B/assembler.py capstone/Part_B/tests/test_invalid.asm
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

### 3. Simulating the Box in CPU Emulator
1. Open the Nand2Tetris **CPU Emulator** (Desktop version or Web IDE: [https://nand2tetris.github.io/web-ide/cpu/](https://nand2tetris.github.io/web-ide/cpu/)).
2. Click **Load Program** and select `capstone/Box.hack` (or `capstone/Box.asm`).
3. Set simulation speed to **Fast** and click **Run**.
4. Click on the keyboard interactive area and hold any key:
   - A solid black rectangle (**64 pixels wide × 20 rows tall**) renders at **Row 43** (Screen address `17760`).
   - Releasing the key clears the rectangle back to pure white instantly without flickering.

### 4. Testing HDL Chips in Hardware Simulator
Load `Memory.hdl`, `CPU.hdl`, or `Computer.hdl` with their corresponding `.tst` scripts (`Memory.tst`, `CPU.tst`, `ComputerAdd.tst`, etc.) in the Hardware Simulator ([https://nand2tetris.github.io/web-ide/hardware/](https://nand2tetris.github.io/web-ide/hardware/)). All chips pass comparison tests successfully.

---

## Viva Defense Guide (5-Minute Viva Preparation)

During the viva evaluation, you may be asked to explain your code and make a live modification on the spot. Refer to the quick reference guide below:

### 1. Live Code Modifications in `Box.asm`
| Requested Live Modification | Target Line in `Box.asm` | Exact Modification |
| :--- | :--- | :--- |
| **Move box down (e.g. down 10 rows)** | Line 33: `@17760` | Change to `@18080` (since $17760 + 32 \times 10 = 18080$). |
| **Move box up (e.g. up 5 rows)** | Line 33: `@17760` | Change to `@17600` (since $17760 - 32 \times 5 = 17600$). |
| **Change box height (e.g. to 30 rows)** | Line 39: `@20` | Change `@20` to `@30` (modifies the `rows_left` countdown counter). |
| **Widen box (e.g. to 5 words / 80px)** | Line 79 (after Word 3 draw) | Add: `@addr; D=M; @4; D=D+A; @target; M=D; @color; D=M; @target; A=M; M=D` |
| **Invert key behavior (black by default, white when pressed)** | Lines 22 & 30 (color setup) | In `KEY_PRESSED`, set `M=0`. In the no-key branch, set `M=-1`. |

### 2. Key Theoretical Questions to Ace the Viva
1. **How does `Memory.hdl` decode addresses?**
   - Address bit `address[14]` selects between RAM16K (`0`) and Memory-Mapped I/O (`1`).
   - When `address[14] == 1`, bit `address[13]` selects between Screen (`0`, range 0x4000–0x5FFF) and Keyboard (`1`, address 0x6000 / 24576).
2. **How does `CPU.hdl` decide whether to jump?**
   - The ALU outputs `zr` (out == 0) and `ng` (out < 0).
   - From these, positive is derived: `pos = !zr & !ng`.
   - Jump conditions match: `jgt = j3 & pos`, `jeq = j2 & zr`, `jlt = j1 & ng`.
   - Jump passes if `jgt | jeq | jlt` is true and `instruction[15] == 1` (C-instruction).
3. **How does the two-pass assembler handle symbols?**
   - **Pass 1:** Scans the code, strips whitespace and comments, and maps labels like `(LOOP)` to the current ROM line address without generating binary code.
   - **Pass 2:** Re-scans instructions. Numbers become direct 15-bit constants; known labels are replaced with their ROM addresses; new variables are dynamically assigned RAM addresses starting at `16` ($16, 17, 18, \dots$).
4. **Why is the screen row stride 32?**
   - Hack screen is 512 pixels wide.
   - Each memory word holds 16 pixels.
   - $512 / 16 = 32$ words per horizontal row.
   - Therefore, moving vertically down by 1 row requires adding 32 to the memory address.

---

## Submission Checklist
- [x] **HDL files:** `CPU.hdl`, `Memory.hdl`, `Computer.hdl` passing official tests.
- [x] **Assembler:** `assembler.py` with two-pass symbol resolution and $K \pmod 3 = 1$ line error reporting.
- [x] **Graphics Application:** `Box.asm` tailored for $K = 43$ (Row 43, 64px width, 20px height) and assembled into `Box.hack`.
- [x] **Verification Assets:** Hardware simulator and CPU emulator screenshots.
- [x] **Report:** 4-page publication-quality PDF report (`Capstone_Report_Pulkit_2501730443.pdf`) submitted on ZOSIMA.
