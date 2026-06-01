# Abrir uma imagem colorida, transformar em tom de cinza, visualizar imagem de entrada.
# Apliquem os filtros passa baixa mediana (cv_median) e media (cv_blur), visualizem os resultados e salvem.
# Obs: Busquem compreender os resultados de cada filtro.

import cv2

imagem = cv2.imread("../fotos/VASCO.jpeg")

imagemCinza = cv2.cvtColor(imagem, cv2.COLOR_BGR2GRAY)
cv2.imshow("Imagem acinzentada", imagemCinza)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Blur diferente?
passa_baixa = cv2.medianBlur(imagemCinza, 5)
cv2.imshow("Passa Baixa Mediana: ", passa_baixa)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("OUTPUT/passa_baixa_mediana.jpg", passa_baixa)

# Blur total
imagemBlur = cv2.blur(imagemCinza, (5, 5))
cv2.imshow("Blur Media", imagemBlur)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("OUTPUT/blurMedia.jpg", imagemBlur)