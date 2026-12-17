# MAX OS / GENE — freestanding x86_64 kernel
CC ?= gcc
LD ?= ld
CFLAGS := -m64 -std=gnu11 -ffreestanding -fno-stack-protector -fno-pic -fno-pie -mno-red-zone -mcmodel=kernel -Wall -Wextra -Werror -O2 -Iinclude
ASFLAGS := -m64 -ffreestanding -fno-pic -fno-pie
BUILD := build
KERNEL := $(BUILD)/maxos.elf

.PHONY: all clean test kernel kernel-iso toolchain-check
all: kernel
kernel: $(KERNEL)
kernel-iso: $(BUILD)/maxos.iso
test:
	python3 -m unittest discover -s tests -v
toolchain-check:
	$(CC) --version
	$(LD) --version

$(BUILD):
	mkdir -p $(BUILD)
$(BUILD)/boot.o: kernel/boot.S | $(BUILD)
	$(CC) $(ASFLAGS) -c $< -o $@
$(BUILD)/main.o: kernel/main.c include/maxos/version.h include/maxos/boot.h | $(BUILD)
	$(CC) $(CFLAGS) -c $< -o $@
$(KERNEL): $(BUILD)/boot.o $(BUILD)/main.o kernel/linker.ld
	$(LD) -m elf_x86_64 -nostdlib -z max-page-size=0x1000 -T kernel/linker.ld -o $@ $(BUILD)/boot.o $(BUILD)/main.o
$(BUILD)/maxos.iso: $(KERNEL) boot/grub/grub.cfg
	mkdir -p $(BUILD)/iso/boot/grub
	cp $(KERNEL) $(BUILD)/iso/boot/maxos.elf
	cp boot/grub/grub.cfg $(BUILD)/iso/boot/grub/grub.cfg
	grub-mkrescue -o $@ $(BUILD)/iso
clean:
	rm -rf $(BUILD)
