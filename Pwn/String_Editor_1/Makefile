NAME := string_editor_1
BUILD_PRODUCTS := string_editor_1
SIDE_PRODUCTS :=
DIST := string_editor_1
ADMIN_DIST := ${DIST} flag.txt

include ../../util/Makefile.base

string_editor_1 : string_editor_1.c
	gcc -o string_editor_1 string_editor_1.c -fstack-protector-strong
