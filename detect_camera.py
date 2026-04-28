import cv2
from ultralytics import YOLO

# Charger le modèle YOLOv8m
model = YOLO('yolov8m.pt')

# Ouvrir la caméra (0 = première caméra)
cap = cv2.VideoCapture(0)

print("Caméra active - Appuyez sur Q pour quitter")

while True:
    # Lire une image de la caméra
    ret, frame = cap.read()

    # Si la caméra ne fonctionne pas
    if not ret:
        print("Erreur: caméra introuvable")
        break

    # Lancer la détection sur l'image
    results = model(frame, stream=True, conf=0.5)

    # Dessiner les résultats sur l'image
    for result in results:
        annotated_frame = result.plot()

    # Afficher l'image avec les détections
    cv2.imshow('YOLOv8m - Détection', annotated_frame)

    # Quitter si on appuie sur Q
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Libérer la caméra et fermer les fenêtres
cap.release()
cv2.destroyAllWindows()
