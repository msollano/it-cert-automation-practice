#!/usr/bin/env python3

import re



def validate_user(username, minlen):

    # Ensure the username is a string

    if type(username) != str:

        raise TypeError("username must be a string")

        

    # Check if the username meets the minimum length requirement

    if len(username) < minlen:

        return False

    

    # Check if the first character is an alphabet letter

    if not username[0].isalpha():

        return False

        

    # Usernames can only contain alphanumeric characters, dots, or underscores

    if not re.match('^[a-z0-9._]*$', username):

        return False

        

    return True



# Test cases to verify the behavior

print(validate_user("blue.kale", 3))   # Expected: True

print(validate_user(".blue.kale", 3))  # Expected: False

print(validate_user("red_quinoa", 4))  # Expected: True

print(validate_user("_red_quinoa", 4)) # Expected: False
