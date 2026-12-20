# ชุด Prompt ล็อกสไตล์ — ช่อง @chatkan.wangpradi

ถอดจากภาพปกเดิมของช่อง (เศรษฐศาสตร์/การเงิน แนวการ์ตูนแบน)

---

## กฎเหล็ก 3 ข้อ

**1. อย่าให้ AI เขียนตัวหนังสือไทย** — สระลอย วรรณยุกต์ผิดที่ทุกครั้ง
ใส่ `no text, no lettering, no words, no numbers` ในทุก prompt แล้วพิมพ์ไทยทับใน Canva

**2. แนบภาพปกเก่าไปด้วยทุกครั้ง** — ข้อความอย่างเดียวล็อกหน้าตัวละครไม่อยู่
ใน ChatGPT หรือ Canva ให้อัปโหลดภาพปกเดิม 1 ใบ แล้วค่อยพิมพ์ prompt
นี่คือสิ่งเดียวที่ทำให้ตัวละครเหมือนเดิมทุกคลิป

**3. เว้นที่ให้หัวเรื่อง** — ใส่ `leave the top third empty` เสมอ
ไม่งั้นตัวละครจะไปอยู่ตรงที่ต้องวางตัวหนังสือ

---

## บล็อกสไตล์ (วางเหมือนเดิมทุกครั้ง)

```
Flat vector cartoon illustration, thick rounded shapes, bold clean outlines,
no gradients except a soft radial glow behind the subject.

CHARACTER: a young Thai man, simple round face, pale warm skin, short dark
brown hair, small simple dot eyes, tiny pink blush circles on both cheeks,
no visible nose, friendly open expression. He wears a teal-green sweater
with a white collar, navy trousers and white sneakers. Waist-up, centred.

DECORATION: small four-point sparkle stars scattered around, soft drop
shadows, a gentle radial vignette from the centre outward.

COMPOSITION: vertical 9:16, subject in the lower two thirds, LEAVE THE TOP
THIRD EMPTY for a headline. Generous padding, nothing touching the edges.

STRICT: no text, no lettering, no words, no numbers, no logos, no watermark,
no photorealism, no 3D render, no gradient mesh, no busy background.
```

---

## ช่องที่เปลี่ยนทุกคลิป

ต่อท้ายบล็อกข้างบนด้วยสองบรรทัดนี้

```
SCENE: <ตัวละครกำลังทำอะไร + ของประกอบ>
BACKGROUND: solid <สี> with a soft radial glow
```

### ตัวอย่างที่ถอดจากปกเดิมของคุณ

| คลิป | SCENE | BACKGROUND |
|---|---|---|
| เงินหายไปไหน | hands raised in shock, mouth open, a takeaway coffee cup and a bubble tea beside him, gold coins floating away | solid peach `#F6C9A8` |
| ของลดราคา | wide sparkling eyes, holding up a blue t-shirt with a round discount badge on it | solid pink `#F8C8D4` |
| สังคม TOXIC | holding a round shield, a second character in a purple hoodie glaring from the right | deep indigo `#2A1B4A` |
| รัฐบาลพิมพ์เงิน | looking up puzzled, gold coins and banknotes raining down around him | dark navy `#141C33` |

---

## สูตรเลือกสีพื้นหลัง

เรื่องเงินหาย / ปัญหา / ความกลัว → พื้นเข้ม (indigo, navy)
เรื่องของถูก / ความอยาก / ช้อปปิ้ง → พื้นพาสเทลสด (ชมพู, พีช)
เรื่องสอน / วิธีทำ / ข้อคิด → พื้นอุ่นอ่อน (ครีม, เหลืองนวล)

หนึ่งภาพใช้สีพื้นเดียว ห้ามไล่เฉดหลายสี

---

## ขั้นตอนใช้งานจริง

1. เปิด ChatGPT หรือ Canva ในไอแพด
2. อัปโหลดภาพปกเก่า 1 ใบ
3. วางบล็อกสไตล์ + SCENE + BACKGROUND
4. ได้ภาพแล้ว เปิด Canva พิมพ์หัวเรื่องไทยทับ
   ฟอนต์หนา เส้นขอบเข้ม 6–8px เงาอ่อน ๆ ใต้ตัวอักษร
5. เซฟตัวละครที่ได้เป็น element ใน Canva ไว้ลากใช้ซ้ำ

---

## เช็กก่อนใช้

- [ ] ไม่มีตัวหนังสือหลงมาในภาพ
- [ ] ตัวละครใส่เสื้อเขียวคอขาวเหมือนเดิม
- [ ] บนสุดว่างพอวางหัวเรื่อง
- [ ] สีพื้นเดียว ไม่เบลอ ไม่รก
- [ ] เช็กเงื่อนไขว่าแอปนั้นอนุญาตให้ใช้เชิงพาณิชย์
