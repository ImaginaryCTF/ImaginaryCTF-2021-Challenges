NAME := memory_pile
BUILD_PRODUCTS := memory_pile
SIDE_PRODUCTS :=
DIST := memory_pile libc-2.27.so ld-2.27.so
ADMIN_DIST := ${DIST} flag.txt

include ../../util/Makefile.base

memory_pile : memory_pile.c
	gcc memory_pile.c -o memory_pile -DLIBC_VERSION=27 -L. -lc-2.27
	patchelf --interpreter ./ld-2.27.so memory_pile
	patchelf --replace-needed libc.so.6 ./libc-2.27.so memory_pile
	patchelf --set-rpath ./ memory_pile

