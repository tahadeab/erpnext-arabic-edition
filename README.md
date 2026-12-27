# ERPNext Arabic Edition — Arabic Localization Kit 🇾🇪🇸🇦

[![CI](https://github.com/tahadeab/erpnext-arabic-edition/actions/workflows/ci.yml/badge.svg)](https://github.com/tahadeab/erpnext-arabic-edition/actions/workflows/ci.yml)

> ⏱️ **في 30 ثانية:** حزمة تعريب جاهزة لـ ERPNext — واجهة عربية بنسبة 99.99% (10,426 من 10,427 سلسلة، يتحقق منها سكربت وCI)، تقويم هجري (أم القرى)، بوابات Moyasar/Tap، ومثبّت Windows. التثبيت عبر [Releases](https://github.com/tahadeab/erpnext-arabic-edition/releases/latest) أو اتباع [`ARABIC_EDITION.md`](ARABIC_EDITION.md).

**تعريب شبه كامل لواجهة ERPNext (99.99% — 10,426 من 10,427 سلسلة) + التقويم الهجري (أم القرى) + بوابات الدفع العربية (Moyasar / Tap) + مثبّت Windows + تحديث تلقائي من المشروع الأصلي.**

> هذا المستودع هو **حزمة تعديلات (overlay kit)** مستقلة مستخرجة من الفورك السابق `tahadeab/erpnext_Arabic` (فرع من [frappe/erpnext](https://github.com/frappe/erpnext))، بحيث تبقى كل المساهمات العربية موثّقة وقابلة للتطبيق فوق أحدث نسخة من ERPNext بدون الحاجة للفورك ضخم الحجم.

| | |
|---|---|
| **المطوّر** | Taha Dhiab — [@tahadeab-ai](https://github.com/tahadeab-ai) |
| **الرخصة** | GNU GPL v3 (مطابقة لرخصة ERPNext الأصلية — انظر [LICENSE](LICENSE)) |
| **المشروع الأصلي** | [frappe/erpnext](https://github.com/frappe/erpnext) — حقوق النشر محفوظة لـ Frappe Technologies Pvt. Ltd. |
| **تاريخ التعريب** | أغسطس 2026 |
| **الإصدار** | v1.0.0 — [Releases](../../releases) |

---

## ✨ ما الذي تضيفه هذه الحزمة؟

### 1) تعريب واجهة ERPNext إلى 99.99%
ملف الترجمة `erpnext/locale/ar.po` يغطي **10,426 من 10,427 سلسلة** (كانت النسبة ~77% في النسخة الأصلية) ويشمل:
- الحسابات، المبيعات والمشتريات، المخزون، الموارد البشرية، التصنيع والجودة، الإشعارات وإعدادات النظام.
- صيغ الجمع العربية الست في ترويسة ملف الترجمة.
- التفاصيل الكاملة في [ARABIC_EDITION.md](ARABIC_EDITION.md).

**إثبات الرقم (قابل للتحقق محلياً وفي CI):**

```bash
python scripts/translation_stats.py
# total: 10427 | translated: 10426 | untranslated: 1 | fuzzy: 0
# coverage: 99.9904%
python scripts/translation_stats.py --min-coverage 99.9
```

> يتضمن CI خطوة `translation_stats.py --min-coverage 99.9`، وخطوة `msgfmt --statistics`، فلا يمكن أن تنخفض التغطية عن 99.9% دون فشل البناء.

### 2) التقويم الهجري (أم القرى) داخل النظام
- عرض تلقائي للتاريخ الهجري بجانب الميلادي في **10 نماذج** (فواتير البيع/الشراء، أوامر البيع/الشراء، إشعارات التسليم، عروض الأسعار، حركات المخزون، سندات القبض، القيود، طلبات الإجازة).
- وحدات API للتحويل بين التقويمين (`api_gregorian_to_hijri` / `api_hijri_to_gregorian`).
- الملفات: `erpnext/arabic_utils/hijri.py`، `erpnext/arabic_utils/setup_hijri_fields.py`، `erpnext/public/js/hijri_date_display.js`.
- الدليل: [arabic_features/HIJRI_CALENDAR_AR.md](arabic_features/HIJRI_CALENDAR_AR.md).

### 3) إطار بوابات الدفع العربية
- **ميسر (Moyasar)** السعودية: mada، Apple Pay، STC Pay، SADAD.
- **تاب (Tap Payments)**: KNET، mada، بطاقات الخليج.
- يدعم 8 عملات عربية (SAR, AED, KWD, BHD, QAR, OMR, EGP, JOD).
- الملفات: `erpnext/arabic_utils/payment_gateways/`.
- الدليل: [arabic_features/ARABIC_PAYMENT_GATEWAYS_AR.md](arabic_features/ARABIC_PAYMENT_GATEWAYS_AR.md).

### 4) مثبّت Windows و Docker
- مثبّت NSIS (`installer/erpnext_arabic.nsi`) وسكربتات تثبيت PowerShell/Batch + Dockerfile + compose.yml.
- الدليل العربي: [installer/README_INSTALL_AR.md](installer/README_INSTALL_AR.md).
- ملف `ERPNext_Arabic_Edition_Setup.exe` متاح في صفحة [Releases](../../releases).

### 5) مزامنة تلقائية مع ERPNext الأصلي
- سكربت `scripts/sync_from_upstream.sh` لدمج تحديثات upstream محلياً مع الحفاظ على الترجمات العربية.
- مثال GitHub Actions يومي: `automation/sync_and_translate.workflow.yml` (للفورك الكامل — انسخه إلى `.github/workflows/` وأضف السر `GH_SYNC_TOKEN`).
- الدليل: [arabic_features/AUTO_UPDATE_AR.md](arabic_features/AUTO_UPDATE_AR.md).

---

## 🗂️ بنية المستودع

```
erpnext-arabic-edition/
├── erpnext/                        # الملفات التي تُنسخ فوق تطبيق ERPNext
│   ├── arabic_utils/               # التقويم الهجري + بوابات الدفع + API
│   ├── locale/ar.po                # الترجمة العربية (99.99%)
│   └── public/js/hijri_date_display.js
├── patches/
│   ├── erpnext-hooks.patch         # تسجيل سكربت الهجري + validate لفاتورة البيع
│   └── pyproject.patch             # إضافة hijridate~=2.3.0
├── scripts/
│   ├── apply_overlay.sh            # تطبيق الحزمة على نسخة ERPNext موجودة
│   └── sync_from_upstream.sh       # مزامنة مع frappe/erpnext
├── automation/
│   └── sync_and_translate.workflow.yml
├── installer/                      # مثبّت Windows + Docker
├── arabic_features/                # الأدلة العربية للميزات
├── ARABIC_EDITION.md               # التوثيق التفصيلي للنسخة العربية
└── LICENSE                         # GPL v3
```

---

## 🚀 التطبيق على نسخة ERPNext موجودة

> يتطلب بيئة `frappe-bench` فيها تطبيق `erpnext` (فرع `develop`، متوافق مع ERPNext v15/v16).

```bash
git clone https://github.com/tahadeab/erpnext-arabic-edition.git
cd erpnext-arabic-edition
./scripts/apply_overlay.sh ~/frappe-bench/apps/erpnext

# ثم داخل مجلد frappe-bench:
bench setup requirements
bench --site <your-site> migrate
bench --site <your-site> execute erpnext.arabic_utils.setup_hijri_fields.setup
bench build --app erpnext
```

ثم من **User Settings** اختر اللغة **Arabic (العربية)**.

> **ملاحظة:** إذا تغيّرت أرقام الأسطر في `hooks.py`/`pyproject.toml` في إصدارات ERPNext الأحدث ولم يُطبَّق الباتش تلقائياً، أضف التعديلين يدوياً — فهما بسيطان وموثقان في [ARABIC_EDITION.md](ARABIC_EDITION.md).

---

## ⚖️ الترخيص والإسناد (GPL v3)

هذه الحزمة عمل مشتق من [frappe/erpnext](https://github.com/frappe/erpnext) وموزّعة تحت **GNU General Public License v3**، مع الإبقاء على إشعارات حقوق النشر الأصلية لـ Frappe Technologies Pvt. Ltd. راجع [LICENSE](LICENSE) و[ARABIC_EDITION.md](ARABIC_EDITION.md) للتفاصيل.

## 🔗 روابط

- **حسابي الأساسي (AI Engineering):** [github.com/tahadeab-ai](https://github.com/tahadeab-ai)
- **Hugging Face:** [huggingface.co/tahadhiab](https://huggingface.co/tahadhiab)
- **البريد:** tahadeab60@gmail.com
