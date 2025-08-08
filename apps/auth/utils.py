class AuthValidation:
    def __init__(self):
        self.errors = []


    @staticmethod
    def check_phone_number(phone_number):
        if isinstance(phone_number, str) and phone_number.startswith("+"):
            if phone_number[1:].isdigit() and len(phone_number) == 13:
                return True
        return None


    @staticmethod
    def check_password(password1, password2):
        if password1 != password2:
            return False

        if len(password1) < 8 or len(password2) < 8:
            return False

        is_digit = False
        is_upper = False
        is_lower = False

        for char in password1:
            if char.isdigit():
                is_digit = True
            elif char.isupper():
                is_upper = True
            elif char.islower():
                is_lower = True
        if is_digit and is_upper and is_lower:
            return True
        return False

