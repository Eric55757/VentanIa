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
 je menu_tick
 cmp BYTE PTR [rip+rendered],0
 je finish
 mov r13,QWORD PTR [rip+clocktest]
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

.balign 32
menu_tick:
 mov r13,QWORD PTR [rip+until]
 cmp r13,QWORD PTR [rip+clocktest]
 jbe leave_menu
 mov r13d,1
 cmp DWORD PTR [rip+saved],0
 jne menu_done
 mov ecx,DWORD PTR [rip+current]
 cmp ecx,10
 jb menu_done
 cmp ecx,30
 jae menu_done
 mov DWORD PTR [rip+saved],ecx
 mov ecx,30
 jmp apply_menu
leave_menu:
 mov r13d,1
 cmp DWORD PTR [rip+saved],0
 je menu_done
 mov ecx,DWORD PTR [rip+saved]
 mov DWORD PTR [rip+saved],0
 cmp DWORD PTR [rip+current],30
 jne menu_done
apply_menu:
 mov DWORD PTR [rip+current],ecx
 jmp live
menu_done:
 ret
.balign 16
observe:
 lea rcx,[rip+maplabel]
 cmp rax,rcx
 je active
 xor ecx,ecx
 jmp record
active:
 mov rcx,QWORD PTR [rip+clocktest]
 add rcx,5000000
record:
 mov QWORD PTR [rip+until],rcx
 add rsp,40
 pop rbx
 pop rbp
 pop rdi
 pop rsi
 ret

.global report
report:
 push rsi
 push rdi
 push rbp
 push rbx
 sub rsp,40
 mov rax,rcx
 jmp observe
.global runframe, init, startaudio
read_option:
 mov eax,1
 ret
live:
 mov DWORD PTR [rip+result],ecx
 inc DWORD PTR [rip+calls]
 ret
runframe:
 push r13
 sub rsp,32
 call tick
 add rsp,32
 pop r13
 ret
