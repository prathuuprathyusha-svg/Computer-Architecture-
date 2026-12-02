
#include <stdio.h>

int main()
{
    int cache[3] = {-1, -1, -1};
    int lastUsed[3] = {0, 0, 0};

    int pages[] = {4, 2, 1, 4, 3, 2, 5, 4};
    int n = 8;

    int hits = 0, misses = 0;
    int time = 0;

    printf("LRU CACHE REPLACEMENT\n\n");

    printf("Page\tStatus\tRemoved\tCache\n");

    for (int i = 0; i < n; i++)
    {
        int page = pages[i];
        int found = -1;

        time++;

        // Check whether page is already present
        for (int j = 0; j < 3; j++)
        {
            if (cache[j] == page)
            {
                found = j;
                break;
            }
        }

        if (found != -1)
        {
            // Cache HIT
            hits++;
            lastUsed[found] = time;

            printf("%d\tHIT\t-\t", page);
        }
        else
        {
            // Cache MISS
            misses++;

            int pos = -1;
            int removed = -1;

            // Find an empty cache block
            for (int j = 0; j < 3; j++)
            {
                if (cache[j] == -1)
                {
                    pos = j;
                    break;
                }
            }

            // If cache is full, find LRU block
            if (pos == -1)
            {
                pos = 0;

                for (int j = 1; j < 3; j++)
                {
                    if (lastUsed[j] < lastUsed[pos])
                    {
                        pos = j;
                    }
                }

                removed = cache[pos];
            }

            cache[pos] = page;
            lastUsed[pos] = time;

            printf("%d\tMISS\t", page);

            if (removed == -1)
                printf("-\t");
            else
                printf("%d\t", removed);
        }

        // Display cache contents
        for (int j = 0; j < 3; j++)
        {
            if (cache[j] == -1)
                printf("- ");
            else
                printf("%d ", cache[j]);
        }

        printf("\n");
    }

    printf("\nTotal Hits = %d", hits);
    printf("\nTotal Misses = %d", misses);

    printf("\nHit Ratio = %.2f",
           (float)hits / n);

    return 0;
}
