#include <assert.h>
#include <stdio.h>

int sum_array(int nums[], int length) {
    int total = 0;

    for (int i = 0; i < length; i++) {
        total += nums[i];
    }

    return total;
}

int main(void) {
    int deliveries[] = {10, 20, 30, 40, 50};
    int length = sizeof(deliveries) / sizeof(deliveries[0]);
    int result = sum_array(deliveries, length);

    int single[] = {42};
    assert(result == 150);
    assert(sum_array(single, 1) == 42);
    assert(sum_array(deliveries, 0) == 0);

    printf("Expected sum: 150\n");
    printf("Actual sum: %d\n", result);
    return 0;
}
