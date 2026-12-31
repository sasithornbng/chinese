# Chinese Vocabulary Vault · 汉语词汇库

เว็บฝึกคำศัพท์จีน–อังกฤษ บทที่ 1–23 จากไฟล์คำศัพท์ของผู้เรียน  
649 รายการ · 17 หมวดหมู่ · ประโยคตัวอย่างจีนและคำแปลอังกฤษครบทุกการ์ด

## ใช้โปรแกรม

- **Flashcards:** เลือกบทหรือหมวดหมู่ด้านซ้าย (ไม่เลือกหมายถึงทั้งหมด) สลับ Chinese → English และ English → Chinese ได้ เปิด/ปิด Pinyin กด Reveal answer & example เพื่อดูความหมายและตัวอย่าง เลือก Review again หรือ Mastered เพื่อจัดชุดทบทวน ใช้ Shuffle deck เพื่อสุ่มลำดับ
- **Word library:** ค้นหาจาก Hanzi, Pinyin (พิมพ์ไม่ใส่วรรณยุกต์ได้), English และประโยคตัวอย่าง ดาวน์โหลด CSV ที่กรองแล้วได้
- **Quick quiz:** เลือกคำแปลอังกฤษจากตัวเลือก หากตอบผิดจะเพิ่มเข้า Review again
- **Manage progress:** ความคืบหน้าเป็นของแต่ละ session ไม่แชร์ให้คนอื่น หากจะออกจากเว็บให้กด Export my progress แล้วนำกลับมาด้วย Restore progress

## วิธีเปิดบนคอมพิวเตอร์

แตกไฟล์ ZIP แล้วเข้าไปในโฟลเดอร์ที่มี `app.py` และ `vocabulary.csv`

ควรใช้ Python 3.12 (หรือเวอร์ชันที่ Streamlit รองรับ) เปิด Terminal แล้วรัน:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

เปิด http://localhost:8501 หากเว็บไม่เปิดอัตโนมัติ ไม่ต้องใช้ API key

## ทำเว็บไซต์ฟรีแล้วส่งลิงก์ให้เพื่อน (Streamlit Community Cloud)

1. สมัครหรือเข้าสู่ระบบ GitHub ที่ https://github.com
2. กด New repository ตั้งชื่อ เช่น `chinese-vocabulary-vault` เลือก Public แล้ว Create repository
3. แตก ZIP และนำไฟล์ในโฟลเดอร์นี้ขึ้น repository โดยให้ `app.py`, `vocabulary.csv`, `requirements.txt` อยู่ที่ root เดียวกัน และให้อัปโหลด `.streamlit/config.toml` ด้วย (ถ้าหาโฟลเดอร์ซ่อนไม่เจอ ให้สร้างไฟล์ใหม่ใน GitHub โดยตั้งชื่อ `.streamlit/config.toml` แล้วคัดลอกเนื้อหาจากไฟล์ที่ให้)
4. เปิด https://share.streamlit.io/ ลงชื่อเข้าใช้และเชื่อม GitHub
5. กด Create app > เลือกแอปที่มีอยู่แล้ว > เลือก repository ของคุณ, branch ที่อัปโหลด (ส่วนใหญ่คือ `main`), และ Main file path = `app.py`
6. เลือกชื่อ subdomain หากยังว่าง เช่น `chinese-vocabulary-vault` และกด Deploy
7. เปิด App settings > Sharing ตรวจว่าเป็น Public จากนั้นส่ง URL จริงที่ระบบออกให้ ซึ่งอยู่ในรูปแบบ `https://your-app-name.streamlit.app` ให้เพื่อน

เพื่อนใช้ผ่านเบราว์เซอร์ ไม่ต้องลง Python และไม่ต้องอัปโหลด Excel ของตัวเอง
หมายเหตุ: Streamlit Community Cloud มีข้อจำกัดทรัพยากร และเว็บที่ไม่มีผู้เข้าใช้อาจเข้าสู่โหมดพัก (ผู้เข้าชมปลุกได้) ชื่อ subdomain เป็นตัวอย่าง ไม่ได้สร้าง URL จริงไว้ล่วงหน้า โปรดแชร์เฉพาะข้อมูลที่คุณมีสิทธิ์เผยแพร่

คู่มือทางการ:
- https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app
- https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app
- https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app

## Google Colab

ถ้าคุณใช้ Colab อยู่แล้ว สามารถใช้เพื่อแก้ไข Python/CSV แล้วดาวน์โหลดไฟล์กลับมาขึ้น GitHub ได้
Colab ไม่ใช่โฮสต์เว็บถาวร จึงแนะนำให้เผยแพร่ผ่าน Streamlit Community Cloud โดยตรงแทนการเปิดลิงก์ชั่วคราวจาก notebook

## ข้อมูลและการแก้ไข

`vocabulary.csv` มี id, lesson, category, hanzi, pinyin, english, example_zh, example_en
เป็นรายการ 649 แถวจากไฟล์ที่แนบ รักษาคำซ้ำคนละบทไว้ตามฐานข้อมูลเดิม
คำแปลอังกฤษของบท 14–23 ที่ขาดอยู่ 350 รายการได้รับการเติมใหม่ และประโยคตัวอย่างทั้งหมดแต่งขึ้นเพื่อฝึกใช้คำศัพท์ ไม่ใช่ประโยคที่ยืนยันว่ามาจากตำรา
หมวดหมู่ถูกปรับให้เป็นภาษาอังกฤษและข้ามบทเรียนได้
หากแก้ไขข้อมูล ให้รักษา id เดิมเพื่อใช้ไฟล์ progress เก่าได้ และเพิ่ม id ที่ไม่ซ้ำสำหรับรายการใหม่
