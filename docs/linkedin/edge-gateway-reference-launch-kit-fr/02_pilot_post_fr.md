# Post pilote LinkedIn FR

## Version principale

J'ai publié un nouveau repository public: `edge-gateway-reference`.

L'idée n'était pas de montrer "encore un setup Nginx".
Je voulais montrer comment transformer une couche edge réelle en artefact public propre, lisible et défendable.

Le repo présente une architecture simple: une gateway Nginx Dockerisée placée devant plusieurs sites et services, avec des patterns de routage réutilisables pour:
- sites statiques
- frontends applicatifs
- APIs et services backend

Mais le point important est ailleurs.

Le travail le plus sérieux n'a pas été de publier des fichiers de conf. Il a été de durcir la surface publique:
- suppression des détails liés à l'environnement réel
- remplacement des visuels faibles par des schémas ASCII relisibles
- variables d'environnement et chemins neutralisés
- politique de sécurité explicite
- garde-fous GitHub pour bloquer les patterns sensibles, les artefacts et les docs cassées

C'est exactement le type de projet que j'aime construire:
une infra qui fonctionne, mais qui reste aussi transmissible, auditable et présentable.

Si vous gérez plusieurs sites ou produits derrière une même couche edge, je serais curieux de savoir comment vous standardisez aujourd'hui votre routage, vos checks et votre surface publique.

Repository:
https://github.com/Vlad-PLK/edge-gateway-reference

#Nginx #Docker #DevOps #Infrastructure #PlatformEngineering #OpenSource #LaCitadel

## Version courte

Je viens de publier `edge-gateway-reference`: une référence publique pour structurer une gateway Nginx multi-sites devant plusieurs services Dockerisés.

Le repo ne montre pas seulement du routage.
Il montre aussi comment rendre une infra publiable proprement: surface durcie, schémas ASCII, variables neutralisées, policy sécurité, garde-fous GitHub.

Repository:
https://github.com/Vlad-PLK/edge-gateway-reference

Vous gardez comment la frontière entre votre doc publique et votre runtime réel ?