#include <stdio.h>
#include <stdlib.h>

char* mem[4];

int read() {
    int x;
    printf("With great power comes great responsibility > ");
    scanf("%d", &x);
    if (x < 0 || x >= 4) {
        exit(1);
    }
    return x;
}

void acquire() {
    mem[read()] = malloc(0x20);
}

void release() {
    free(mem[read()]);
}

void fill() {
    int idx = read();
    printf("Let me have it, boss > ");
    scanf("%31s", mem[idx]);
}

int main() {
    setvbuf(stdout, 0, 2, 0);
    printf("Welcome. I'll keep it simple.\nI'll even give you a present, if you manage to unwrap it...\n%p\n", printf);
    while (1) {
        printf("Choose wisely > ");
        int choice;
        scanf("%d", &choice);
        switch (choice) {
            case 1:
                acquire();
                break;
            case 2:
                release();
                break;
            case 3:
                fill();
                break;
            default:
                return 0;
        }
    }
}
