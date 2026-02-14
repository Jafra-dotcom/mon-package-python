"""Tests pour le module string_ops."""

import pytest

from mon_package_python.string_ops import (
    capitalize_words,
    count_vowels,
    is_palindrome,
    remove_whitespace,
    reverse_string,
)


class TestReverseString:
    """Tests pour la fonction reverse_string."""

    def test_reverse_simple_string(self):
        """Test avec une chaîne simple."""
        assert reverse_string("hello") == "olleh"

    def test_reverse_with_spaces(self):
        """Test avec des espaces."""
        assert reverse_string("hello world") == "dlrow olleh"

    def test_reverse_empty_string(self):
        """Test avec une chaîne vide."""
        assert reverse_string("") == ""

    def test_reverse_single_char(self):
        """Test avec un seul caractère."""
        assert reverse_string("a") == "a"

    def test_reverse_with_numbers(self):
        """Test avec des nombres."""
        assert reverse_string("12345") == "54321"

    def test_reverse_type_error(self):
        """Test avec un type incorrect."""
        with pytest.raises(TypeError):
            reverse_string(123)


class TestCountVowels:
    """Tests pour la fonction count_vowels."""

    def test_count_lowercase_vowels(self):
        """Test avec des voyelles minuscules."""
        assert count_vowels("hello") == 2

    def test_count_uppercase_vowels(self):
        """Test avec des voyelles majuscules."""
        assert count_vowels("AEIOU") == 5

    def test_count_mixed_case(self):
        """Test avec des casses mixtes."""
        assert count_vowels("Hello World") == 3

    def test_count_no_vowels(self):
        """Test sans voyelles."""
        assert count_vowels("xyz") == 0

    def test_count_all_vowels(self):
        """Test avec uniquement des voyelles."""
        assert count_vowels("aeiouAEIOU") == 10

    def test_count_empty_string(self):
        """Test avec une chaîne vide."""
        assert count_vowels("") == 0

    def test_count_type_error(self):
        """Test avec un type incorrect."""
        with pytest.raises(TypeError):
            count_vowels(123)


class TestCapitalizeWords:
    """Tests pour la fonction capitalize_words."""

    def test_capitalize_simple(self):
        """Test avec une phrase simple."""
        assert capitalize_words("hello world") == "Hello World"

    def test_capitalize_already_capitalized(self):
        """Test avec une phrase déjà capitalisée."""
        assert capitalize_words("Hello World") == "Hello World"

    def test_capitalize_multiple_spaces(self):
        """Test avec plusieurs espaces."""
        assert capitalize_words("hello  world") == "Hello World"

    def test_capitalize_single_word(self):
        """Test avec un seul mot."""
        assert capitalize_words("hello") == "Hello"

    def test_capitalize_empty_string(self):
        """Test avec une chaîne vide."""
        assert capitalize_words("") == ""

    def test_capitalize_type_error(self):
        """Test avec un type incorrect."""
        with pytest.raises(TypeError):
            capitalize_words(123)


class TestRemoveWhitespace:
    """Tests pour la fonction remove_whitespace."""

    def test_remove_single_space(self):
        """Test avec un seul espace."""
        assert remove_whitespace("hello world") == "helloworld"

    def test_remove_multiple_spaces(self):
        """Test avec plusieurs espaces."""
        assert remove_whitespace("  hello   world  ") == "helloworld"

    def test_remove_tabs_newlines(self):
        """Test avec des tabulations et retours à la ligne."""
        assert remove_whitespace("hello\tworld\n") == "helloworld"

    def test_remove_no_whitespace(self):
        """Test sans espaces."""
        assert remove_whitespace("helloworld") == "helloworld"

    def test_remove_empty_string(self):
        """Test avec une chaîne vide."""
        assert remove_whitespace("") == ""

    def test_remove_type_error(self):
        """Test avec un type incorrect."""
        with pytest.raises(TypeError):
            remove_whitespace(123)


class TestIsPalindrome:
    """Tests pour la fonction is_palindrome."""

    def test_simple_palindrome(self):
        """Test avec un palindrome simple."""
        assert is_palindrome("radar") is True

    def test_palindrome_with_spaces(self):
        """Test avec un palindrome contenant des espaces."""
        assert is_palindrome("A man a plan a canal Panama") is True

    def test_palindrome_case_insensitive(self):
        """Test avec différentes casses."""
        assert is_palindrome("RaceCar") is True

    def test_not_palindrome(self):
        """Test avec une chaîne qui n'est pas un palindrome."""
        assert is_palindrome("hello") is False

    def test_single_character(self):
        """Test avec un seul caractère."""
        assert is_palindrome("a") is True

    def test_empty_string(self):
        """Test avec une chaîne vide."""
        assert is_palindrome("") is True

    def test_palindrome_type_error(self):
        """Test avec un type incorrect."""
        with pytest.raises(TypeError):
            is_palindrome(123)
