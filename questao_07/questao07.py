# Abrir uma imagem colorida, transformar em tom de cinza, visualizar imagem de entrada.
# Apliquem uma limiarização (thresholding), visualizem os resultados e salvem.
# Obs: Busquem compreender os resultados da técnica.

import cv2

imagem = cv2.imread("../fotos/VASCO.jpeg")

imagemCinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)

cv2.imshow("Imagem acizentada", imagemCinza)
cv2.waitKey(0)
cv2.destroyAllWindows()

thresoldingImage = cv2.threshold(imagemCinza, 127, 255, cv2.THRESH_BINARY)[1]
cv2.imshow("Imagem Limiarizada", thresoldingImage)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("OUTPUT/imagem_limiarizada.jpg", thresoldingImage)