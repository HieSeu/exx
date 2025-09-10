def is_pangram(s):
    s = s.lower()
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    for ch in alphabet:
        if ch not in s:
            return False
    return True
text = "The quick brown fox jumps over the lazy dog"
print("Chuoi la pangram?", is_pangram(text))