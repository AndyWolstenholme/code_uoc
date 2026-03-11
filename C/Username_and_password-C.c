//Check username and password

#include <stdio.h>  	//standard input/output
#include <stdbool.h>  //for boolean operations 
#include <string.h>		//for strcpy and strcmp

int main()						//all C code needs a main() function
{

	char welcome[100];
	char username[10];
	char password[10];
	bool incorrect_password = true;
	int  tries = 0;

	strcpy(welcome, "Welcome to the University of Chester. Please enter your user name and password");   //Use strcpy instead of a = "hello"

	printf("\n%s\n", welcome);

	//Prompt for username
	scanf("%s", username);

	if (strcmp(username, "Cyber") != 0)
	{
		printf("Username %s is incorrect\n", username);
	}
	else
	{
		printf("Username %s is correct\nPlease enter your password\n", username);
		//Now check the password
		while (incorrect_password && tries < 3)  // Use && instead of 'and'
		{
			scanf("%s", password);  //do NOT enter any text next to %s
			++tries;  //add 1 to tries
      if (strcmp(password, "cyberp4ss") != 0)
      {
        if (tries < 3)  //Don't need {} if only one command
          printf("Password is incorrect. Please try again.");
        else
          printf("Too many attempts. Program ending."); 
      }
      else
      {
        printf("Validation successful\n");
        incorrect_password = false;
      }
		}
	}

	return 0;
}