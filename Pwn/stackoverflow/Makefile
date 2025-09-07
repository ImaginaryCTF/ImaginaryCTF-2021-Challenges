NAME := stackoverflow
BUILD_PRODUCTS := stackoverflow
SIDE_PRODUCTS :=
DIST := stackoverflow
ADMIN_DIST := stackoverflow flag.txt

include ../../util/Makefile.base

stackoverflow : stackoverflow.c
	gcc -o stackoverflow -fno-stack-protector stackoverflow.c
