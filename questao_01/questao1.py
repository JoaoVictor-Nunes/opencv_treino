# 1) Abrir uma imagem colorida, visualizar e salvar.

import cv2

im = cv2.imread("../fotos/VASCO.jpeg")

cv2.imshow("Original", im)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite("OUTPUT/vasco.jpg", im)