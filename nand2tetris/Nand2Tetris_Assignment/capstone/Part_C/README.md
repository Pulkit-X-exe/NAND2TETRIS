# Part C – Interactive Box Program
**Nand to Tetris – I (ETCCNT301) — School of Engineering & Technology, K.R. Mangalam University**  
**Student Name:** Pulkit Bhardwaj | **Roll Number:** 2501730443 | **Personal Number K:** 43  

---

## 1. Overview & Mathematical Specifications for K = 43

In Part C, an interactive graphics routine is authored in Hack assembly language (`Box.asm`) personalized to parameter $K = 43$:
- **Personal Number $K$:** 43 (derived from the last two digits of roll number `2501730443`)
- **Vertical Start Row:** **Row 43**
- **Box Height:** **20 rows** (Rows 43 to 62 inclusive)
- **Box Width:** 
  $$16 \times ((K \pmod 4) + 1) = 16 \times ((43 \pmod 4) + 1) = 16 \times (3 + 1) = \mathbf{64\text{ pixels}}$$
  *(Requires 4 16-bit words per row: Word 0, Word 1, Word 2, Word 3)*
- **Base Screen Address:**
  $$\text{SCREEN} + 32 \times K = 16384 + (32 \times 43) = 16384 + 1376 = \mathbf{17760} \quad (0\text{x}4560)$$
- **Total Memory Words Drawn:** $20 \text{ rows} \times 4 \text{ words/row} = \mathbf{80\text{ words}}$

---

## 2. Program Logic (`Box.asm`)

1. **Keyboard Polling:**
   - Probes the memory-mapped keyboard register at address `24576` (`KBD`).
   - If `RAM[24576] != 0` (key pressed): `color` is set to `-1` (`0xFFFF`, black).
   - If `RAM[24576] == 0` (key released): `color` is set to `0` (`0x0000`, white).
2. **Screen Initialization:**
   - Base address pointer `addr` is initialized to `17760` (Row 43).
   - Counter `rows_left` is initialized to `20`.
3. **Drawing Loop (`ROW_LOOP`):**
   - In each row iteration:
     - Word 0: Writes `color` to `RAM[addr]`
     - Word 1: Writes `color` to `RAM[addr + 1]`
     - Word 2: Writes `color` to `RAM[addr + 2]` via `target = addr + 2`
     - Word 3: Writes `color` to `RAM[addr + 3]` via `target + 1`
   - Stride: Advances `addr` by 32 words (`addr = addr + 32`) to move down to the next row.
   - Decrements `rows_left` and loops until `rows_left == 0`.
4. **Clear on Key Release:**
   - When the key is released, `KBD` becomes 0, so the exact same loop runs with `color = 0`, resetting all 80 words back to pure white instantly without any screen flicker.

---

## 3. How to Simulate

1. Open the Nand2Tetris **CPU Emulator** (Desktop version or online Web IDE: [https://nand2tetris.github.io/web-ide/cpu/](https://nand2tetris.github.io/web-ide/cpu/)).
2. Click **Load Program** and select `Box.hack` (or `Box.asm`).
3. Set simulation speed to **Fast** and click **Run**.
4. Click on the keyboard interactive area and hold any key:
   - A solid black rectangle (**64 pixels wide × 20 rows tall**) renders at **Row 43**.
   - Release the key: the box immediately clears back to white.

---

## 4. Five-Minute Viva Live Code Modifications

| Modification | Target Line in `Box.asm` | Exact Code Change |
| :--- | :--- | :--- |
| **Move box down (e.g. 10 rows)** | Line 33: `@17760` | Change to `@18080` ($17760 + 32 \times 10 = 18080$) |
| **Move box up (e.g. 5 rows)** | Line 33: `@17760` | Change to `@17600` ($17760 - 32 \times 5 = 17600$) |
| **Change box height (e.g. 30 rows)** | Line 39: `@20` | Change `@20` to `@30` (`rows_left` counter) |
| **Widen box (e.g. 5 words / 80px)** | Line 79 (after Word 3) | Add Word 4 write: `@addr; D=M; @4; D=D+A; @target; M=D; @color; D=M; @target; A=M; M=D` |
| **Invert key behavior** | Lines 22 & 30 | Swap assignments: `M=-1` in no-key branch, `M=0` in `KEY_PRESSED` branch |
