#  	Abrir uma imagem colorida, transformar em HSV, visualizar e salvar cada um dos canais separadamente. Obs: Busquem compreender o que significa cada um dos canais.

import cv2

imagem = cv2.imread("../fotos/VASCO.jpeg")

imagemHSV = cv2.cvtColor(imagem, cv2.COLOR_BGR2HSV)

# ordem HSV H (Hue/Matiz) S(Saturation/Saturacao) V(Value/Brilho)
h, s, v = cv2.split(imagemHSV)

# Canal H
cv2.imshow("Canal H", h)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("OUTPUT/canal_h.jpg", h)

# Canal S
cv2.imshow("Canal S", s)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("OUTPUT/canal_s.jpg", s)

# Canal V
cv2.imshow("Canal V", v)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("OUTPUT/canal_v.jpg", v)