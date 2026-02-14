Installation
============

Installation via pip
--------------------

La méthode la plus simple pour installer Mon Package Python est d'utiliser pip:

.. code-block:: bash

   pip install mon-package-python

Installation depuis les sources
--------------------------------

Pour installer depuis le code source:

.. code-block:: bash

   git clone https://github.com/username/mon-package-python.git
   cd mon-package-python
   pip install -e .

Installation pour le développement
-----------------------------------

Si vous souhaitez contribuer au projet, installez les dépendances de développement:

.. code-block:: bash

   # Cloner le dépôt
   git clone https://github.com/username/mon-package-python.git
   cd mon-package-python

   # Installer Poetry si ce n'est pas déjà fait
   pipx install poetry

   # Installer les dépendances
   poetry install

   # Activer l'environnement virtuel
   poetry shell

   # Installer les pre-commit hooks
   pre-commit install

Prérequis
---------

* Python 3.10 ou supérieur
* pip (installé avec Python)
* Poetry (pour le développement)

Vérification de l'installation
-------------------------------

Pour vérifier que l'installation s'est bien déroulée:

.. code-block:: python

   import mon_package_python
   print(mon_package_python.__version__)

Vous devriez voir s'afficher le numéro de version du package.

Désinstallation
---------------

Pour désinstaller le package:

.. code-block:: bash

   pip uninstall mon-package-python
