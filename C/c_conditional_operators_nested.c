#include <stdio.h>
#include <string.h>

int main()
{
	char specialname[10];
	char specialpass[10];

	printf("\nWhat is your special name? \n");
	scanf("%s", specialname);

	if (strcmp(specialname, "Cyber") == 0)
	{
			printf("\n --- Welcome Cyber!!! Please enter the password. --- \n");
			scanf("%s", specialpass);

			if (strcmp(specialpass, "newcyber") == 0)
			{
				printf("\n --- Welcome to the world of C --- \n\n");
				return 0;
			}
			else
			{
				printf("\n --- Incorrect password --- \n");
				return -2;

			}
	}
	else
	{
		printf("\n --- Sorry %s is not special!!! --- \n", specialname);
	}

	return -3;
}