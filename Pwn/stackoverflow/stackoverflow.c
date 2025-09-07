#include <stdio.h>

int main() {
  char color[40];
  long secret=0x42424242;
  setvbuf(stdout,NULL,2,0);
  setvbuf(stdin,NULL,2,0);
  printf("Welcome to StackOverflow! Before you start ~~copypasting code~~ asking good questions, we would like you to answer a question. What's your favorite color?\n");
  scanf("%s", color);
  printf("Thanks! Now onto the posts!\n");
  if (secret == 0x69637466) {
    printf("DEBUG MODE ACTIVATED.\n");
    system("/bin/sh");
  }
  else {
    printf("ERROR: FEATURE NOT IMPLEMENTED YET\n");
  }
}
