#include <stdio.h>

char random_text[4096] = "Never gonna give you up \
Never gonna let you down \
Never gonna run around and desert you \
Never gonna make you cry \
Never gonna say goodbye \
Never gonna tell a lie and hurt you \
Never gonna give you up \
Never gonna let you down \
Never gonna run around and desert you \
Never gonna make you cry \
Never gonna say goodbye \
Never gonna tell a lie and hurt you";

int main() {
  char buf[256];
  char* random_ptr = &puts;
  setvbuf(stdout,NULL,2,0);
  setvbuf(stdin,NULL,2,0);
  printf("wElCoMe tO mY sErVeR!\n");
  char* a = (long*) (random_text - 64);
  for (int n = 0; n<8; n++) {
    a[n] = ((long) random_ptr >> (8*n)) % 256;
  }
  read(0, buf, 512);
  printf(buf);
  read(0, buf, 512);
}
