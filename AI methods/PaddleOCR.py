from paddleocr import PaddleOCR, draw_ocr
from PIL import Image

# Initialiser PaddleOCR avec la langue souhaitée (par défaut c'est l'anglais)
ocr = PaddleOCR(use_angle_cls=True, lang='fr')  # Langue "fr" pour le français
# Lire une image
img_path = './data/data triée/Siemens/1.webp'

# Effectuer l'OCR sur l'image
result = ocr.ocr(img_path, cls=True)

# Afficher les résultats
for line in result[0]:
    print(f"Texte: {line[1][0]} - Confiance: {line[1][1]}")

# Optionnel : Dessiner le texte reconnu sur l'image
image = Image.open(img_path).convert('RGB')
boxes = [elements[0] for elements in result[0]]
txts = [elements[1][0] for elements in result[0]]
scores = [elements[1][1] for elements in result[0]]

im_show = draw_ocr(image, boxes, txts, scores, font_path='path_to_your_font.ttf')

# Sauvegarder l'image annotée
im_show = Image.fromarray(im_show)
im_show.save('result_image.jpg')

# Afficher l'image
im_show.show()
