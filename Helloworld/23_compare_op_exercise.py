"""
if name is less than 3 characters long
then print "name must be at least 3 characters"
if name is more than 50 characters long
then print "name can be a maximum of 50 characters"
otherwise print "name looks good"
"""

name = input("Enter youra name:")
if len(name) < 3:
    print("name must be at least 3 characters")
elif len(name) > 50:
    print("name can be a maximum of 50 characters")
else:
    print("name looks good")