#include <stdio.h>
#include <stdlib.h>

typedef struct { long long id; int count; } Entry;

int by_id(const void *x, const void *y) {
    long long a = *(long long *)x, b = *(long long *)y;
    return (a > b) - (a < b);
}

int by_count(const void *x, const void *y) {
    const Entry *a = x, *b = y;
    return a->count - b->count;
}

int main(void) {
    long long ids[10000];
    int n = 0;
    FILE *f = fopen("input.txt", "r");
    while (fscanf(f, "%lld", &ids[n]) == 1) n++;
    fclose(f);

    // Sort so equal IDs sit next to each other, then count each run.
    qsort(ids, n, sizeof ids[0], by_id);
    Entry entries[10000];
    int m = 0;
    for (int i = 0; i < n; i++) {
        if (m > 0 && entries[m - 1].id == ids[i]) entries[m - 1].count++;
        else entries[m++] = (Entry){ids[i], 1};
    }

    // least common first
    qsort(entries, m, sizeof entries[0], by_count);
    printf("%lld\n", entries[0].id * entries[1].id * entries[2].id);
    return 0;
}
