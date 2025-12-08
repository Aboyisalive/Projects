import os
def word_in_file(word, filename, case_sensitive=False):
    """Check if a word is in a file.

    Args:
        word (str): The word to search for.
        filename (str): The name of the file to search in.
        case_sensitive (bool): Whether the search should be case sensitive."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                if case_sensitive:
                    if word == line.strip():
                        return True
                else:
                    if word.lower() == line.strip().lower():
                        return True
        return False
    except OSError:
        print(f"File '{filename}' not found.")
        return False

def word_has_character(word, character_list):
    """Check if a word contains at least one character from a list.

    Args:
        word (str): The word to check.
        character_list (list): The list of characters to look for."""
    for char in character_list:
        if char in word:
            return True
    return False

def word_complexity(word):
    """Evaluate the complexity of a word based on character types.

    Args:
        word (str): The word to evaluate.

    Returns:
        int: A complexity score based on the presence of different character types.
    """
    complexity = 0
    if word_has_character(word, 'abcdefghijklmnopqrstuvwxyz'):
        complexity += 1
    if word_has_character(word, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
        complexity += 1
    if word_has_character(word, '0123456789'):
        complexity += 1
    if word_has_character(word, '!@#$%^&*()-_=+[]}{|;:\'",.<>?/`~'):
        complexity += 1
    return complexity

def password_strength(password, min_length=10, strong_length=16):
    """Evaluate the strength of a password.

    Args:
        password (str): The password to evaluate.
        min_length (int): Minimum length for a password to be considered valid.
        strong_length (int): Length threshold for a password to be considered strong.

    Returns:
        int: '0', '1', '2', '3', '4', or '5' based on password strength."""
    pstrength = 0
    if len(password) < min_length:
        print("Password is too short.")
        pstrength = 1
    complexity = word_complexity(password)
    if len(password) >= min_length and complexity >= 1:
        pstrength = 2
    if len(password) >= min_length and complexity >= 2:
        pstrength = 3
    if len(password) >= strong_length and complexity >= 3:
        pstrength = 4
    if len(password) >= strong_length and complexity == 4:
        pstrength = 5
    return pstrength

def main():
    LOWER=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    UPPER=["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
    DIGITS=["0","1","2","3","4","5","6","7","8","9"]
    SPECIAL=["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+", "[", "]", "{", "}", "|", ";", ":", "'", "\"", ",", ".", "<", ">", "?", "/", "`", "~"]
    password = str(input("Enter a password to evaluate: "))
    strength = password_strength(password)
    strength_levels = {
        1: "Very Weak",
        2: "Weak",
        3: "Moderate",
        4: "Strong",
        5: "Very Strong"
    }
    if strength in strength_levels:
        print(f"Password Strength: {strength_levels[strength]}")

    # resolve wordlist file paths relative to this script so it works
    # even when run from a different current working directory
    base_dir = os.path.dirname(__file__)
    toppasswords = os.path.join(base_dir, 'toppasswords.txt')
    wordlist = os.path.join(base_dir, 'wordlist.txt')

    if word_in_file(password, toppasswords, case_sensitive=False):
        strength = 0
        print("Warning: This password is found in the top passwords list. It is not secure.")
    if word_in_file(password, wordlist, case_sensitive=False):
        strength = 0
        print("Warning: This password is found in the word list. It is not secure.")

    if word_has_character(password, LOWER):
        print("Password contains lowercase letters.")
    else:
        print("Password should contain lowercase letters.")
    if word_has_character(password, UPPER):
        print("Password contains uppercase letters.")
    else:
        print("Password should contain uppercase letters.")
    if word_has_character(password, DIGITS):
        print("Password contains digits.")
    else:
        print("Password should contain digits.")
    if word_has_character(password, SPECIAL):
        print("Password contains special characters.")
    else:
        print("Password should contain special characters.")

if __name__ == "__main__":
    main()
    print("Datebayo!")

