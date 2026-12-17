#ifndef MAXOS_BOOT_H
#define MAXOS_BOOT_H
#include <stdint.h>
#define MAXOS_MULTIBOOT2_BOOT_MAGIC 0x36d76289u
struct maxos_boot_tag { uint32_t type; uint32_t size; };
struct maxos_boot_info { uint32_t total_size; uint32_t reserved; };
#endif
