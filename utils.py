# utils.py

def capitalize(text: str) -> str:
    """Pārvērš pirmo burtu lielo."""
    if not isinstance(text, str):
        raise TypeError("Parametram jābūt string")
    return text.capitalize()

def truncate(text: str, max_len: int = 20) -> str:
    """Apgriež virkni līdz max_len simboliem, pievienojot '...' ja apgriezts."""
    if not isinstance(text, str):
        raise TypeError("Parametram jābūt string")
    if not isinstance(max_len, int) or max_len <= 0:
        raise ValueError("max_len jābūt pozitīvam int")
    if len(text) <= max_len:
        return text
    return text[:max_len].rstrip() + "..."

def count_words(text: str) -> int:
    """Saskaita vārdu skaitu virknē."""
    if not isinstance(text, str):
        raise TypeError("Parametram jābūt string")
    return len(text.split())

def clamp(num: float, low: float, high: float) -> float:
    """Ierobežo skaitli norādītajā diapazonā."""
    if low > high:
        raise ValueError("low nevar būt lielāks par high")
    return max(low, min(num, high))

def is_prime(num: int) -> bool:
    """Pārbauda, vai skaitlis ir pirmskaitlis."""
    if not isinstance(num, int):
        raise TypeError("Parametram jābūt int")
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def factorial(n: int) -> int:
    """Aprēķina n! (faktoriāls)."""
    if not isinstance(n, int):
        raise TypeError("Parametram jābūt int")
    if n < 0:
        raise ValueError("n jābūt >= 0")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def total(numbers: list) -> float:
    """Aprēķina saraksta skaitļu summu."""
    if not all(isinstance(x, (int, float)) for x in numbers):
        raise TypeError("Visiem elementiem jābūt skaitļiem")
    sum_ = 0
    for x in numbers:
        sum_ += x
    return sum_

def average(numbers: list) -> float:
    """Aprēķina saraksta skaitļu vidējo vērtību."""
    if not numbers:
        raise ValueError("Saraksts nevar būt tukšs")
    return total(numbers) / len(numbers)

if __name__ == "__main__":
    # Demonstrācija
    print("Virkņu funkcijas:")
    print(capitalize("hello"))
    print(truncate("This is a very long sentence that needs truncation", 15))
    print(count_words("Hello world from Python"))

    print("\nSkaitļu funkcijas:")
    print(clamp(15, 0, 10))
    print(is_prime(7))
    print(factorial(5))

    print("\nSarakstu funkcijas:")
    nums = [2, 4, 6, 8]
    print(total(nums))
    print(average(nums))