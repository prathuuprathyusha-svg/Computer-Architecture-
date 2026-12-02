
#include <stdio.h>

int main()
{
    float tlb = 10;
    float memory = 80;

    float h1 = 0.90;
    float h2 = 0.75;

    float eat1, eat2;

    printf("EFFECTIVE ACCESS TIME CALCULATION\n\n");

    printf("TLB Lookup Time = %.2f ns\n", tlb);
    printf("Memory Access Time = %.2f ns\n\n", memory);

    // Calculate EAT for hit ratio 0.90
    eat1 = h1 * (tlb + memory)
         + (1 - h1) * (tlb + 2 * memory);

    printf("For TLB Hit Ratio = %.2f\n", h1);
    printf("EAT = %.2f ns\n\n", eat1);

    // Calculate EAT for hit ratio 0.75
    eat2 = h2 * (tlb + memory)
         + (1 - h2) * (tlb + 2 * memory);

    printf("For TLB Hit Ratio = %.2f\n", h2);
    printf("EAT = %.2f ns\n\n", eat2);

    // Compare both results
    printf("COMPARISON\n");

    if (eat1 < eat2)
        printf("Hit ratio 0.90 gives better performance.\n");
    else
        printf("Hit ratio 0.75 gives better performance.\n");

    printf("Difference = %.2f ns\n", eat2 - eat1);

    return 0;
}
