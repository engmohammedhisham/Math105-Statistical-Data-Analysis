# تشغيل Math 105 Integrated Dashboard — دليل سريع

## 1) افتح PowerShell داخل فولدر المشروع الرئيسي

تأكد أن هذا الفولدر يحتوي على `requirements.txt` و`data` و`scripts` و`dashboard`.

## 2) أنشئ البيئة الافتراضية (مرة واحدة)

```powershell
py -3.13 -m venv .venv
```

## 3) فعّل البيئة الافتراضية

```powershell
.\.venv\Scripts\Activate.ps1
```

إذا منع PowerShell التفعيل بسبب Execution Policy، نفّذ هذا الأمر في نفس النافذة ثم أعد التفعيل:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

## 4) ثبّت المكتبات

```powershell
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

## 5) أعد بناء النتائج والداشبورد

```powershell
py scripts/run_project.py
```

هذا الأمر يعيد التحليلات الإحصائية، وفحوص الجودة، والانحدار، واختيار نموذج ML باستخدام Nested Cross-Validation، ثم يبني الداشبورد الموحدة.

## 6) شغّل الداشبورد وواجهة التنبؤ المحلية

```powershell
py scripts/dashboard_server.py
```

افتح:

- Dashboard: http://127.0.0.1:8000/dashboard/
- Model health: http://127.0.0.1:8000/api/health

اترك نافذة PowerShell مفتوحة أثناء استخدام الداشبورد. للإيقاف اضغط `Ctrl + C`.

## ما الذي يوجد داخل الداشبورد؟

- Project overview وسؤال البحث ومسؤوليات أعضاء الفريق.
- Overview ومؤشرات تتغير مع الفلاتر.
- Descriptive Analytics ورسوم amCharts 5.
- الاختبارات الأساسية واختبارات الحساسية وتصحيح Holm.
- Regression coefficients وHC3 confidence intervals والتشخيصات وVIF.
- مقارنة نماذج ML بتقييم Nested 5-fold / 3-fold.
- ثبات اختيار النموذج، أخطاء التنبؤ خارج العينة، وPermutation Importance.
- Prediction Lab متصل بالنموذج الفعلي المحفوظ في Python.
- Data Quality، المنهجية، قاموس المتغيرات، والمراجع.
- Data Explorer لكل السجلات مع البحث وعرض تفاصيل السجل وتصدير CSV.
- Print / Save PDF من داخل الصفحة.

## تنبيه علمي

البيانات تضم 395 سجلًا من مدرستين برتغاليتين في 2005–2006. نتائج الدراسة ارتباطية وليست سببية. نتائج ML استكشافية ولا توجد مجموعة تحقق خارجية مستقلة؛ لذلك لا تستخدم التنبؤات لاتخاذ قرارات بشأن طلاب حقيقيين.
