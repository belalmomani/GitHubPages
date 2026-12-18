# GameBlueprint — تحديث 1.9.44 (فوق 1.9.43)

انسخ محتوى المجلد `GameBlueprint-main` فوق مشروعك بنفس المسارات، ثم commit وpush. لا يحذف شيئاً.

## ما فيه
- صفحة البداية في قالب SUPER JORDAN (21 بطاقة): شاشة البداية، اختيار المرحلة، مخطط المراحل، الخريطة، الإعدادات، الاعتمادات، تأكيد الخروج، وأزرار ابدأ اللعبة/متابعة/المراحل/مخطط المراحل/الخريطة/الإعدادات/الاعتمادات/خروج، ومخطط التنقل.
- إصلاح اختبار `GbOpsTest` الذي يفشل (مراحل هروب الشاحنة صارت 10)؛ يغني عن حزمة testfix.
- لم أُضف شيئاً من وثيقة شخصيات SUPER JORDAN.

## الملفات (7)
build.gradle.kts · CHANGELOG.md · GbStartPageTemplate.kt (جديد) · GbSuperJordanTemplate.kt (سطران) · GbSuperJordanTemplateTest.kt (3 أسطر) · GbStartPageTemplateTest.kt (جديد) · GbOpsTest.kt (سطر ← 5 أسطر)

لم تُشغَّل الاختبارات هنا؛ ابنِ عبر GitHub Actions.
