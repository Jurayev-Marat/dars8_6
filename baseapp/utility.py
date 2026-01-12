import re


def email_or_phone(value: str) -> str:
    """
    Kiritilgan qiymat emailmi yoki telefonmi aniqlaydi
    return: 'email' | 'phone' | 'invalid'
    """
    email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    phone_regex = r'^\+?\d{9,15}$'

    if re.match(email_regex, value):
        return 'email'
    elif re.match(phone_regex, value):
        return 'phone'
    else:
        return 'invalid'


def check_userinputtype(value: str) -> str:
    """
    Login paytida username / email / phone aniqlaydi
    """
    if '@' in value:
        return 'email'
    elif value.isdigit() or value.startswith('+'):
        return 'phone'
    return 'username'
