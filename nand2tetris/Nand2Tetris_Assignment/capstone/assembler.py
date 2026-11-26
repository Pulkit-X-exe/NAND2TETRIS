#!/usr/bin/env python3
"""
Hack Assembler
Nand to Tetris Capstone Project - ETCCNT301
Student: Pulkit Bhardwaj
Roll Number: 2501730443 (Personal Number K = 43)
Extra Feature (K mod 3 = 1):
  For a wrong line, print a clear message with the line number
  (e.g. Line 7: invalid instruction) instead of crashing.
"""

import sys
import os
import re

# Predefined architectural symbols mapping
PREDEFINED_SYMBOLS = {
    "R0": 0, "R1": 1, "R2": 2, "R3": 3, "R4": 4, "R5": 5, "R6": 6, "R7": 7,
    "R8": 8, "R9": 9, "R10": 10, "R11": 11, "R12": 12, "R13": 13, "R14": 14, "R15": 15,
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576
}

# Computation bit patterns (7 bits: a + c1..c6)
COMP_TABLE = {
    # a = 0
    "0": "0101010",
    "1": "0111111",
    "-1": "0111010",
    "D": "0001100",
    "A": "0110000",
    "!D": "0001101",
    "!A": "0110001",
    "-D": "0001111",
    "-A": "0110011",
    "D+1": "0011111",
    "1+D": "0011111",
    "A+1": "0110111",
    "1+A": "0110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "D+A": "0000010",
    "A+D": "0000010",
    "D-A": "0010011",
    "A-D": "0000111",
    "D&A": "0000000",
    "A&D": "0000000",
    "D|A": "0010101",
    "A|D": "0010101",
    # a = 1
    "M": "1110000",
    "!M": "1110001",
    "-M": "1110011",
    "M+1": "1110111",
    "1+M": "1110111",
    "M-1": "1110010",
    "D+M": "1000010",
    "M+D": "1000010",
    "D-M": "1010011",
    "M-D": "1000111",
    "D&M": "1000000",
    "M&D": "1000000",
    "D|M": "1010101",
    "M|D": "1010101",
}

# Destination bit patterns (3 bits: d1..d3)
DEST_TABLE = {
    "": "000",
    "M": "001",
    "D": "010",
    "MD": "011",
    "A": "100",
    "AM": "101",
    "AD": "110",
    "AMD": "111",
}

# Jump bit patterns (3 bits: j1..j3)
JUMP_TABLE = {
    "": "000",
    "JGT": "001",
    "JEQ": "010",
    "JGE": "011",
    "JLT": "100",
    "JNE": "101",
    "JLE": "110",
    "JMP": "111",
}

# Valid symbol naming pattern for Hack variables and labels:
# Cannot start with a digit; can contain letters, digits, _, ., $, :
VALID_SYMBOL_REGEX = re.compile(r"^[a-zA-Z_.$:][a-zA-Z0-9_.$:]*$")


def clean_line(line):
    """Strip comments and surrounding whitespace."""
    comment_pos = line.find("//")
    if comment_pos != -1:
        line = line[:comment_pos]
    return line.strip().replace(" ", "")


def assemble(source_path):
    """
    Two-pass Hack assembler.
    Returns True if assembly succeeded, False if any invalid instructions were detected.
    """
    if not os.path.exists(source_path):
        print(f"Error: file not found: {source_path}")
        return False

    with open(source_path, "r", encoding="utf-8") as f:
        raw_lines = f.readlines()

    # Pass 1: Strip comments/blanks, record line numbers, build label symbol table
    symbol_table = PREDEFINED_SYMBOLS.copy()
    labels_dict = {}
    instructions = []  # List of tuples: (cleaned_line, original_line_num)
    rom_address = 0
    errors = []

    for line_idx, raw_line in enumerate(raw_lines, start=1):
        cleaned = clean_line(raw_line)
        if not cleaned:
            continue

        # Check for label declaration (LABEL)
        if cleaned.startswith("(") and cleaned.endswith(")"):
            label = cleaned[1:-1]
            if not VALID_SYMBOL_REGEX.match(label):
                errors.append(f"Line {line_idx}: invalid label name '({label})'")
            else:
                symbol_table[label] = rom_address
                labels_dict[label] = rom_address
        elif cleaned.startswith("(") and not cleaned.endswith(")"):
            errors.append(f"Line {line_idx}: unclosed label declaration '{cleaned}'")
        else:
            instructions.append((cleaned, line_idx))
            rom_address += 1

    # Pass 2: Translate instructions to 16-bit binary, allocate variables, validate syntax
    binary_lines = []
    variables_dict = {}
    next_var_address = 16

    for inst, line_num in instructions:
        if inst.startswith("@"):
            # A-instruction: @value
            value = inst[1:]
            if not value:
                errors.append(f"Line {line_num}: invalid instruction '{inst}' (missing address/symbol after @)")
                continue

            if value.isdigit():
                addr = int(value)
                if addr > 32767:
                    errors.append(f"Line {line_num}: invalid instruction '{inst}' (constant exceeds 15-bit address space: {addr})")
                    continue
            else:
                if not VALID_SYMBOL_REGEX.match(value):
                    errors.append(f"Line {line_num}: invalid instruction '{inst}' (illegal symbol name '{value}')")
                    continue

                if value not in symbol_table:
                    symbol_table[value] = next_var_address
                    variables_dict[value] = next_var_address
                    next_var_address += 1
                addr = symbol_table[value]

            # 16-bit binary: leading 0 followed by 15-bit address
            binary_code = format(addr, "016b")
            binary_lines.append(binary_code)

        else:
            # C-instruction parsing: [dest=]comp[;jump]
            dest = ""
            jump = ""
            comp = inst

            if "=" in comp:
                parts = comp.split("=")
                if len(parts) != 2:
                    errors.append(f"Line {line_num}: invalid instruction '{inst}' (multiple '=' characters)")
                    continue
                dest, comp = parts[0], parts[1]

            if ";" in comp:
                parts = comp.split(";")
                if len(parts) != 2:
                    errors.append(f"Line {line_num}: invalid instruction '{inst}' (multiple ';' characters)")
                    continue
                comp, jump = parts[0], parts[1]

            # Validate destination
            if dest not in DEST_TABLE:
                errors.append(f"Line {line_num}: invalid instruction '{inst}' (unknown destination '{dest}')")
                continue

            # Validate computation
            if comp not in COMP_TABLE:
                errors.append(f"Line {line_num}: invalid instruction '{inst}' (unknown computation '{comp}')")
                continue

            # Validate jump
            if jump not in JUMP_TABLE:
                errors.append(f"Line {line_num}: invalid instruction '{inst}' (unknown jump condition '{jump}')")
                continue

            c_bits = COMP_TABLE[comp]
            d_bits = DEST_TABLE[dest]
            j_bits = JUMP_TABLE[jump]

            binary_code = f"111{c_bits}{d_bits}{j_bits}"
            binary_lines.append(binary_code)

    # Check for syntax errors (K mod 3 = 1 extra feature)
    if errors:
        print("\n--- Assembler Error Report (K mod 3 = 1 Feature) ---")
        for err in errors:
            print(f"  {err}")
        print(f"\nAssembly halted: {len(errors)} error(s) found. No output file written.")
        return False

    # Write .hack output file
    output_path = os.path.splitext(source_path)[0] + ".hack"
    with open(output_path, "w", encoding="utf-8") as f:
        for b in binary_lines:
            f.write(b + "\n")

    print(f"Assembled successfully: {output_path} ({len(binary_lines)} instructions)")

    # Export symbol table
    symbols_output_path = os.path.join(os.path.dirname(source_path) or ".", "symbols.txt")
    with open(symbols_output_path, "w", encoding="utf-8") as f:
        f.write("=== HACK ASSEMBLER SYMBOL TABLE ===\n")
        f.write(f"Student: Pulkit Bhardwaj | Roll: 2501730443 | K = 43\n\n")
        f.write("=== LABELS ===\n")
        f.write(f"{'Label Name':<25} {'ROM Address':<15}\n")
        f.write("-" * 40 + "\n")
        for lbl, addr in labels_dict.items():
            f.write(f"{lbl:<25} {addr:<15}\n")

        f.write("\n=== USER VARIABLES ===\n")
        f.write(f"{'Variable Name':<25} {'RAM Address':<15}\n")
        f.write("-" * 40 + "\n")
        for var, addr in variables_dict.items():
            f.write(f"{var:<25} {addr:<15}\n")

        f.write("\n=== PREDEFINED ARCHITECTURAL SYMBOLS ===\n")
        f.write(f"{'Symbol Name':<25} {'Address':<15}\n")
        f.write("-" * 40 + "\n")
        for sym, addr in PREDEFINED_SYMBOLS.items():
            f.write(f"{sym:<25} {addr:<15}\n")

    print(f"Symbols exported to: {symbols_output_path}")
    return True


if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_file = sys.argv[1]
    else:
        # Automatically search for Box.asm across common relative paths
        script_dir = os.path.dirname(os.path.abspath(__file__))
        candidates = [
            os.path.join(script_dir, "..", "Part_C", "Box.asm"),
            os.path.join(script_dir, "Box.asm"),
            os.path.join(os.getcwd(), "capstone", "Part_C", "Box.asm"),
            os.path.join(os.getcwd(), "Part_C", "Box.asm"),
            os.path.join(os.getcwd(), "Box.asm"),
        ]
        target_file = None
        for c in candidates:
            if os.path.exists(c):
                target_file = os.path.abspath(c)
                break

        # If still not found, search recursively around workspace
        if not target_file:
            search_base = os.path.abspath(os.path.join(script_dir, ".."))
            for root, dirs, files in os.walk(search_base):
                if "Box.asm" in files:
                    target_file = os.path.join(root, "Box.asm")
                    break

    if not target_file or not os.path.exists(target_file):
        print("Usage: python assembler.py <file.asm>")
        sys.exit(1)

    print(f"Target assembly file: {target_file}")
    success = assemble(target_file)
    sys.exit(0 if success else 1)
