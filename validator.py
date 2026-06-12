import re, argparse

def check_length(password):
    return len(password) >= 12

def check_uppercase(password):
    return bool(re.search(r"[A-Z]", password))

def check_lowercase(password):
    return bool(re.search(r"[a-z]", password))

def check_digit(password):
    return bool(re.search(r"\d", password))

def check_special(password):
    return bool(re.search(r"[^\w\s]", password))

def check_no_spaces(password):
    return not bool(re.search(r"[\s]", password))

def eval_pass(password):
    feedback = []
    if not check_length(password):
        feedback.append("Password length must exceed 11 characters")
    if not check_uppercase(password):
        feedback.append("Password must contain at least one uppercase letter")
    if not check_lowercase(password):
        feedback.append("Password must contain at least one lowercase letter")
    if not check_digit(password):
        feedback.append("Password must contain at least one number")
    if not check_special(password):
        feedback.append("Password must contain at least one special character")
    if not check_no_spaces(password):
        feedback.append("Password may not contain spaces")
    if len(feedback) == 0:
        feedback.append("Strong Password")
    return feedback


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--password")
    args = parser.parse_args()
    for message in eval_pass(args.password):
        print(message)