# Templates de posts FR

## Template 1 — architecture

J'aime les projets qui réduisent le chaos plus qu'ils n'ajoutent des couches.

`edge-gateway-reference` part d'un besoin simple: gérer plusieurs sites et services derrière une même couche Nginx, avec des règles lisibles et versionnées.

Le vrai sujet n'est pas la config brute.
Le vrai sujet, c'est la méthode:
- routage cohérent
- validation avant reload
- surface publique durcie
- doc qui peut être relue par quelqu'un d'autre

Repository:
https://github.com/Vlad-PLK/edge-gateway-reference

## Template 2 — sécurité de publication

Publier un repo infra sans fuite, c'est déjà un travail d'ingénierie.

Sur `edge-gateway-reference`, j'ai voulu rendre la frontière explicite entre ce qui peut être public et ce qui doit rester privé.

Résultat:
- exemples neutralisés
- chemins et variables publics contrôlés
- politique sécurité explicite
- garde-fous GitHub pour éviter les erreurs les plus courantes

## Template 3 — angle client / agence

Quand on gère plusieurs propriétés web, la dette ne vient pas seulement du code applicatif.
Elle vient aussi de la couche edge quand elle n'est ni standardisée ni documentée.

`edge-gateway-reference` est une réponse à ce problème: une référence claire pour garder la couche d'entrée simple, lisible et réutilisable.
