import cv2
import torch
from PIL import Image
from transformers import pipeline

# 1. โหลดโมเดลแยกแยะอารมณ์ใบหน้าจาก Hugging Face
model_name = "trpakov/vit-face-expression"
print(f"กำลังโหลดโมเดล {model_name} ...")
emotion_classifier = pipeline("image-classification", model=model_name)

# 2. อ่านไฟล์รูปภาพ (เปลี่ยนชื่อไฟล์ให้ตรงกับรูปที่คุณนำมาวางในโฟลเดอร์ Chapter6)
image_path = "face.jfif"
image = Image.open(image_path).convert("RGB")

# 3. ให้ AI วิเคราะห์อารมณ์ใบหน้า
results = emotion_classifier(image)

# แสดงผลลัพธ์ทั้งหมดใน Terminal
print("\n--- ผลการวิเคราะห์อารมณ์ใบหน้า ---")
for res in results:
    print(f"อารมณ์: {res['label']:<10} | ความมั่นใจ: {res['score']*100:.2f}%")

# 4. นำอารมณ์ที่ AI มั่นใจที่สุดมาเขียนลงบนรูปภาพ
top_result = results[0]
label = top_result["label"]
confidence = top_result["score"] * 100

cv_image = cv2.imread(image_path)

# วาดแถบพื้นหลังสีดำด้านบนเพื่อให้ข้อความอ่านง่าย
h, w, _ = cv_image.shape
cv2.rectangle(cv_image, (0, 0), (w, 55), (0, 0, 0), -1)

# เขียนข้อความผลลัพธ์ลงบนรูป
text = f"Emotion: {label.upper()} ({confidence:.1f}%)"
cv2.putText(cv_image, text, (15, 38), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2)

# 5. บันทึกไฟล์ผลลัพธ์ออกมาเป็นรูปใหม่
output_path = "result_emotion.jpg"
cv2.imwrite(output_path, cv_image)
print(f"\nวิเคราะห์เสร็จสิ้น! บันทึกไฟล์ผลลัพธ์ไว้ที่: {output_path}")

# แสดงหน้าต่างรูปภาพผลลัพธ์ขึ้นมา (กดปุ่มใดก็ได้บนคีย์บอร์ดเพื่อปิด)
cv2.imshow("Facial Emotion Recognition", cv_image)
cv2.waitKey(0)
cv2.destroyAllWindows()