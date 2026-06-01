# Abrir uma imagem colorida, transformar em níveis de cinza, visualizar e salvar imagem gerada.

import cv2
imagem = cv2.imread("../fotos/VASCO.jpeg")

imagemCinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

cv2.imshow("Imagem acizentada", imagemCinza)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("OUTPUT/imagem_cinza.jpeg", imagemCinza)