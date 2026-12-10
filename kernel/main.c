#include <stdint.h>

/* Freestanding MAX OS kernel bootstrap. No libc or Linux kernel APIs. */

#if defined(__x86_64__)
static inline void outb(uint16_t port, uint8_t value) {
    __asm__ volatile ("outb %0, %1" : : "a"(value), "Nd"(port));
}

static inline uint8_t inb(uint16_t port) {
    uint8_t value;
    __asm__ volatile ("inb %1, %0" : "=a"(value) : "Nd"(port));
    return value;
}

static void serial_init(void) {
    outb(0x3F9, 0x00);
    outb(0x3FB, 0x80);
    outb(0x3F8, 0x03);
    outb(0x3F9, 0x00);
    outb(0x3FB, 0x03);
    outb(0x3FA, 0xC7);
    outb(0x3FC, 0x0B);
}

static void serial_write_char(char c) {
    for (uint32_t spin = 0; spin < 1000000; ++spin) {
        if (inb(0x3FD) & 0x20) {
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

/* Invoked by the architecture-specific boot entry once handoff is complete. */
__attribute__((noreturn))
void kernel_main(void) {
    serial_init();
    serial_write("\nMAX OS kernel bootstrap\n");
    serial_write("Architecture: x86_64\n");
    serial_write("Milestone: serial console initialization\n");

    for (;;) {
#if defined(__x86_64__)
        __asm__ volatile ("hlt");
#else
        for (;;) { }
#endif
    }
}
