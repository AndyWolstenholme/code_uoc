# input a date

import datetime

str_date = input("Enter the date (dd/mm/yyyy): ")
year = int(str_date[6:10])
month = int(str_date[3:5])
day = int(str_date[0:2])
myDate = datetime.datetime(year, month, day)

print(myDate)

print(f'Formatted date is:\t{myDate.strftime("%A %d %B %Y")}')

print(f'Another formatted date is:\t{myDate.strftime("%a, %b %-d %y")}')

print(f'Another formatted date is:\t{myDate.strftime("%Y/%m/%d")}')

