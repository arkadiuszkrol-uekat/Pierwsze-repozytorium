import string

def is_palindrome(text: str) -> bool:
    clean_text=text.replace(" ","").lower()
    palindrom=""
    for char in clean_text:
       palindrom = char + palindrom
    print(palindrom)
    if clean_text==palindrom:
        return True
    else: 
        return False    

def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 0
    elif n == 1:
        return 1
    
    a, b = 0, 1
    for _ in range(2, n+1):
        a, b = b, a + b
    return b



def count_vowels(text: str) -> int:
    vowels = "aeiouyóąę"
    count = 0
    for char in text.lower():
        if char in vowels:
            count += 1
    return count



def calculate_discount(price: float, discount: float) -> float:
    if not (0 <= discount <= 1):
        raise ValueError("Discount must be between 0 and 1")
    return price * (1 - discount)



def flatten_list(nested_list: list) -> list:
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten_list(item))  # rekurencja
        else:
            result.append(item)
    return result




def word_frequencies(text: str) -> dict:
    # 1. usuń interpunkcję i zamień na małe litery
    translator = str.maketrans("", "", string.punctuation)
    clean_text = text.translate(translator).lower()
    
    # 2. podziel na słowa
    words = clean_text.split()
    
    # 3. policz częstość
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True