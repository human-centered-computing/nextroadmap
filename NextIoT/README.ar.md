# NextIoT

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md)

**الحالة: التخطيط وهيكل المستودع فقط، دون ادعاء تنفيذ أو نشر أو نتائج بحث أو شراء. جامعة حران هي الطيار الأول المقترح بعد الموافقة المؤسسية والأخلاقية؛ البدء ببيانات محاكاة ثم مشاركة المزارعين طوعاً.**

## الهدف
بنية قابلة لإعادة الاستخدام للأجهزة والبوابات والمستشعرات في الجامعة والمزرعة والبيئات الذكية.

## الأقسام والنطاق
سجل الأجهزة والبوابات والقياسات الزمنية والاتصال والمعايرة والوحدات وجودة البيانات وبيانات الكاميرات الوصفية والقواعد المعتمدة والأوامر الآمنة.

## أسئلة النقاش والبحث
- كيف تقلل البروتوكولات المفتوحة الاعتماد على الموردين وتدعم الاتصال الريفي المتقطع؟
- كيف نميز التغير الحقيقي عن انحراف القياس والعطل والبيانات الناقصة أو المكررة؟
- كيف نجمع بين أقفال السلامة والموافقة البشرية والتدقيق والعمل دون اتصال؟

## الحدود والمسؤوليات
يمتلك NextIoT هوية الأجهزة والقياسات الخام؛ ويتولى NextIntegration المحولات الخارجية وNextMonitor صحة الخدمات وNextData فهرس البيانات المصرح بها. تفسر الوحدات المتخصصة القياسات ويتولى NextVision تحليل الصور. لا أوامر مادية غير مقيدة من الذكاء الاصطناعي.

## المرحلة الأولى المقترحة
جهازان محاكيان لحساب جامعة ومزرعة منفصلين مع الحرارة ورطوبة التربة والعاكس والانقطاع، وعرض الجودة وتنبيه محاكى عبر NextNotify، دون أوامر مادية.

## التقييم ومعايير القبول المقترحة
مقترح: رفض كل وصول غير مصرح به بين المستأجرين والوحدات الخاطئة؛ اكتشاف 100% من الانقطاعات المحاكاة، وإعادة بث 30 دقيقة دون معرفات مكررة؛ قياس زمن الاستجابة واكتمال البيانات والصيانة ومدة المهمة مقارنة بالسجل اليدوي.

## اعتماديات التصميم وليست تكاملاً تشغيلياً
[NextIntegration](https://github.com/human-centered-computing/nextintegration) · [NextData](https://github.com/human-centered-computing/nextdata) · [NextRole](https://github.com/human-centered-computing/nextrole) · [NextConfig](https://github.com/human-centered-computing/nextconfig) · [NextFlow](https://github.com/human-centered-computing/nextflow) · [NextNotify](https://github.com/human-centered-computing/nextnotify) · [NextMonitor](https://github.com/human-centered-computing/nextmonitor) · [NextLog](https://github.com/human-centered-computing/nextlog)

**الوحدات المستفيدة المتوقعة:** [NextEnergy](https://github.com/human-centered-computing/nextenergy) · [NextVision](https://github.com/human-centered-computing/nextvision) · [NextWater](https://github.com/human-centered-computing/nextwater) · [NextAgro](https://github.com/human-centered-computing/nextagro) · [NextGeo](https://github.com/human-centered-computing/nextgeo)

## الأعمال والمصادر ذات الصلة
- مستودع المنتج المستقل: [NextIoT](https://github.com/human-centered-computing/nextiot)
- التحليل المرجعي: [NIOT-A01](https://github.com/human-centered-computing/nextroadmap/blob/main/NextIoT/ANALYSIS.md)
- نقاش البحث: [NextAgora / NextIoT](https://github.com/human-centered-computing/nextagora/tree/main/discussions/next-iot)
- مواصفات إطار العمل: [NextIoT](https://github.com/human-centered-computing/nextlife-framework/tree/main/NextIoT)

تصبح روابط main المرجعية متاحة بعد مراجعة ودمج طلبات سحب التوثيق المنسقة.

**المصادر (تحقق 2026-12-06؛ مرشحة وليست إصدارات معتمدة):**
- [OASIS MQTT 5.0](https://www.oasis-open.org/standard/mqtt-v5-0-os/)
- [Eclipse Mosquitto](https://mosquitto.org/)
- [OGC SensorThings API](https://www.ogc.org/standards/sensorthings/)

يجب تحديد المسؤول البشري والمراجع المستقل قبل التنفيذ. أعد بمساعدة الذكاء الاصطناعي؛ الأسئلة والأهداف مقترحات وليست نتائج.

ترخيص البرمجيات الافتراضي HCC: AGPL-3.0. قد تتطلب النماذج والبيانات والأصول المستوردة تراخيص وأذونات منفصلة. لم تنسخ برمجيات أو بيانات الغير.
