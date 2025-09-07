NAME := fake_canary
BUILD_PRODUCTS := fake_canary
SIDE_PRODUCTS :=
DIST := fake_canary
ADMIN_DIST := ${DIST} flag.txt

include ../../util/Makefile.base

fake_canary : fake_canary.c
	gcc -o fake_canary -fno-stack-protector -no-pie fake_canary.c
