# YOLOv8 Object Detection 🎯

## Description
Détection d'objets en temps réel avec YOLOv8m et une caméra webcam.

## Installation
pip install ultralytics opencv-python

## Utilisation
python3 detect_camera.py

## Modèle
- YOLOv8m (Medium)
- Détecte 80 types d'objets

## ⚠️ Problème rencontré
Le projet fonctionne correctement sur le plan du code,
mais la caméra n'est pas accessible depuis VirtualBox.

Ubuntu (VirtualBox) ne détecte pas le périphérique /dev/video0.

## ✅ Ce qui fonctionne
- Installation de YOLOv8m ✅
- Téléchargement du modèle (49.7MB) ✅
- Code de détection prêt ✅

## ❌ Ce qui ne fonctionne pas
- Accès à la caméra depuis VirtualBox ❌

## Solution possible
- Utiliser Ubuntu en Dual Boot
- Ou activer USB Camera dans les paramètres VirtualBox
