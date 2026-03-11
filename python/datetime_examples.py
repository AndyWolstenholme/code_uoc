# Python datetime examples

import datetime

# current time
date_only = datetime.date.today()
time_only = datetime.datetime.now().time()
dt_a = datetime.datetime.now()
print (f"Current date is:\t\t{date_only}")
print (f"Current time is:\t\t{time_only}")
print(f"Current datetime is:\t{dt_a}")

# Create a datetime
dt_b = datetime.datetime(2022, 12, 31)
print(f"\nSet datetime is:\t\t{dt_b}")

# Using string formatting of a date (strftime)
# Print the full day and date string of the year
print(f'Formatted day date is:\t{dt_b.strftime("%A %d %B %Y")}')

# calculate relative date and time
td = datetime.timedelta(days=5, hours=26, minutes=25, seconds=10)
dt_c = dt_a + td
print (f"Relative datetime is:\t{dt_c}")

# Difference between two dates
td = dt_b - dt_a
print (f"\nDifference between dates is:\t{td}")
print (f"Days: {td.days}, Seconds: {td.seconds}, Microseconds: {td.microseconds}")

 