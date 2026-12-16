# MAX OS — early kernel development targets.
# This stage compiles the freestanding kernel object only. A bootable ISO
# target will be added after the boot protocol and linker integration land.

CROSS ?= x86_64-elf-
CC := $(CROSS)gcc
CFLAGS := -std=gnu11 -ffreestanding -fno-stack-protector \
          -fno-pic -mno-red-zone -mcmodel=kernel \
          -Wall -Wextra -Werror -O2 -Iinclude
BUILD := build

.PHONY: all clean toolchain-check test
all: $(BUILD)/kernel-main.o

toolchain-check:
	@$(CC) --version

test:
	python3 -m unittest discover -s tests -v

$(BUILD):
	mkdir -p $(BUILD)

$(BUILD)/kernel-main.o: kernel/main.c include/maxos/version.h | $(BUILD)
	$(CC) $(CFLAGS) -c $< -o $@

clean:
	rm -rf $(BUILD)
