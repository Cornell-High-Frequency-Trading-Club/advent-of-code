#include <stdio.h>
#include <string.h>

const char *COLORS = "roygbv";

int main(void) {
    char program[10000];
    FILE *f = fopen("input.txt", "r");
    fscanf(f, "%s", program);
    fclose(f);

    int total = 0, pos = 0;  // start on red
    for (int i = 0; program[i]; i++) {
        int next = strchr(COLORS, program[i]) - COLORS;
        total += (next - pos + 5) % 6 + 1;  // steps forward to the next waypoint of that color
        pos = next;
    }
    printf("%d\n", total);
    return 0;
}
