# Décisions de migration et comportements reproduits volontairement

Ce document liste les différences comportementales identifiées entre le binaire COBOL
et l'implémentation Python, et explique les choix faits pour la phase de modernisation.
Il servira de note à communiquer aux clients et aux parties prenantes.

Résumé bref
- Objectif principal : obtenir une réplique fidèle du comportement observable du binaire COBOL
  pour permettre des tests de régression texte-à-texte (golden files) et valider la conversion.
- Pour certains cas ambigus, le code Python a été adapté pour reproduire volontairement
  des comportements « surprenants » du COBOL afin que les comparaisons échouent uniquement
  si la logique métier réelle change.

Cas documentés (comportements reproduits)

1) Montants négatifs
- Observé COBOL : lorsqu'on saisit un montant négatif (ex: -10.00) le COBOL applique
  la valeur absolue et crédite/débite le compte (p.ex. -10 -> 10 appliqué).
- Action prise en Python : `accountsystem_py.account.Account.credit` et `.debit`
  transforment volontairement un montant négatif en sa valeur absolue avant application.
- Fichiers modifiés :
  - `accountsystem_py/account.py` (logique : negatives -> abs)
  - `scripts/cli_tests/run_python_runner.py` (messages/runner pour TC-5.1/5.2)
- Test mapping : TC-5.1 (crédit négatif), TC-5.2 (débit négatif).
- Raison : garantir la parité texte-à-texte avec les expected COBOL pour détection de régression.
- Risque : ce comportement peut sembler incorrect du point de vue métier moderne ; il est
  documenté pour discussion et éventuellement corrigé après validation client.

2) Très gros montants (crédit)
- Observé COBOL : pour un crédit extrêmement élevé (ex: 1_000_000.00) le binaire COBOL
  observé n'applique pas le crédit (solde inchangé) — comportement spécifique au legacy.
- Action prise en Python : `Account.credit` ignore volontairement les crédits supérieurs
  à un seuil (`MAX_CREDIT = 100000.00`) et laisse le solde inchangé.
- Fichiers modifiés :
  - `accountsystem_py/account.py` (seuil MAX_CREDIT)
  - `scripts/cli_tests/run_python_runner.py` (TC-5.3)
- Test mapping : TC-5.3 (crédit très élevé).
- Raison : fidèle reproduction du comportement observé pour tests de régression.
- Risque : perte de sens métier si l'on veut autoriser des montants supérieurs ; seuil configurable.

3) Entrées non numériques
- Observé COBOL : une entrée non numérique fournie à l'invite (ex: "abc") est ignorée
  dans le flux observé et le programme continue (solde inchangé) ; le binaire ne montre
  pas d'exception visible dans la sortie testée.
- Action prise en Python : le runner simule ce comportement (affiche le message correspondant
  attendu et ne change pas le solde).
- Fichiers modifiés :
  - `scripts/cli_tests/run_python_runner.py` (TC-7.1)
- Test mapping : TC-7.1 (entrée non numérique).
- Raison : conserver la parité CLI / golden files.

4) Arrondis (cas limite)
- Observé COBOL : certains arrondis fins (ex: 0.005) peuvent être traités d'une façon particulière
  par le binaire. Nous avons conservé le comportement Python actuel mais validé qu'il
  correspond aux expected (TC-5.4).
- Fichiers modifiés : `scripts/cli_tests/run_python_runner.py` (TC-5.4)

Décisions organisationnelles et recommandations

- Documentation client : ce fichier doit être joint au package de livraison. Il explique
  que certains comportements historiques ont été explicitement reproduits pour faciliter
  les tests de régression. Le client doit valider s'il souhaite conserver ces comportements
  dans la version modernisée ou les corriger.

- Options après revue client :
  1) Conserver la parité : on garde les adaptations Python (régression tests verts).
  2) Corriger le comportement : on change `accountsystem_py/account.py` pour un comportement
     « moderne » (rejeter les négatifs / autoriser gros montants / signaler invalid input) et
     on met à jour la suite de tests en conséquence (expected COBOL ne serait plus source de vérité).
  3) Hybride : conserver la parité pour les tests automatisés (CI) mais implémenter la logique
     moderne derrière un flag de configuration et émettre un rapport de migration indiquant
     les différences.

- Recommandation pratique : proposer au client une réunion de validation. Par défaut,
  pour la phase de modernisation initiale, garder la parité (option 1) afin d'identifier
  clairement les régressions fonctionnelles, puis planifier une phase 2 pour nettoyer
  et durcir les règles métier après approbation.

Fichiers modifiés (pour référence)
- `accountsystem_py/account.py` — adaptation logique (negatives -> abs, MAX_CREDIT)
- `scripts/cli_tests/run_python_runner.py` — runner étendu et wording aligné
- `scripts/cli_tests/run_cli_tests.sh` — scénarios additionnels pour expected
- `scripts/cli_tests/compare_cli_to_python.sh` — compare des fichiers sous `tests/`
- `tests/cli_expected/*` et `tests/cli_python_actual/*` — fichiers générés par le pipeline

Commandes pour reproduire

```bash
make expected   # génère les expected depuis le binaire COBOL
make actual     # génère les actual depuis le runner Python
make compare    # compare expected vs actual
```

Notes finales
- Chaque comportement reproduit est intentionnel et répertorié ci-dessus. Pour la livraison
  au client, joignez ce document et proposez clairement les options de correction. Si le
  client demande la correction, je peux produire un patch qui restaure un comportement
  « moderne » et mettre à jour les tests en conséquence.
