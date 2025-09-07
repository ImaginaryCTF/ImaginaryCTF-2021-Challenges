NAME := chimaera
BUILD_PRODUCTS := chimaera.pdf
SIDE_PRODUCTS := elf elf.o
DIST := chimaera.pdf
ADMIN_DIST :=

include ../../util/Makefile.base

chimaera.pdf : genpdf.py elf
	python genpdf.py

genpdf_template.py : pdf.ps
	ps2pdf pdf.ps pdf.pdf
	pdf-parser -g pdf.pdf > genpdf_template.py

elf : elf.o
	ld.gold elf.o -o elf
	strip -s -R .note.gnu.gold-version elf

elf.o : elf.s
	nasm -f elf64 -o elf.o elf.s
