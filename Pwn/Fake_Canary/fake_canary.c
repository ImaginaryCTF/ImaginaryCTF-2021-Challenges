#include <stdio.h>

int main() {
  setvbuf(stdout, 0, 2, 0);
  long canary=0xdeadbeef;
  char inp[40];
  puts("Welcome to Stack Smasher!");
  puts("What's your name?");
  gets(inp);
  if (canary != 0xdeadbeef) {
    puts("**HACKER DETECTED! Program aborted**");
    exit(-1);
  }
}

int win() {
  system("/bin/sh");
}
