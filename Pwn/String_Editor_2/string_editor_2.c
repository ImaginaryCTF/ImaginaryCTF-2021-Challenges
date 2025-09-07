#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char target[16];

int main() {
  long index;
  char value;
  setvbuf(stdout,NULL,2,0);
  setvbuf(stdin,NULL,2,0);
  strcpy(target, "***************");
  puts("Welcome to StringEditor™!");
  puts("Today, you will have the AMAZING opportunity to edit a string!");
  sleep(1);
  printf("But first, a word from our sponsors: 0x%x%x%x%x%x%x\n\n", 0x7f, 0xff, 0xff, 'l', 'o', 'l');
  while (1) {
    puts("Here ya go! Your string is:");
    puts(target);
    puts("What character would you like to edit? (enter in 15 to see utils)");
    scanf("%ld%*c", &index);
    if (index >= 16) {
      puts("Go away hacker.");
      exit(-1);
    }
    else if (index == 15) {
      puts("1. Admire your string");
      puts("2. Delete your string");
      puts("3. Exit");
      scanf("%ld%*c", &index);
      if (index == 1) {
        admire();
      }
      else if (index == 2) {
        del();
      }
      else if (index == 3) {
        exit(0);
      }
    }
    else {
      puts("What character should be in that index?");
      scanf("%c%*c", &value);
      target [index] = value;
      puts("Done.");
    }
  }
  return 0;
}

void del() {
  strcpy(target, "***************");
}

void admire() {
  puts("AMAZING STRING!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! :rooPOG: :rooYay:");
  puts(target);
}
