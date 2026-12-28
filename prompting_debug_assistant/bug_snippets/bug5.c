#include <stdio.h>

int sum_array(int nums[]) {
    int length = sizeof(nums) / sizeof(nums[0]);
    int total = 0;

    for (int i = 0; i < length; i++) {
        total += nums[i];
    }

    return total;
}

int main(void) {
    int deliveries[] = {10, 20, 30, 40, 50};
    int result = sum_array(deliveries);

    printf("Expected sum: 150\n");
    printf("Actual sum: %d\n", result);
    return 0;
}
