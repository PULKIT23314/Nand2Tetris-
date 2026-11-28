import sys
prog=[int(l,2) for l in open(sys.argv[1]).read().split()]
RAM=[0]*32768; A=D=pc=0
def s(x): x&=0xFFFF; return x-65536 if x&0x8000 else x
for _ in range(5000):
    i=prog[pc]
    if not i&0x8000: A=i; pc+=1; continue
    a=(i>>12)&1; c=(i>>6)&0x3F; d=(i>>3)&7; j=i&7
    y=RAM[A] if a else A; x=D
    tbl={0b101010:0,0b111111:1,0b111010:-1,0b001100:x,0b110000:y,0b001101:~x,0b110001:~y,0b001111:-x,0b110011:-y,0b011111:x+1,0b110111:y+1,0b001110:x-1,0b110010:y-1,0b000010:x+y,0b010011:x-y,0b000111:y-x,0b000000:x&y,0b010101:x|y}
    o=s(tbl[c]); oldA=A
    if d&1: RAM[oldA]=o&0xFFFF
    if d&2: D=o
    if d&4: A=o&0xFFFF
    jmp=(j&1 and o>0) or (j&2 and o==0) or (j&4 and o<0)
    pc=oldA if jmp else pc+1
rows=sorted({(k-16384)//32 for k in range(16384,24576) if RAM[k]})
print("rows",rows[0],"to",rows[-1],"count",len(rows))
for r in (70,71,86,87):
    print(r,[(k-16384)%32 for k in range(16384+r*32,16384+r*32+32) if RAM[k]],[hex(RAM[k]) for k in range(16384+r*32,16384+r*32+32) if RAM[k]])
