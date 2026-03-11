# How old am I
import datetime

def age(birthdate):
	# Format the entered birthdate
	my_year = int(birthdate[6:10])
	my_month = int(birthdate[3:5])
	my_day = int(birthdate[0:2])
	birthdate = datetime.datetime(my_year, my_month, my_day)

	# Current Datetime
	dt_now = datetime.datetime.now()

	td = dt_now - birthdate
	days = td.days
	hours, remainder = divmod(td.seconds, 3600)
	minutes, seconds = divmod(remainder, 60)
	
	age = f"Days: {td.days}, Seconds: {td.seconds}, Microseconds: {td.microseconds}"

	return age

# Start the main code
my_birthday = input("\nPlease enter your birthday (dd/mm/yyyy): ")
my_age = age(my_birthday)
print (f"Your age is: {my_age}")

 