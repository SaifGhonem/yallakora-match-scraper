Yallakora Match Scraper

نبذة
مشروع Python Web Scraping لاستخراج مواعيد مباريات كرة القدم من صفحة Match Center
المستخدم يدخل تاريخ
البرنامج يرجع ملف CSV منظم بكل مباريات اليوم

المدخل
تاريخ بصيغة MM/DD/YYYY

المخرجات
ملف CSV يحتوي على
نوع البطولة
قناة البث
الفريق الاول
الفريق الثاني
نتيجة المبارة
حالة المبارة
وقت المباراة

الأدوات
Python
requests
BeautifulSoup
csv
datetime

طريقة التشغيل
pip install -r requirements.txt
python main.py