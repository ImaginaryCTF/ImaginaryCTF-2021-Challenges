NAME := string_editor_2
BUILD_PRODUCTS := string_editor_2
SIDE_PRODUCTS :=
DIST := string_editor_2
ADMIN_DIST := ${DIST} flag.txt

include ../../util/Makefile.base

string_editor_2 : string_editor_2.c
	gcc -o string_editor_2 string_editor_2.c -fstack-protector-strong -no-pie -fno-builtin
