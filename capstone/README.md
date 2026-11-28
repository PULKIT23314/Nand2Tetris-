# Nand2Tetris-I Capstone - "Make the Computer Draw a Box"
Roll number K = 07

## Contents
- PartA_Hardware/  CPU.hdl, Memory.hdl, Computer.hdl  (Project 5)
- PartB_Assembler/ assembler.py (own 2-pass assembler), Add.asm test, verify_box.py
- PartC_Box/       Box.asm, Box.hack (produced by assembler.py)

## Part A - test in the official Hardware Simulator
Copy the 3 .hdl files into nand2tetris/projects/5/ and load with the
official CPU.tst / Memory.tst / ComputerAdd.tst / ComputerMax.tst / ComputerRect.tst.
Chips used: Mux16, ARegister, DRegister, ALU, PC, DMux, Mux4Way16, RAM16K,
Screen, Keyboard, ROM32K (built-ins / earlier projects).

## Part B - assembler
    python assembler.py ../PartC_Box/Box.asm      # -> Box.hack
Pass 1 records (LABEL) -> next ROM address. Pass 2 converts:
A-instr: '0' + 15-bit binary. C-instr: '111' + a/comp(7) + dest(3) + jump(3).
Unknown symbols become variables starting at RAM[16].

## Part C - demo
CPU Emulator -> Load Program -> Box.hack -> Animate: "No animation"/Fast -> Run.
Open the Screen view.

Box (K = 7):  width 16 px, height K+10 = 17 rows, outline.
Top-left at word column K=7 (x=112), row 10*K=70. First address 16384+70*32+7 = 18631.
Top/bottom rows = 0xFFFF; middle rows = 0x8001 (left+right pixel).
