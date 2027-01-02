import cv2
import numpy as np

from calibration import homography
from visualisation.pitch import draw_pitch

image_points = [(387, 65),
(16, 276),
(1265, 276),
(895, 65)]

pitch_points = [
    (0, 68),
    (0, 0),
    (105, 0),
    (105, 68)
]

H = homography.compute_homography(image_points, pitch_points)

players = [(np.float64(44.559660950386174), np.float64(10.820638453051073)),
(np.float64(44.615708487753295), np.float64(13.529489520657597)),
(np.float64(36.23245609458317), np.float64(17.482693491667618)),
(np.float64(35.1896366729701), np.float64(26.211427995565852)),
(np.float64(32.08076611625532), np.float64(39.89167341478012)),
(np.float64(34.19489560957518), np.float64(48.312166777418895)),
(np.float64(44.591768536723734), np.float64(48.85883258080309)),
(np.float64(46.934514778175625), np.float64(59.8999471124251)),
(np.float64(42.34409963973778), np.float64(34.00245424538516)),
(np.float64(43.59532313842625), np.float64(23.14689865474926))]


draw_pitch(players)

def click_event(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(homography.transform_point((x, y), H))


frame = cv2.imread("../detection/data/raw/frame.jpg")

cv2.imshow("Calibration", frame)

cv2.setMouseCallback("Calibration", click_event)

cv2.waitKey(0)
cv2.destroyAllWindows()

