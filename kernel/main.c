#include <stdint.h>
#include "maxos/boot.h"
#include "maxos/version.h"

static volatile uint16_t *const vga = (uint16_t *)0xB8000;
static uint16_t cursor;

static void putc(char c, uint8_t color) {
    if (c == '\n') { cursor = (uint16_t)(((cursor / 80) + 1) * 80); return; }
    if (cursor < 80 * 25) vga[cursor++] = (uint16_t)((uint16_t)color << 8) | (uint8_t)c;
}

static void write(const char *s, uint8_t color) {
    while (*s) putc(*s++, color);
}

static void serial_init(void) {
    const uint16_t p = 0x3F8;
    __asm__ volatile ("outb %0, %1" : : "a"((uint8_t)0x00), "Nd"((uint16_t)(p + 1)));
    __asm__ volatile ("outb %0, %1" : : "a"((uint8_t)0x80), "Nd"((uint16_t)(p + 3)));
    __asm__ volatile ("outb %0, %1" : : "a"((uint8_t)0x03), "Nd"(p));
    __asm__ volatile ("outb %0, %1" : : "a"((uint8_t)0x00), "Nd"((uint16_t)(p + 1)));
    __asm__ volatile ("outb %0, %1" : : "a"((uint8_t)0x03), "Nd"((uint16_t)(p + 3)));
}
static void serial_char(char c) {
    uint8_t ready;
    do { __asm__ volatile ("inb %1, %0" : "=a"(ready) : "Nd"((uint16_t)0x3FD)); }
    while (!(ready & 0x20));
    __asm__ volatile ("outb %0, %1" : : "a"((uint8_t)c), "Nd"((uint16_t)0x3F8));
}
static void serial_write(const char *s) {
    while (*s) { if (*s == '\n') serial_char('\r'); serial_char(*s++); }
}

__attribute__((noreturn))
void kernel_panic(const char *reason) {
    write("\nGENE KERNEL PANIC: ", 0x4F);
    write(reason ? reason : "unknown", 0x4F);
    serial_write("\nGENE KERNEL PANIC: ");
    serial_write(reason ? reason : "unknown");
    for (;;) __asm__ volatile ("cli; hlt");
}

__attribute__((noreturn))
void kernel_main(uint32_t magic, uint32_t info_address) {
    serial_init();
    if (magic != MAXOS_MULTIBOOT2_BOOT_MAGIC) kernel_panic("invalid boot protocol");
    if (info_address == 0) kernel_panic("missing boot information");
    write("MAX OS / GENE kernel\n", 0x0B);
    write("Independent x86_64 kernel bootstrap\n", 0x0F);
    write("Version: " MAXOS_VERSION_STRING "\n", 0x0F);
    write("Boot protocol: Multiboot2 OK\n", 0x0A);
    write("Serial console: OK\n", 0x0A);
    serial_write("MAXOS_BOOT_OK " MAXOS_VERSION_STRING "\n");
    for (;;) __asm__ volatile ("hlt");
}
