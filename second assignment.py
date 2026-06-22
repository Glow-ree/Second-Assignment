# Function to validate username and password

def validate_credentials(username, password):

    result = {
        "username_valid": True,
        "password_valid": True,
        "errors": []
    }

    # Username Validation

    # Check length
    if len(username) < 6:
        result["username_valid"] = False
        result["errors"].append("Username must be at least 6 characters long.")

    # Check for spaces
    for char in username:
        if char == " ":
            result["username_valid"] = False
            result["errors"].append("Username must not contain spaces.")
            break

    # Check if first character is a letter
    if len(username) > 0:

        first_char = username[0]

        if not (
            ('a' <= first_char <= 'z') or
            ('A' <= first_char <= 'Z')
        ):
            result["username_valid"] = False
            result["errors"].append("Username must start with a letter.")

    # Password Validation

    uppercase_count = 0
    lowercase_count = 0
    digit_count = 0
    special_count = 0

    special_chars = "!@#$%^&*()-_=+[]{};:'\",.<>?/\\|`~"

    # Count character types
    for char in password:

        if 'A' <= char <= 'Z':
            uppercase_count += 1

        else:
            if 'a' <= char <= 'z':
                lowercase_count += 1

            else:
                if '0' <= char <= '9':
                    digit_count += 1

                else:
                    if char in special_chars:
                        special_count += 1

    # Password length
    if len(password) < 8:
        result["password_valid"] = False
        result["errors"].append("Password must be at least 8 characters long.")

    # Uppercase
    if uppercase_count == 0:
        result["password_valid"] = False
        result["errors"].append("Password must contain an uppercase letter.")

    # Lowercase
    if lowercase_count == 0:
        result["password_valid"] = False
        result["errors"].append("Password must contain a lowercase letter.")

    # Digit
    if digit_count == 0:
        result["password_valid"] = False
        result["errors"].append("Password must contain a digit.")

    # Special character
    if special_count == 0:
        result["password_valid"] = False
        result["errors"].append("Password must contain a special character.")

    return result


# Function to generate password improvement suggestions
def generate_suggestions(password):

    suggestions = []

    uppercase_count = 0
    lowercase_count = 0
    digit_count = 0
    special_count = 0

    special_chars = "!@#$%^&*()-_=+[]{};:'\",.<>?/\\|`~"

    for char in password:

        if 'A' <= char <= 'Z':
            uppercase_count += 1

        elif 'a' <= char <= 'z':
            lowercase_count += 1

        elif '0' <= char <= '9':
            digit_count += 1

        elif char in special_chars:
            special_count += 1

    if len(password) < 8:
        suggestions.append("Use at least 8 characters.")

    if uppercase_count == 0:
        suggestions.append("Add at least one uppercase letter.")

    if lowercase_count == 0:
        suggestions.append("Add at least one lowercase letter.")

    if digit_count == 0:
        suggestions.append("Add at least one digit.")

    if special_count == 0:
        suggestions.append("Add at least one special character.")

    if len(suggestions) == 0:
        suggestions.append("Password is strong.")

    return suggestions

# Test Data (6 Different Combinations)

test_cases = [
    ("great", "abc123"),            # many errors
    ("123user", "Password1!"),     # username invalid
    ("king david", "Password1!"),    # username contains space
    ("student1", "password1"),     # no uppercase, no special
    ("student2", "PASSWORD1"),     # no lowercase, no special
    ("student3", "StrongPass1!")   # valid
]

# Display Results

for username, password in test_cases:

    print("\n" + "=" * 60)
    print("Username:", username)
    print("Password:", password)

    result = validate_credentials(username, password)

    print("\nValidation Result")

    if result["username_valid"] and result["password_valid"]:
        print("Status: VALID")

    else:
        print("Status: INVALID")

    print("\nErrors:")

    if len(result["errors"]) == 0:
        print("No errors found.")

    else:
        for error in result["errors"]:
            print("-", error)

    print("\nSuggestions:")

    suggestions = generate_suggestions(password)

    for suggestion in suggestions:
        print("-", suggestion)