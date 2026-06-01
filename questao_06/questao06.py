# Abrir uma imagem colorida, transformar em tom de cinza, visualizar imagem de entrada.
# Apliquem os filtros passa alta de canny (cv_canny), visualizem os resultados e salvem.
# Obs: Busquem compreender os resultados do filtro.

import cv2

imagem = cv2.imread("../fotos/VASCO.jpeg")

imagemCinza = cv2.cvtColor(imagem, cv2.COLOR_RGB2GRAY)
cv2.imshow("Imagem acizentada", imagemCinza)
cv2.waitKey(0)
cv2.destroyAllWindows()

# prioriza bordas da imagem (oposto do blur da questao anterior ?)
cannyImage = cv2.Canny(imagemCinza, 100, 200)
cv2.imshow("imagem com filtro passa alta", cannyImage)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("OUTPUT/passa_alta.jpg", cannyImage)
