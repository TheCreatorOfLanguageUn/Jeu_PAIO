# PAIO — Fiche récapitulative de conception
 
**PAIO** : Platformer Actif Incremental Oswaldo
 
**Personnage principal :** Oswaldo
**Genre :** jeu de plateforme 2D avec progression incrémentale.
 
**Objet de cette fiche :** regrouper les décisions prises sur la progression, l'endurance et les quatre branches de compétences, ainsi que le fonctionnement de la préparation pendant la nuit.
 
---
 
## 1. Principe général de la progression
 
La progression du personnage passe par un arbre de compétences composé de quatre branches : **Physique**, **Adaptation**, **Préparation** et **Construction**. Les compétences permettent soit d'améliorer les capacités d'Oswaldo, soit de débloquer de nouvelles actions et possibilités de jeu.
 
Chaque branche contient cinq compétences principales, sauf Physique qui en compte actuellement six avec l'ajout de Repos.
 
Le principe envisagé est un maximum de cinq niveaux par compétence : le niveau 1 peut débloquer une capacité, puis les niveaux suivants l'améliorent. Ce fonctionnement est confirmé pour Adaptation ; il reste à préciser pour toutes les autres compétences.
 
---
 
## 2. Endurance et repos
 
Les actions physiques consomment de l'endurance :
 
- Courir consomme progressivement de l'endurance.
- Sauter, grimper et nager consomment également de l'endurance.
- Marcher permet de récupérer lentement de l'endurance.
- Rester immobile permet de récupérer l'endurance plus rapidement.
### Compétence « Repos »
 
La compétence Repos permet à Oswaldo de récupérer instantanément une partie de son endurance en échange de temps retiré au chronomètre. Elle ne peut être utilisée que lorsque Oswaldo est au sol : pas pendant un saut, une chute, une escalade ou une nage.
 
Les valeurs proposées précédemment (récupération et secondes perdues selon le niveau) sont des exemples de réglage et ne sont pas encore validées.
 
---
 
## 3. Arbre de compétences
 
### Physique
 
| Compétence | Fonctionnement |
|---|---|
| Vitesse | Oswaldo se déplace plus rapidement. |
| Endurance | Augmente la réserve maximale d'endurance. |
| Saut | Permet de sauter plus haut. |
| Résistance au poison | Réduit les effets négatifs du poison. |
| Vie | Augmente les points de vie maximum. |
| Repos | Récupère instantanément de l'endurance en échange de temps au chronomètre ; utilisable uniquement au sol. |
 
### Adaptation
 
| Compétence | Fonctionnement |
|---|---|
| Discrétion | Débloque la discrétion ; les ennemis repèrent moins facilement Oswaldo. |
| Escalade | Débloque la capacité de grimper ; les niveaux suivants rendent l'escalade plus rapide et plus facile. |
| Natation | Débloque la capacité de nager ; les niveaux suivants augmentent la vitesse et réduisent le coût en endurance. |
| Perception | Débloque la détection des ingrédients et objets ; les niveaux suivants augmentent la distance de détection. |
| Survie | Débloque la détection des dangers du terrain ; les niveaux suivants l'améliorent. |
 
### Préparation
 
| Compétence | Fonctionnement |
|---|---|
| Cuisine | Compétence liée à la préparation des aliments. |
| Alchimie | Compétence liée à la préparation des potions. |
| Qualité | Améliore la qualité des préparations. |
| Conservation | Augmente la durée des effets des préparations. |
| Expérimentation | Permet de découvrir de nouvelles recettes. |
 
### Construction
 
| Compétence | Fonctionnement |
|---|---|
| Abris | Débloque la construction de tentes. |
| Amélioration | Permet d'améliorer les abris : cabane, barricade et maison. |
| Atelier | Débloque une table de fabrication. |
| Four | Débloque un four qui peut améliorer la qualité des aliments. |
| Ingénierie | Débloque des constructions spéciales comme les ponts et les barricades. |
 
---
 
## 4. Règles particulières de la branche Adaptation
 
Au début du jeu, Oswaldo ne possède pas les capacités d'Adaptation. Les cinq compétences sont bloquées au départ. Le niveau 1 débloque la capacité correspondante ; les niveaux 2 à 5 améliorent son efficacité.
 
En particulier, Oswaldo ne peut absolument pas grimper ni nager avant d'avoir débloqué Escalade et Natation.
 
---
 
## 5. Préparation : utilisation pendant la nuit
 
La préparation se déroule pendant la phase de nuit. Le joueur utilise les ingrédients récoltés pendant l'exploration pour tenter de créer des aliments ou des potions. L'objectif est de découvrir les recettes par expérimentation plutôt que de suivre une liste de recettes déjà révélées.
 
### Organisation proposée de l'interface
 
- **Inventaire :** affiche les ingrédients disponibles.
- **Emplacements d'ingrédients :** permet de sélectionner les ingrédients à combiner.
- **Bouton Préparer :** lance l'expérience.
- **Résultat :** présente ce qui a été obtenu, ses bonus et ses effets négatifs éventuels.
### Nombre d'ingrédients
 
Au début, le joueur ne peut placer que deux ingrédients. Il pourra ensuite débloquer davantage d'emplacements grâce à la progression. Le nombre maximum et les niveaux précis de déblocage restent à définir.
 
---
 
## 6. Découverte et carnet de recettes
 
Les recettes ne sont pas automatiquement enregistrées par le jeu. Le joueur doit les noter lui-même s'il souhaite s'en souvenir.
 
Le carnet propose deux méthodes complémentaires :
 
- **Notes structurées :** ingrédients utilisés, résultat obtenu et effets observés.
- **Notes libres :** observations, astuces et remarques personnelles.
Le joueur peut donc garder une trace de ses découvertes, mais c'est lui qui décide quoi écrire dans son carnet.
 
---
 
## 7. Préparations ratées et poison
 
Une expérience ratée ne donne pas simplement rien : elle produit tout de même un aliment. Cet aliment apporte un petit effet bonus, mais aussi un effet négatif important appelé « poison ». Les effets du poison peuvent varier selon la préparation.
 
| Effet possible | Conséquence possible |
|---|---|
| Lenteur | Oswaldo se déplace moins vite. |
| Faiblesse | Les actions consomment davantage d'endurance. |
| Vertige | Les mouvements peuvent être perturbés. |
| Maladie | Oswaldo perd progressivement de la vie. |
| Fatigue | La récupération d'endurance est ralentie. |
 
### Résistance au poison
 
La compétence Résistance au poison, dans la branche Physique, réduit les effets négatifs du poison. Les valeurs de réduction par niveau et la possibilité de neutraliser complètement certains effets restent à équilibrer.
 
---
 
## 8. Décisions confirmées et éléments à préciser
 
### Décisions confirmées
 
- Le jeu s'appelle PAIO, pour Platformer Actif Incremental Oswaldo.
- Le personnage principal s'appelle Oswaldo.
- L'arbre comprend quatre branches : Physique, Adaptation, Préparation et Construction.
- Courir, sauter, grimper et nager consomment de l'endurance.
- L'endurance remonte lentement en marchant et plus rapidement à l'arrêt.
- Repos consomme du temps au chronomètre et ne fonctionne qu'au sol.
- Les cinq compétences d'Adaptation sont bloquées au début ; leur niveau 1 débloque la capacité.
- Le joueur découvre les recettes par expérimentation et doit les noter lui-même.
- Le carnet permet des notes structurées et libres.
- Deux ingrédients maximum au début, puis davantage par progression.
- Une préparation ratée donne un aliment avec un petit bonus et un effet négatif de poison.
- La résistance au poison réduit les effets négatifs.
### À définir plus tard
 
- Les coûts et effets chiffrés de chaque niveau de compétence.
- Le nombre exact de niveaux et d'emplacements d'ingrédients débloqués.
- Les règles qui déterminent si une expérience réussit ou échoue.
- La perte éventuelle d'ingrédients après une expérience.
- Les effets précis, intensités et durées des aliments et du poison.
- Les valeurs exactes de résistance au poison.
- Les rôles précis du four, de la qualité, de Cuisine et d'Alchimie dans le calcul du résultat.
---
 
*Fiche de travail évolutive — les propositions non explicitement validées sont indiquées comme éléments à préciser et ne doivent pas être considérées comme des règles définitives.*
 
