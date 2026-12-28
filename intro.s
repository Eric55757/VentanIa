.intel_syntax noprefix
.text
init:
 sub rsp,40
 call read_option
 add rsp,40
 test al,1
 jz done
 vmovq r10,xmm0
 shr r10,38
 sub r10d,0x100f800
 cmp r10d,10
 jb done
 cmp r10d,120
 ja done
 mov DWORD PTR [rip+target],r10d
 vcvtsi2sd xmm0,xmm0,r10d
done:
 ret
.balign 128
tick:
 mov r13d,1
 cmp DWORD PTR [rip+target],0
 je finish
 cmp BYTE PTR [rip+rendered],0
 je finish
 mov r13,QWORD PTR ds:0x7ffe0008
 cmp QWORD PTR [rip+deadline],0
 jne check
 add r13,150000000
 mov QWORD PTR [rip+deadline],r13
 mov r13d,1
 mov ecx,30
 mov DWORD PTR [rip+current],ecx
 jmp live
check:
 cmp r13,QWORD PTR [rip+deadline]
 jb reset
 mov r13d,1
 xor ecx,ecx
 xchg DWORD PTR [rip+target],ecx
 test ecx,ecx
 jz finish
 mov DWORD PTR [rip+current],ecx
 jmp live
reset:
 mov r13d,1
finish:
 ret


.balign 256
startaudio:
 mov BYTE PTR [rip+rendered],1
 mov rax,QWORD PTR [rip+loglevel]
 ret
