# Piliers de contenu et calendrier 30 jours

## Piliers

### 1. Architecture edge
Sujet:
- pourquoi une gateway unique devient utile dès qu'on gère plusieurs propriétés

Angles:
- centralisation du routage
- réduction du chaos serveur
- standardisation des patterns Nginx

### 2. Discipline opérationnelle
Sujet:
- validation avant reload
- review de config
- séparation entre exemple et production

Angles:
- coûts cachés des modifs manuelles
- pourquoi la lisibilité compte autant que la disponibilité

### 3. Sécurité de surface publique
Sujet:
- comment publier une infra sans publier l'infra réelle

Angles:
- neutralisation des chemins
- protection contre les leaks courants
- garde-fous CI

### 4. Ingénierie de transmission
Sujet:
- faire des repos qui peuvent être repris, audités ou réutilisés

Angles:
- doc utile
- conventions stables
- diagrammes lisibles

## Calendrier 30 jours

### Semaine 1
- J1: post de lancement principal
- J3: mini-post sur la différence entre "repo public" et "surface publique propre"
- J5: focus sur les diagrammes ASCII et pourquoi ils sont plus honnêtes que certains visuels marketing

### Semaine 2
- J8: post sur validation avant reload
- J10: extrait d'une conf type frontend/API
- J12: post sur la réduction des privilèges dans le Compose public

### Semaine 3
- J15: post sur la valeur business d'une couche edge standardisée
- J17: post comparatif entre infra bricolée et infra transmissible
- J19: capture README + angle portfolio technique

### Semaine 4
- J22: post sur les garde-fous GitHub
- J25: retour d'expérience sur la publication d'un repo infra public
- J29: synthèse des apprentissages + appel à discussion

## Règles d'exécution

- 1 idée principale par post
- paragraphes courts
- pas de ton grandiloquent
- toujours appuyer avec une preuve concrète issue du repo
