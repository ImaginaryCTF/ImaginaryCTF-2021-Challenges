bits 64

section .data
    msg: db 0xad, 0xa7, 0xb0, 0xa2, 0xbf, 0xb0, 0xac, 0xb6, 0xf7, 0xf7, 0x9b, 0xce
    len: db 12
    fake: db "jctf{red_and_fake_flags_form_an_equivalence_class}"

section .text
global _start
_start:
    xor rax, rax
    mov byte al, [len]
    mov rdi, msg
.loop:
    test rax, rax
    jz .endloop
    dec rax
    mov byte dl, [rdi+rax]
    xor dl, 0xc4
    mov byte [rdi+rax], dl
    jmp .loop
.endloop:

    mov rax, 1
    mov rdi, 1
    mov rsi, msg
    mov byte dl, [len]
    syscall

    xor rbx, rbx
    mov al, 60
    syscall

