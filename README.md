# Chapter 6: Client-Side Development & AI Model

## ข้อมูลนักศึกษา
* **ชื่อ-นามสกุล:** [นายหฤษฎ์ ศรีเดือน]
* **รหัสนักศึกษา:** [6814952029]

---

## ชื่อโมเดล AI ที่ใช้ (Homework)
1. **Facial Emotion Recognition (ต่อยอดแบบฝึกหัดที่ 3)**
   * โมเดล: `trpakov/vit-face-expression`
   * ที่มา: https://huggingface.co/trpakov/vit-face-expression
2. **Toxic Comment Classification (ต่อยอดแบบฝึกหัดที่ 2)**
   * โมเดล: `@tensorflow-models/toxicity`
   * ที่มา: https://github.com/tensorflow/tfjs-models/tree/master/toxicity

---

## รายละเอียดการทำงานของแอปพลิเคชัน
1. **`emotion_image.py` (วิเคราะห์อารมณ์จากใบหน้า)**
   * รับไฟล์ภาพนิ่ง (`face.jfif`) มาประมวลผลผ่าน Hugging Face `pipeline("image-classification")`
   * จำแนกอารมณ์ใบหน้า 7 ประเภท (เช่น happy, sad, angry, neutral, surprise) พร้อมแสดงค่าความมั่นใจเป็นเปอร์เซ็นต์
   * วาดแถบข้อความผลลัพธ์ลงบนภาพและบันทึกเป็นไฟล์ `result_emotion.jpg`
2. **`toxicity.html` (ตรวจจับข้อความไม่เหมาะสมบนเว็บ)**
   * รันฝั่งลูกข่าย (Client-Side) บนเบราว์เซอร์ด้วย TensorFlow.js
   * รับประโยคภาษาอังกฤษจากผู้ใช้แล้ววิเคราะห์ความเสี่ยง 7 หมวดหมู่ (เช่น insult, obscene, threat, toxicity)
3. **`fashion_image.py` (แบบฝึกหัดที่ 3 - YOLOS Object Detection)**
   * ปรับโค้ดจาก `fashion.py` ให้รับไฟล์รูปภาพนิ่งแทนกล้องเว็บแคม และวาดกรอบสี่เหลี่ยมตรวจจับเสื้อผ้า/เครื่องประดับด้วยโมเดล `valentinafeve/yolos-fashionpedia`

---

## วิธีติดตั้งและการรันโปรแกรม (Setup Instructions)

### 1. สร้างและเปิดใช้งาน Virtual Environment (Python 3.11)

py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1

แบบฝึกหัด1
<img width="1919" height="1079" alt="แบบฝึกหัด1" src="https://github.com/user-attachments/assets/6d3fc9b1-7a59-45e1-b6c2-9d16842d65e3" />
แบบฝึกหัด2
<img width="1919" height="1079" alt="แบบฝึกหัด2" src="https://github.com/user-attachments/assets/a5fb027f-7610-4791-aea1-77e2ae44af5b" />
แบบฝึกหัด3
<img width="1568" height="1076" alt="แบบฝึกหัด3" src="https://github.com/user-attachments/assets/0e9b5c23-9d45-4def-b22a-52682db00e98" />

ต่อยอดแบบฝึก2
<img width="1334" height="1079" alt="สกรีนช็อต 2026-12-24 105027" src="https://github.com/user-attachments/assets/3a89aeac-d8e9-44eb-9170-44821ed1d27e" />
ต่อยอดแบบฝึก3
<img width="1855" height="1079" alt="สกรีนช็อต 2026-12-24 112932" src="https://github.com/user-attachments/assets/b0333abb-1346-47a1-ace9-ffe167bf5816" />
