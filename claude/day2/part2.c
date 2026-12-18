#include <stdio.h>
#include <string.h>

const char *COLORS = "roygbv";

// Taking the farthest move every time means: use up a color before leaving it
// (same color = 6), then step back to the previous color (5). From red that
// gives the order r, v, b, g, y, o.
const char *BEST_ORDER = "rvbgyo";

int main(void) {
    char program[10000];
    FILE *f = fopen("input.txt", "r");
    fscanf(f, "%s", program);
    fclose(f);

    int total = 0, pos = 0;  // start on red
    for (int k = 0; k < 6; k++) {
        int next = strchr(COLORS, BEST_ORDER[k]) - COLORS;
        for (int i = 0; program[i]; i++) {
            if (program[i] != BEST_ORDER[k]) continue;
            total += (next - pos + 5) % 6 + 1;
            pos = next;
        }
    }
    printf("%d\n", total);
    return 0;
}
