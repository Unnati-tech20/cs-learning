#include <stdio.h>

int main(void)
{
    int first, second, sum;

    printf("Enter the first number: ");
    scanf("%d", &first);

    printf("Enter the second number: ");
    scanf("%d", &second);

    sum = first + second;

    printf("The sum of %d and %d is %d\n", first, second, sum);

    return 0;
}
