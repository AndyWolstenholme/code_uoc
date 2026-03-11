# Find a string in another string

#fullname = input("Enter your fullname: ")
fullname = "Donald John Trump"

print(f"You entered: {fullname}");

# Now find the space characters
first_space_pos = fullname.find(" ")
print (f"The first space is at position {first_space_pos}")

second_space_pos = fullname.find(" ", first_space_pos+1)
print (f"The second space is at position {second_space_pos}")

middle_name_len = second_space_pos - (first_space_pos+1)
print (f"length of middle name is {middle_name_len}")

middle_name = fullname[first_space_pos+1:second_space_pos]
print(f"Middle name is {middle_name}")


#Now replace the middle name
fullname = fullname.replace(middle_name, "James", 1)
print(f"Your new name is {fullname}")