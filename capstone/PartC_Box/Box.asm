// Box.asm  -  Nand2Tetris-I Capstone, K = 07
//
// Box parameters (derived from K = 7):
//   width  = 16 pixels (1 screen word)
//   height = K + 10 = 17 rows
//   top-left word column = K      = 7   (x = 16*7  = 112 px)
//   top-left row         = 10*K   = 70  (y = 70 px)
//   start address = 16384 + 70*32 + 7 = 18631
//
// Outline only: top row = 0xFFFF (-1)
//               15 middle rows = 0x8001 (-32767): left & right pixels
//               bottom row = 0xFFFF (-1)

    @18631
    D=A
    @addr
    M=D            // addr = start of top row

    // ---- top row ----
    D=-1
    @addr
    A=M
    M=D

    // ---- 15 middle rows ----
    @15
    D=A
    @n
    M=D            // n = 15

(MIDDLE)
    @32
    D=A
    @addr
    M=D+M          // addr += 32 (next row)
    @32767
    D=-A           // D = -32767 = 0x8001
    @addr
    A=M
    M=D            // left + right edge pixels
    @n
    M=M-1
    D=M
    @MIDDLE
    D;JGT

    // ---- bottom row ----
    @32
    D=A
    @addr
    M=D+M
    D=-1
    @addr
    A=M
    M=D

(END)
    @END
    0;JMP
