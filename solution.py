def reverse_string(text: str) -> str:
    result = ""
    for char in text:
        result = char + result
    return result

def count_vowels(text: str) -> int:
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

# Test Cases
print("Reverse String")
print(reverse_string("Hello"))
print(reverse_string("Embedded System"))
print(reverse_string("embedsquaresolution"))
print(reverse_string(""))
print(reverse_string("123456789"))

print("\nCount Vowels")
print(count_vowels("Hello World"))
print(count_vowels("AEIOU"))
print(count_vowels("Embedded System"))
print(count_vowels("embedsquaresolution"))
print(count_vowels(""))
print(count_vowels("123456789"))