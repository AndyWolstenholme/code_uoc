#include <stdio.h>
#include <string.h>

int main()
{
	char specialname[10];
	printf("\nWhat is your special name? \n");
	scanf("%s", specialname);

	if (strcmp(specialname, "Cyber") == 0)
	{
			printf("\n --- Welcome Cyber!!! --- \n");
	}
	else
	{
		printf("\n --- Sorry %s is not special!!! --- \n", specialname);
	}

	return 0;
}