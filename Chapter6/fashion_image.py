import cv2
import torch
from PIL import Image
from transformers import YolosImageProcessor, YolosForObjectDetection
import random

# 1. โหลดโมเดลและตัวประมวลผลภาพ (ใช้ตัวที่ดาวน์โหลดไว้แล้วในเครื่อง)
model_name = "valentinafeve/yolos-fashionpedia"
image_processor = YolosImageProcessor.from_pretrained(model_name)
model = YolosForObjectDetection.from_pretrained(model_name)

# 2. อ่านไฟล์รูปภาพ (เปลี่ยนชื่อไฟล์ให้ตรงกับรูปที่คุณนำมาวางในโฟลเดอร์ Chapter6)
image_path = "test.png" 
image = Image.open(image_path).convert("RGB")

# 3. ให้ AI วิเคราะห์รูปภาพ
inputs = image_processor(images=image, return_tensors="pt")
outputs = model(**inputs)

# 4. แปลงผลลัพธ์เป็นพิกัดกรอบสี่เหลี่ยม (ตั้งค่าความมั่นใจขั้นต่ำ 0.7 หรือ 70%)
target_sizes = torch.tensor([image.size[::-1]])
results = image_processor.post_process_object_detection(outputs, threshold=0.7, target_sizes=target_sizes)[0]

# 5. แปลงรูปเป็นรูปแบบของ OpenCV เพื่อวาดกรอบสี่เหลี่ยม
cv_image = cv2.imread(image_path)

# สุ่มสีสำหรับแต่ละหมวดหมู่เสื้อผ้า
colors = {}

for score, label, box in zip(results["scores"], results["labels"], results["boxes"]):
    box = [int(i) for i in box.tolist()]
    label_name = model.config.id2label[label.item()]
    confidence = round(score.item(), 2)
    
    # กำหนดสีกรอบไม่ให้ซ้ำกันในแต่ละคลาส
    if label_name not in colors:
        colors[label_name] = (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))
    color = colors[label_name]
    
    x1, y1, x2, y2 = box
    
    # วาดกรอบสี่เหลี่ยม
    cv2.rectangle(cv_image, (x1, y1), (x2, y2), color, 3)
    
    # วาดพื้นหลังและข้อความป้ายชื่อ
    text = f"{label_name} ({confidence})"
    (text_w, text_h), _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)
    cv2.rectangle(cv_image, (x1, y1 - text_h - 10), (x1 + text_w + 10, y1), color, -1)
    cv2.putText(cv_image, text, (x1 + 5, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)

# 6. บันทึกไฟล์ผลลัพธ์ออกมาเป็นรูปใหม่
output_path = "result_fashion.jpg"
cv2.imwrite(output_path, cv_image)
print(f"วิเคราะห์เสร็จสิ้น! บันทึกไฟล์ผลลัพธ์ไว้ที่: {output_path}")

# แสดงหน้าต่างรูปภาพผลลัพธ์ขึ้นมา (กดปุ่มใดก็ได้บนคีย์บอร์ดเพื่อปิด)
cv2.imshow("Fashion Detection Result", cv_image)
cv2.waitKey(0)
cv2.destroyAllWindows()