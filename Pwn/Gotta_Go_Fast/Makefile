NAME := gotta_go_fast
BUILD_PRODUCTS := gotta_go_fast gotta_go_fast_deploy
SIDE_PRODUCTS :=
DIST := gotta_go_fast gotta_go_fast.c
ADMIN_DIST := gotta_go_fast_deploy flag.txt ld-2.23.so libc-2.23.so

include ../../util/Makefile.base

gotta_go_fast_deploy : gotta_go_fast
	cp gotta_go_fast gotta_go_fast_deploy
	patchelf --interpreter ./ld-2.23.so gotta_go_fast_deploy
	patchelf --replace-needed libc.so.6 ./libc-2.23.so gotta_go_fast_deploy
	patchelf --set-rpath ./ gotta_go_fast_deploy

gotta_go_fast : Makefile gotta_go_fast.c
	gcc -O3 -o gotta_go_fast gotta_go_fast.c -no-pie -Wl,-z,relro,-z,now -DLIBC_VERSION=23 -L. -lc-2.23 -fstack-protector-all
