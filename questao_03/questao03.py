#Abrir uma imagem colorida em RGB, visualizar e salvar cada um dos canais separadamente.
# Obs: Busquem compreender o que significa cada um dos canais.

import cv2

imagem = cv2.imread("../fotos/VASCO.jpeg")

# ordem opencv B-G-R
b, g, r = cv2.split(imagem)

# IMAGEM AZUL
cv2.imshow("Imagem Azul", b)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("OUTPUT/imagem_azul.jpg", b)

# IMAGEM VERDE
cv2.imshow("Imagem Verde", g)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("OUTPUT/imagem_verde.jpg", g)

# IMAGEM VERMELHA
cv2.imshow("Imagem Vermelha", r)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("OUTPUT/imagem_vermelha.jpg", r)


