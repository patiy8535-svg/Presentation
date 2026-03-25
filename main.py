import cv2
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader

video_path = "Video.mp4"
output_folder = "frames"
pdf_path = "presentation.pdf"
frame_interval = 2
os.makedirs(output_folder, exist_ok=True)

cap = cv2.VideoCapture(video_path)

fps = cap.get(cv2.CAP_PROP_FPS)

frame_count = 0
saved_count = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    if int(frame_count % (fps * frame_interval)) == 0:
        filename = os.path.join(output_folder, f"frame_{saved_count}.jpg")
        cv2.imwrite(filename, frame)
        saved_count += 1

    frame_count += 1

cap.release()

print(f"Сохранено кадров: {saved_count}")

c = canvas.Canvas(pdf_path, pagesize=A4)

width, height = A4

for i in range(saved_count):
    img_path = os.path.join(output_folder, f"frame_{i}.jpg")
    img = ImageReader(img_path)
    c.drawImage(img, 0, 0, width=width, height=height)
    c.showPage()

c.save()

print("Презентация создана")