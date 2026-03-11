// input and output using scanf and printf
#include <stdio.h>

int main(void)
{
	char st[10];
	int i;

	printf("Please enter a string: ");
	scanf("%9[^\n]", st);

	printf("You entered: %s", st);  
	printf("\n");

    printf("Please enter an integer: ");
	scanf("%d", &i);

	printf("You entered: %d", i);  
	printf("\n");

	return 0;
}


