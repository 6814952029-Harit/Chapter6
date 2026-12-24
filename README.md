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

แบบฝึกหัด2

แบบฝึกหัด3

ต่อยอดแบบฝึก2

ต่อยอดแบบฝึก3
