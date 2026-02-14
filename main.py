"""
Script principal pour tester le package localement.

Ce fichier démontre l'utilisation des différentes fonctions du package.
"""

from mon_package_python.math_ops import factorial, fibonacci, is_prime, mean, median
from mon_package_python.string_ops import (
    capitalize_words,
    count_vowels,
    is_palindrome,
    reverse_string,
)


def demo_string_operations():
    """Démontre les opérations sur les chaînes."""
    print("=" * 60)
    print("DÉMONSTRATION : Opérations sur les Chaînes")
    print("=" * 60)

    test_string = "hello world"
    print(f"\nChaîne de test : '{test_string}'")

    print(f"\n1. Inverser : {reverse_string(test_string)}")
    print(f"2. Compter les voyelles : {count_vowels(test_string)}")
    print(f"3. Capitaliser les mots : {capitalize_words(test_string)}")

    palindrome = "radar"
    print(f"\n4. '{palindrome}' est un palindrome ? {is_palindrome(palindrome)}")
    print(f"5. '{test_string}' est un palindrome ? {is_palindrome(test_string)}")


def demo_math_operations():
    """Démontre les opérations mathématiques."""
    print("\n" + "=" * 60)
    print("DÉMONSTRATION : Opérations Mathématiques")
    print("=" * 60)

    # Factorielle
    n = 5
    print(f"\n1. Factorielle de {n} : {factorial(n)}")

    # Nombres premiers
    print(f"\n2. Nombres premiers jusqu'à 20 :")
    primes = [i for i in range(2, 21) if is_prime(i)]
    print(f"   {primes}")

    # Suite de Fibonacci
    fib_count = 10
    print(f"\n3. Les {fib_count} premiers termes de Fibonacci :")
    print(f"   {fibonacci(fib_count)}")

    # Statistiques
    numbers = [10, 20, 30, 40, 50]
    print(f"\n4. Statistiques pour {numbers} :")
    print(f"   - Moyenne : {mean(numbers)}")
    print(f"   - Médiane : {median(numbers)}")


def main():
    """Fonction principale."""
    print("\n" + "🐍" * 30)
    print("PACKAGE PYTHON - DÉMONSTRATION".center(60))
    print("🐍" * 30 + "\n")

    demo_string_operations()
    demo_math_operations()

    print("\n" + "=" * 60)
    print("Démonstration terminée avec succès ! ✨")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
