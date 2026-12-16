CC ?= cc
CFLAGS ?= -O2 -std=c17 -Wall -Wextra -Werror

all: demo_traps.o

demo_traps.o: demo_traps.c
	$(CC) $(CFLAGS) -c demo_traps.c -o demo_traps.o

test: demo_traps.o
	objdump -d -M intel demo_traps.o > demo_traps.disasm.txt
	python3 isa_gate.py --json demo_traps.report.json demo_traps.disasm.txt

clean:
	rm -f demo_traps.o demo_traps.obj demo_traps.disasm.txt demo_traps.report.json

.PHONY: all test clean
