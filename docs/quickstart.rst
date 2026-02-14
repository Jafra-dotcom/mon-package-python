Guide de démarrage rapide
==========================

Ce guide vous montre comment utiliser rapidement Mon Package Python.

Opérations sur les chaînes
---------------------------

Inverser une chaîne
~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from mon_package_python.string_ops import reverse_string

   result = reverse_string("Hello World")
   print(result)  # "dlroW olleH"

Compter les voyelles
~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from mon_package_python.string_ops import count_vowels

   count = count_vowels("Hello World")
   print(count)  # 3

Capitaliser les mots
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from mon_package_python.string_ops import capitalize_words

   result = capitalize_words("hello world")
   print(result)  # "Hello World"

Détecter un palindrome
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from mon_package_python.string_ops import is_palindrome

   print(is_palindrome("radar"))  # True
   print(is_palindrome("hello"))  # False

Opérations mathématiques
-------------------------

Calcul de factorielle
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from mon_package_python.math_ops import factorial

   result = factorial(5)
   print(result)  # 120

Test de primalité
~~~~~~~~~~~~~~~~~

.. code-block:: python

   from mon_package_python.math_ops import is_prime

   print(is_prime(7))   # True
   print(is_prime(10))  # False

Suite de Fibonacci
~~~~~~~~~~~~~~~~~~

.. code-block:: python

   from mon_package_python.math_ops import fibonacci

   fib = fibonacci(8)
   print(fib)  # [0, 1, 1, 2, 3, 5, 8, 13]

Statistiques
~~~~~~~~~~~~

.. code-block:: python

   from mon_package_python.math_ops import mean, median

   numbers = [1, 2, 3, 4, 5]
   print(mean(numbers))    # 3.0
   print(median(numbers))  # 3.0

Exemple complet
---------------

Voici un exemple combinant plusieurs fonctions:

.. code-block:: python

   from mon_package_python.string_ops import reverse_string, count_vowels
   from mon_package_python.math_ops import factorial, is_prime

   # Opérations sur les chaînes
   text = "Python Programming"
   print(f"Texte original: {text}")
   print(f"Inversé: {reverse_string(text)}")
   print(f"Voyelles: {count_vowels(text)}")

   # Opérations mathématiques
   n = 5
   print(f"\nFactorielle de {n}: {factorial(n)}")
   print(f"{n} est premier? {is_prime(n)}")

Prochaines étapes
-----------------

* Consultez la :doc:`api/modules` pour toutes les fonctions disponibles
* Lisez les docstrings détaillées de chaque fonction
* Explorez les tests unitaires pour voir des exemples d'utilisation
