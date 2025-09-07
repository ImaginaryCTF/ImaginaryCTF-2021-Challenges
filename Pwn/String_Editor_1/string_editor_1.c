#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main() {
  char* target;
  char value;
  long index;
  target = malloc(16);
  setvbuf(stdout,NULL,2,0);
  setvbuf(stdin,NULL,2,0);
  strcpy(target, "****************");
  puts("Welcome to StringEditor™!");
  puts("Today, you will have the AMAZING opportunity to edit a string!");
  sleep(1);
  printf("But first, a word from our sponsors: %p\n\n", system);
  while (1) {
    printf("The amazing, cool, epic, astounding, astonishing, stunning, breathtaking, supercalifragilisticexpialidocious string is:\n%s\n", target);
    puts("What character would you like to edit? (enter in 15 to get a fresh pallette)");
    scanf("%ld%*c", &index);
    if (index == 15) {
      free(target);
      target = malloc(16);
      strcpy(target, "****************");
    }
    puts("What character should be in that index?");
    scanf("%c%*c", &value);
    printf("DEBUG: %p\n", &target[index]);
    target [index] = value;
    puts("Done.");
  }
  return 0;
}
