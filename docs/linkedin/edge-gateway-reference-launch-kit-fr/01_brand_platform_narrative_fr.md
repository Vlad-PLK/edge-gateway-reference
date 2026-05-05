# Narratif de marque et de plateforme

## Positionnement

`edge-gateway-reference` n'est pas une démo cosmétique.

C'est une référence publique qui montre comment structurer une couche edge Nginx devant plusieurs sites et services Dockerisés, avec un vrai cadre d'exploitation: routage versionné, validation avant reload, séparation entre surface publique et vérité runtime, et garde-fous GitHub pour éviter les fuites.

## Problème traité

Beaucoup d'équipes grandissent avec des setups improvisés:
- un serveur par projet
- des configs modifiées à la main
- des conventions qui changent d'un client à l'autre
- aucune frontière claire entre doc publique et infra réelle

À court terme, ça fonctionne.
À moyen terme, ça devient fragile, difficile à relire, et impossible à montrer proprement.

## Réponse apportée

Le projet propose un modèle simple et robuste:
- un point d'entrée Nginx unique
- des patterns de routage réutilisables
- des exemples de sites statiques, frontends et APIs
- des checks avant publication et avant rechargement
- une documentation assez claire pour être relue par un client technique, un pair, ou un recruteur senior

## Ce que cela dit de La Citadel

La Citadel ne se limite pas à livrer des sites.

La valeur vient aussi de la couche opératoire derrière:
- standardiser le déploiement
- réduire le bruit infra
- documenter les règles
- durcir la surface publique
- rendre les systèmes compréhensibles et transmissibles

## Preuves concrètes à mettre en avant

- Compose public avec variables d'environnement et privilèges réduits
- exemples Nginx versionnés par cas d'usage
- diagrammes ASCII relisibles dans le repo
- politique de sécurité explicite
- workflow GitHub qui bloque patterns sensibles, artefacts, docs cassées et erreurs de config

## Message central

Le projet montre une chose simple: une bonne infra n'est pas seulement fonctionnelle. Elle doit aussi être relisible, réutilisable, vérifiable, et publiable sans mettre en risque l'environnement réel.
