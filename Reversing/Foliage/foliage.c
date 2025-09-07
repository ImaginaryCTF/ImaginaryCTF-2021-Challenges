#include <signal.h>
#include <stdint.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

#define _N 500001

const uint64_t A = 6364136223846793005ull;
const uint64_t C = 1;
const int N = _N;
const int Q = 50000;
uint64_t lcg(uint64_t* state) {
    return *state = (A * *state) + C;
}

typedef struct Tree Tree;
struct Tree {
    Tree *left, *right;
    Tree* chosen_descendant;
    int index;
};

Tree* subtrees[_N];

int choice(int n, uint64_t* pub) {
    return lcg(pub) % n;
}

void swap(int a, int b) {
    if (a != b) {
        Tree* tmp = subtrees[b];
        subtrees[b] = subtrees[a];
        subtrees[a] = tmp;
    }
}

int decide(int a, int b, int c, uint64_t* priv) {
    switch (lcg(priv) % 3) {
        case 0:
            return a;
        case 1:
            return b;
        case 2:
            return c;
    }
    fprintf(stderr, "This cannot happen, what??\n");
    exit(1);
}

void init_tree(Tree* nodes, uint64_t *pub, uint64_t *priv) {
    for (int i = 0; i < N; i++) {
        subtrees[i] = nodes;
        subtrees[i]->index = i;
        subtrees[i]->left = subtrees[i]->right = NULL;
        subtrees[i]->chosen_descendant = subtrees[i];
        nodes += 1;
    }

    for (int i = (_N>>1) + 1, offset=0; i < _N; i++, offset+=2) {
        Tree* parent = subtrees[i];
        swap(offset + choice(i - offset, pub), offset);
        swap(offset + 1 + choice(i - offset - 1, pub), offset + 1);
        parent->left = subtrees[offset];
        parent->right = subtrees[offset + 1];
        parent->chosen_descendant = subtrees[decide(offset, offset + 1, i, priv)]->chosen_descendant;
    }
}

void init_rnd(uint64_t* a, uint64_t* b) {
    FILE* urandom = fopen("/dev/urandom", "r");
    if (!urandom) {
        fprintf(stderr, "Could not open /dev/urandom, please contact an operator.\n");
        exit(1);
    }
    fread(a, 8, 1, urandom);
    fread(b, 8, 1, urandom);
    fclose(urandom);
}

void print_flag() {
    FILE* f = fopen("flag.txt", "r");
    if (!f) {
        fprintf(stderr, "Could not read the flag, please contact an operator.\n");
        exit(1);
    }
    char buf[128];
    memset(buf, 0, 128);
    fread(buf, 127, 1, f);
    puts(buf);
}

int main() {
    alarm(30);
    uint64_t public_seed, private_seed;
    init_rnd(&public_seed, &private_seed);

    printf("Your seed: %lu\n", public_seed);
    fflush(stdout);

    Tree* nodes = calloc(N, sizeof(Tree));
    init_tree(nodes, &public_seed, &private_seed);

    int ans;
    printf("Ready? ");
    fflush(stdout);
    scanf("%d", &ans);
    if (ans != 42) exit(1);

    uint64_t saved = private_seed;
    for (int i = 0; i < Q; i++) {
        Tree* lca;
        do {
            lca = subtrees[choice(N, &private_seed)];
        } while (lca->left == NULL || lca->right == NULL);
        printf("%d %d\n", lca->left->chosen_descendant->index, lca->right->chosen_descendant->index);

    }
    printf("Answers? ");
    fflush(stdout);

    for (int i = 0; i < Q; i++) {
        Tree* lca;
        do {
            lca = subtrees[choice(N, &saved)];
        } while (lca->left == NULL || lca->right == NULL);
        int answer;
        scanf("%d", &answer);
        if (answer != lca->index) {
            printf("Wrong!\n");
            return 1;
        }

    }

    print_flag();

    return 0;
}
