# Candle Shop Odoo Module

مشروع Odoo مخصص لإدارة إنتاج الشموع والمواد الخام.

## نظرة عامة
- اسم المشروع: Candle Shop
- نسخة Odoo: 17.0
- الوحدة المخصصة موجودة في `addons/candle_shop`
- تعتمد الوحدة على `base` و `sale`

## المحتوى
- `addons/candle_shop/__manifest__.py` - تعريف الوحدة
- `addons/candle_shop/models/` - نماذج البيانات والسلوك
- `addons/candle_shop/views/candle_views.xml` - واجهات المستخدم
- `addons/candle_shop/report/candle_cost_report.xml` - تقرير تكلفة الشموع
- `addons/candle_shop/security/ir.model.access.csv` - صلاحيات الوصول
- `docker-compose.yml` - إعداد بيئة التشغيل باستخدام Postgres و Odoo
- `config/odoo.conf` - إعدادات Odoo

## كيفية التشغيل
1. تأكد أن Docker و Docker Compose مثبتان.
2. افتح الطرفية في مجلد المشروع:
   ```powershell
   cd "موقع الملف على جهازك"
   docker compose up -d
   ```
3. افتح المتصفح على `http://localhost:8070`
