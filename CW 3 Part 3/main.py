
import cv2

img = cv2.imread("CW 3 Part 3\image2.png")

start_Point = (0,0)
end_Point = (100, 100)
color = (0, 255, 0)
thickness = 9

img = cv2.line(img, start_Point, end_Point, color, thickness)

cv2.imshow("img with line", img)

cv2.waitKey(0)

# - Drawing a Rectangle on an Image

start_Coord = (10,10)
end_Coord = (100,100)
color = (255, 0, 0)
thickness = 5

img = cv2.rectangle(img, start_Coord, end_Coord, color, thickness)
cv2.imshow("Image with Rectangle", img)

cv2.waitKey(0)
cv2.destroyAllWindows()