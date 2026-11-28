#!/usr/bin/env python3
"""
Hack Assembler (Nand2Tetris Project 6) - written from scratch.
Usage:  python assembler.py Prog.asm        -> writes Prog.hack

Two passes:
  Pass 1: walk the file, record each (LABEL) -> ROM address of the NEXT instruction.
  Pass 2: translate A- and C-instructions to 16-bit binary strings,
          allocating variables from RAM address 16 upward.
"""
import sys
import os

# ---------------- translation tables ----------------
COMP = {  # a-bit + c1..c6
    '0':   '0101010', '1':   '0111111', '-1':  '0111010',
    'D':   '0001100', 'A':   '0110000', '!D':  '0001101',
    '!A':  '0110001', '-D':  '0001111', '-A':  '0110011',
    'D+1': '0011111', 'A+1': '0110111', 'D-1': '0001110',
    'A-1': '0110010', 'D+A': '0000010', 'D-A': '0010011',
    'A-D': '0000111', 'D&A': '0000000', 'D|A': '0010101',
    'M':   '1110000', '!M':  '1110001', '-M':  '1110011',
    'M+1': '1110111', 'M-1': '1110010', 'D+M': '1000010',
    'D-M': '1010011', 'M-D': '1000111', 'D&M': '1000000',
    'D|M': '1010101',
}
DEST = {'': '000', 'M': '001', 'D': '010', 'MD': '011',
        'A': '100', 'AM': '101', 'AD': '110', 'AMD': '111'}
JUMP = {'': '000', 'JGT': '001', 'JEQ': '010', 'JGE': '011',
        'JLT': '100', 'JNE': '101', 'JLE': '110', 'JMP': '111'}

SYMBOLS = {'SP': 0, 'LCL': 1, 'ARG': 2, 'THIS': 3, 'THAT': 4,
           'SCREEN': 16384, 'KBD': 24576}
SYMBOLS.update({f'R{i}': i for i in range(16)})


def clean(line):
    """Strip comments and ALL whitespace."""
    return line.split('//')[0].replace(' ', '').replace('\t', '').strip()


def first_pass(lines, table):
    rom = 0
    for ln in lines:
        if ln.startswith('('):
            table[ln[1:-1]] = rom     # label points to next instruction
        else:
            rom += 1


def encode_c(ln):
    dest, jump = '', ''
    if '=' in ln:
        dest, ln = ln.split('=', 1)
    if ';' in ln:
        ln, jump = ln.split(';', 1)
    comp = ln
    if comp not in COMP or dest not in DEST or jump not in JUMP:
        raise ValueError(f'Bad C-instruction: {ln!r}')
    return '111' + COMP[comp] + DEST[dest] + JUMP[jump]


def assemble(src_lines):
    lines = [c for c in (clean(l) for l in src_lines) if c]
    table = dict(SYMBOLS)
    first_pass(lines, table)

    out, next_var = [], 16
    for ln in lines:
        if ln.startswith('('):
            continue
        if ln.startswith('@'):
            sym = ln[1:]
            if sym.isdigit():
                val = int(sym)
            else:
                if sym not in table:
                    table[sym] = next_var
                    next_var += 1
                val = table[sym]
            out.append(format(val, '016b'))   # leading bit 0 = A-instruction
        else:
            out.append(encode_c(ln))
    return out


def main():
    if len(sys.argv) != 2 or not sys.argv[1].endswith('.asm'):
        sys.exit('Usage: python assembler.py <file.asm>')
    path = sys.argv[1]
    with open(path) as f:
        binary = assemble(f.readlines())
    outpath = os.path.splitext(path)[0] + '.hack'
    with open(outpath, 'w') as f:
        f.write('\n'.join(binary) + '\n')
    print(f'{path} -> {outpath}  ({len(binary)} instructions)')


if __name__ == '__main__':
    main()
