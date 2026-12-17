.section .multiboot
.align 8
header_start:
.long 0xe85250d6
.long 0
.long header_end - header_start
.long -(0xe85250d6 + 0 + (header_end - header_start))
.short 0
.short 0
.long 8
header_end:

.section .bss
.align 8
boot_magic: .skip 8
boot_info: .skip 8
.align 16
stack_bottom:
.skip 16384
stack_top:
.align 4096
pml4:
.skip 4096
pdpt:
.skip 4096
pd:
.skip 4096

.section .rodata
.align 8
gdt64:
.quad 0
.quad 0x00AF9A000000FFFF
.quad 0x00AF92000000FFFF
gdt64_end:
gdt64_ptr:
.short gdt64_end - gdt64 - 1
.long gdt64

.section .text.boot
.code32
.global _start
.type _start, @function
_start:
    cli
    mov $stack_top, %esp
    mov %eax, boot_magic
    mov %ebx, boot_info

    # Identity-map the first 1 GiB using 2 MiB pages.
    mov $pml4, %eax
    mov $pdpt, %edx
    or $0x3, %edx
    mov %edx, (%eax)
    mov $pdpt, %eax
    mov $pd, %edx
    or $0x3, %edx
    mov %edx, (%eax)
    mov $pd, %edi
    xor %ecx, %ecx
1:
    mov %ecx, %eax
    shl $21, %eax
    or $0x83, %eax
    mov %eax, (%edi,%ecx,8)
    movl $0, 4(%edi,%ecx,8)
    inc %ecx
    cmp $512, %ecx
    jne 1b

    mov %cr4, %eax
    or $(1 << 5), %eax
    mov %eax, %cr4
    mov $pml4, %eax
    mov %eax, %cr3

    mov $0xC0000080, %ecx
    rdmsr
    or $(1 << 8), %eax
    wrmsr

    lgdt gdt64_ptr
    mov %cr0, %eax
    or $(1 << 31), %eax
    mov %eax, %cr0
    ljmp $0x08, $long_mode_start

.code64
long_mode_start:
    mov $0x10, %ax
    mov %ax, %ds
    mov %ax, %es
    mov %ax, %ss
    xor %ax, %ax
    mov %ax, %fs
    mov %ax, %gs
    mov $stack_top, %rsp
    and $-16, %rsp
    mov boot_magic(%rip), %edi
    mov boot_info(%rip), %esi
    call kernel_main
2:
    hlt
    jmp 2b
