# NidAlert — démonstration Webots

Cette scène montre une voiture miniature qui avance vers un nid-de-poule. Un capteur à ultrasons incliné vers la chaussée mesure la distance au sol. Quand le faisceau atteint le fond du creux, le programme allume la LED, déclenche le buzzer et arrête les roues pendant quelques secondes.

## Ouvrir

1. Ouvrir `worlds/nidalert.wbt` dans Webots.
2. Laisser le contrôleur `nidalert_controller` démarrer.
3. Appuyer sur **Run** si la simulation est en pause.
4. Regarder la console pour le message de détection et observer la LED, le buzzer et l’arrêt.

## Contenu

- Voiture 3D avec châssis, quatre roues et boîtier électronique stylisé.
- HC-SR04 représenté par le capteur `DistanceSensor` de Webots.
- Route avec une ouverture et un fond abaissé pour représenter le trou.
- Seuil de détection et temporisation réglables dans le contrôleur Python.

## Limite de la maquette

La scène est une démonstration de principe. Le HC-SR04 réel n’est pas simulé par son modèle acoustique exact : Webots fournit une mesure de distance idéale. La géométrie et le seuil doivent être recalibrés avec le montage réel. Cette scène est prévue pour illustrer la logique, pas pour certifier les performances du prototype.
