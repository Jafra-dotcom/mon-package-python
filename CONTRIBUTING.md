# Guide de Contribution

Merci de votre intérêt pour contribuer à Mon Package Python ! 🎉

## Comment contribuer

### Signaler un bug

Si vous trouvez un bug, veuillez :

1. Vérifier que le bug n'a pas déjà été signalé dans les [Issues](https://github.com/username/mon-package-python/issues)
2. Ouvrir une nouvelle issue avec un titre descriptif
3. Inclure :
   - Une description claire du bug
   - Les étapes pour le reproduire
   - Le comportement attendu vs le comportement observé
   - Votre environnement (OS, version Python, version du package)
   - Si possible, un exemple de code minimal

### Proposer une nouvelle fonctionnalité

Pour proposer une amélioration :

1. Ouvrir une issue avec le label "enhancement"
2. Décrire clairement la fonctionnalité souhaitée
3. Expliquer pourquoi elle serait utile
4. Proposer une implémentation si vous en avez une en tête

### Soumettre des modifications

1. **Fork le projet**
   ```bash
   git clone https://github.com/username/mon-package-python.git
   cd mon-package-python
   ```

2. **Créer une branche**
   ```bash
   git checkout -b feature/ma-nouvelle-fonctionnalite
   ```

3. **Installer l'environnement de développement**
   ```bash
   poetry install
   poetry shell
   pre-commit install
   ```

4. **Faire vos modifications**
   - Suivez le style de code existant
   - Ajoutez des tests pour votre code
   - Mettez à jour la documentation si nécessaire

5. **Exécuter les tests**
   ```bash
   # Tests unitaires
   poetry run pytest

   # Avec couverture
   poetry run pytest --cov

   # Linting
   ruff check .

   # Formatage
   ruff format .
   ```

6. **Commiter vos changements**
   ```bash
   git add .
   git commit -m "feat: ajoute une nouvelle fonctionnalité géniale"
   ```

   Utilisez des messages de commit clairs suivant la convention :
   - `feat:` pour une nouvelle fonctionnalité
   - `fix:` pour une correction de bug
   - `docs:` pour la documentation
   - `test:` pour les tests
   - `refactor:` pour une refactorisation
   - `style:` pour le formatage

7. **Pousser vers votre fork**
   ```bash
   git push origin feature/ma-nouvelle-fonctionnalite
   ```

8. **Ouvrir une Pull Request**
   - Allez sur GitHub et créez une PR
   - Remplissez le template de PR
   - Liez les issues pertinentes
   - Attendez la revue de code

## Standards de code

### Style Python

Nous suivons les standards PEP 8 avec quelques adaptations :

- Longueur de ligne maximale : 88 caractères
- Utilisation de Ruff pour le linting et formatage
- Docstrings au format Google
- Type hints pour toutes les fonctions publiques

### Tests

- Tous les nouveaux code doit avoir des tests
- Visez une couverture de code > 80%
- Utilisez pytest pour écrire les tests
- Nommez les tests clairement : `test_fonction_cas_specifique`

### Documentation

- Ajoutez des docstrings à toutes les fonctions publiques
- Incluez des exemples dans les docstrings
- Mettez à jour le README si nécessaire
- Ajoutez des sections dans la documentation Sphinx si pertinent

## Processus de revue

1. Un mainteneur examinera votre PR
2. Des changements peuvent être demandés
3. Une fois approuvée, votre PR sera fusionnée
4. Votre contribution sera créditée dans les notes de version

## Code de conduite

### Notre engagement

Nous nous engageons à faire de la participation à notre projet une expérience sans harcèlement pour tous, quels que soient :
- L'âge
- La taille corporelle
- Le handicap
- L'ethnicité
- L'identité et l'expression de genre
- Le niveau d'expérience
- La nationalité
- L'apparence personnelle
- La race
- La religion
- L'identité et l'orientation sexuelles

### Nos standards

Exemples de comportements qui contribuent à créer un environnement positif :
- Utiliser un langage accueillant et inclusif
- Respecter les différents points de vue et expériences
- Accepter gracieusement les critiques constructives
- Se concentrer sur ce qui est le mieux pour la communauté
- Faire preuve d'empathie envers les autres membres

Exemples de comportements inacceptables :
- L'utilisation de langage ou d'images à caractère sexuel
- Les commentaires insultants ou désobligeants (trolling)
- Le harcèlement public ou privé
- La publication d'informations privées sans permission
- Tout autre comportement inapproprié en milieu professionnel

## Questions ?

Si vous avez des questions, n'hésitez pas à :
- Ouvrir une issue
- Nous contacter par email
- Rejoindre nos discussions GitHub

Merci pour votre contribution ! 🙏
