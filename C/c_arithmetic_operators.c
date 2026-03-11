#include <stdio.h>

int main()
{
	int a = 6, b = 2, c;

	//Arithmetic Operators
	printf("\nArithmetic Operators\n");
	c = a+b;
	printf("a+b = %d\n", c);

	c = a-b;
	printf("a-b = %d\n", c);

	c = a*b;
	printf("a*b = %d\n", c);

	c = a/b;
	printf("a/b = %d\n", c);

	//Increment and Decrement Operators
	printf("\nIncrement and Decrement Operators\n");
	printf("++a = %d\n", ++a);

	printf("--a = %d\n", --a);

	//Assignment Operators
	printf("\nAssignment Operators\n");
	c=a;
	printf("c = %d\n", c);

	c+=a;
	printf("c = %d\n", c);

	c-=a;
	printf("c = %d\n", c);

	c*=a;
	printf("c = %d\n", c);

	c/=a;
	printf("c = %d\n", c);

	//Assignment Operators
	printf("\nRelational Operators\n");
	int x = 2, y = 2, z = 4;

	printf("%d == %d is %d \n", a, b, a==b);
	printf("%d == %d is %d \n", a, c, a==c);
	printf("%d > %d is %d \n", a, b, a>b);
	printf("%d < %d is %d \n", a, c, a<c);

	return 0;

}