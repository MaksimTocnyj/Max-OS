#include <stddef.h>
#include <stdint.h>

/*
 * MAX OS kernel bootstrap.
 *
 * This file is intentionally freestanding: no libc, hosted runtime, or Linux
 * kernel APIs are used. The boot protocol entry stub and linker script are
 * supplied by the build integration milestone.
 */

#if defined(__x86_64__)
static inline void outb(uint16_t port, uint8_t value) {
    __asm__ volatile ("outb %0, %1" : : "a"(value), "Nd"(port));
}

static void serial_init(void) {
    outb(0x3F8 + 1, 0x00);
    outb(0x3F8 + 3, 0x80);
    outb(0x3F8 + 0, 0x03);
    outb(0x3F8 + 1, 0x00);
    outb(0x3F8 + 3, 0x03);
    outb(0x3F8 + 2, 0xC7);
    outb(0x3F8 + 4, 0x0B);
}

static void serial_write_char(char c) {
    /* Wait for the UART transmit holding register to become empty. */
    for (uint32_t spin = 0; spin < 1000000; ++spin) {
        uint8_t status;
        __asm__ volatile ("inb %1, %0" : "=a"(status) : "Nd"((uint16_t)0x3FD));
        if (status & 0x20) {
            outb(0x3F8, (uint8_t)c);
            return;
        }
    }
}

static void serial_write(const char *s) {
    while (*s) {
        if (*s == '\n') serial_write_char('\r');
        serial_write_char(*s++);
    }
}
#else
static void serial_init(void) {}
static void serial_write(const char *s) { (void)s; }
#endif

__attribute__((noreturn))
void kernel_panic(const char *reason) {
    serial_write("\n[MAX OS] KERNEL PANIC: ");
    serial_write(reason ? reason : "unknown");
    serial_write("\n");
    for (;;) {
#if defined(__x86_64__)
        __asm__ volatile ("cli; hlt");
#else
        for (;;) { }
#endif
    }
}

/* Called by the architecture-specific boot entry after basic CPU setup. */
__attribute__((noreturn))
void kernel_main(void) {
    serial_init();
    serial_write("\n");
    serial_write("  __  __ _    __  __   ___  ____\n");
    serial_write(" |  \/  / |  |  \/  | / _ \/ ___|\n");
    serial_write(" | |\/| | |  | |\/| || | | \___ \\n");
    serial_write(" | |  | | |__| |  | || |_| |___) |\n");
    serial_write(" |_|  |_|____|_|  |_| \___/|____/\n");
    serial_write("[MAX OS] Kernel bootstrap reached.\n");
    serial_write("[MAX OS] Milestone: serial console bring-up.\n");

    for (;;) {
#if defined(__x86_64__)
        __asm__ volatile ("hlt");
#else
        for (;;) { }
#endif
    }
}
