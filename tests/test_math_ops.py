"""Tests pour le module math_ops."""

import pytest

from mon_package_python.math_ops import (
    factorial,
    fibonacci,
    gcd,
    is_prime,
    mean,
    median,
)


class TestFactorial:
    """Tests pour la fonction factorial."""

    def test_factorial_zero(self):
        """Test factorielle de 0."""
        assert factorial(0) == 1

    def test_factorial_one(self):
        """Test factorielle de 1."""
        assert factorial(1) == 1

    def test_factorial_five(self):
        """Test factorielle de 5."""
        assert factorial(5) == 120

    def test_factorial_ten(self):
        """Test factorielle de 10."""
        assert factorial(10) == 3628800

    def test_factorial_negative(self):
        """Test avec un nombre négatif."""
        with pytest.raises(ValueError):
            factorial(-1)

    def test_factorial_type_error(self):
        """Test avec un type incorrect."""
        with pytest.raises(TypeError):
            factorial(5.5)


class TestIsPrime:
    """Tests pour la fonction is_prime."""

    def test_prime_two(self):
        """Test avec 2 (le plus petit nombre premier)."""
        assert is_prime(2) is True

    def test_prime_seven(self):
        """Test avec 7."""
        assert is_prime(7) is True

    def test_prime_large(self):
        """Test avec un grand nombre premier."""
        assert is_prime(97) is True

    def test_not_prime_four(self):
        """Test avec 4 (non premier)."""
        assert is_prime(4) is False

    def test_not_prime_one(self):
        """Test avec 1 (non premier)."""
        assert is_prime(1) is False

    def test_not_prime_zero(self):
        """Test avec 0 (non premier)."""
        assert is_prime(0) is False

    def test_not_prime_negative(self):
        """Test avec un nombre négatif."""
        assert is_prime(-5) is False

    def test_prime_type_error(self):
        """Test avec un type incorrect."""
        with pytest.raises(TypeError):
            is_prime(7.5)


class TestFibonacci:
    """Tests pour la fonction fibonacci."""

    def test_fibonacci_zero(self):
        """Test avec n=0."""
        assert fibonacci(0) == []

    def test_fibonacci_one(self):
        """Test avec n=1."""
        assert fibonacci(1) == [0]

    def test_fibonacci_five(self):
        """Test avec n=5."""
        assert fibonacci(5) == [0, 1, 1, 2, 3]

    def test_fibonacci_eight(self):
        """Test avec n=8."""
        assert fibonacci(8) == [0, 1, 1, 2, 3, 5, 8, 13]

    def test_fibonacci_negative(self):
        """Test avec un nombre négatif."""
        with pytest.raises(ValueError):
            fibonacci(-1)

    def test_fibonacci_type_error(self):
        """Test avec un type incorrect."""
        with pytest.raises(TypeError):
            fibonacci(5.5)


class TestMean:
    """Tests pour la fonction mean."""

    def test_mean_integers(self):
        """Test avec des entiers."""
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_mean_floats(self):
        """Test avec des flottants."""
        assert mean([1.5, 2.5, 3.5]) == 2.5

    def test_mean_mixed(self):
        """Test avec des entiers et flottants mélangés."""
        assert mean([1, 2.0, 3, 4.0]) == 2.5

    def test_mean_single_value(self):
        """Test avec une seule valeur."""
        assert mean([42]) == 42.0

    def test_mean_negative_values(self):
        """Test avec des valeurs négatives."""
        assert mean([-1, -2, -3]) == -2.0

    def test_mean_empty_list(self):
        """Test avec une liste vide."""
        with pytest.raises(ValueError):
            mean([])

    def test_mean_type_error(self):
        """Test avec des types incorrects."""
        with pytest.raises(TypeError):
            mean([1, 2, "3"])


class TestMedian:
    """Tests pour la fonction median."""

    def test_median_odd_count(self):
        """Test avec un nombre impair d'éléments."""
        assert median([1, 2, 3, 4, 5]) == 3.0

    def test_median_even_count(self):
        """Test avec un nombre pair d'éléments."""
        assert median([1, 2, 3, 4]) == 2.5

    def test_median_unsorted(self):
        """Test avec une liste non triée."""
        assert median([5, 1, 3, 2, 4]) == 3.0

    def test_median_single_value(self):
        """Test avec une seule valeur."""
        assert median([42]) == 42.0

    def test_median_duplicates(self):
        """Test avec des doublons."""
        assert median([1, 2, 2, 3]) == 2.0

    def test_median_empty_list(self):
        """Test avec une liste vide."""
        with pytest.raises(ValueError):
            median([])

    def test_median_type_error(self):
        """Test avec des types incorrects."""
        with pytest.raises(TypeError):
            median([1, 2, "3"])


class TestGcd:
    """Tests pour la fonction gcd."""

    def test_gcd_coprime(self):
        """Test avec deux nombres premiers entre eux."""
        assert gcd(17, 13) == 1

    def test_gcd_common_divisor(self):
        """Test avec un diviseur commun."""
        assert gcd(48, 18) == 6

    def test_gcd_same_number(self):
        """Test avec le même nombre."""
        assert gcd(42, 42) == 42

    def test_gcd_one_is_one(self):
        """Test avec 1."""
        assert gcd(1, 100) == 1

    def test_gcd_zero(self):
        """Test avec 0."""
        assert gcd(0, 5) == 5

    def test_gcd_negative(self):
        """Test avec des nombres négatifs."""
        assert gcd(-48, 18) == 6

    def test_gcd_type_error(self):
        """Test avec un type incorrect."""
        with pytest.raises(TypeError):
            gcd(5.5, 10)
