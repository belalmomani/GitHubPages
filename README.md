# موقع الشركة على GitHub Pages — دليل الاستخدام

الحزمة فيها مجلدان:
- **`GitHubPages/`** ← هذا هو الموقع الجاهز، وهو الذي يُرفع إلى مستودعك.
- **`generator/`** ← مولّد الموقع (لا يُرفع). تستعمله لتعديل النصوص أو إضافة تطبيق جديد.

## 1) رفع الموقع
```
git clone https://github.com/belalmomani/GitHubPages.git
cd GitHubPages
# انسخ محتويات مجلد GitHubPages من هذه الحزمة إلى هذا المجلد (فوق الموجود)
git add .
git commit -m "Add company website and Splivo pages"
git push
```
ثم في GitHub: **Settings ← Pages ← Source: Deploy from a branch ← Branch: main ← Folder: / (root) ← Save**.
بعد دقيقة أو دقيقتين يعمل الموقع على: `https://belalmomani.github.io/GitHubPages/`

> **إن كان المستودع يحوي صفحات تطبيقات أخرى:** لا تنسخ فوق ملفاتك دون نسخ احتياطي. ملفات الجذر التي قد تتعارض: `index.html` و`sitemap.xml` و`robots.txt` و`404.html`. مجلد التطبيق نفسه (`splivo/`) مستقل تماماً، والأصول المشتركة في `shared/`.

## 2) الروابط (استعملها في المتجر)
| الصفحة | الرابط |
|---|---|
| الرئيسية | https://belalmomani.github.io/GitHubPages/ |
| صفحة Splivo | https://belalmomani.github.io/GitHubPages/splivo/ |
| **سياسة الخصوصية** (لـ Google Play) | https://belalmomani.github.io/GitHubPages/splivo/privacy/ |
| **حذف التطبيق والبيانات** | https://belalmomani.github.io/GitHubPages/splivo/delete/ |
| خصوصية الموقع | https://belalmomani.github.io/GitHubPages/privacy/ |
| خريطة الموقع | https://belalmomani.github.io/GitHubPages/sitemap.xml |

## 3) إضافة الموقع إلى Google (Search Console)
لا أستطيع إرسال الموقع نيابة عنك لأن ذلك يتطلب حسابك. الخطوات:
1. افتح https://search.google.com/search-console وسجّل الدخول بحساب Google.
2. **Add property ← URL prefix** وأدخل: `https://belalmomani.github.io/GitHubPages/`
3. للتحقق من الملكية (اختر واحدة):
   - **وسم HTML:** انسخ قيمة `content` من الوسم الذي تعطيك Google إياه، وضعها في `generator/config.json` في الحقل `google_site_verification`، ثم شغّل `python build_site.py` وارفع، ثم اضغط Verify.
   - **أو ملف HTML:** نزّل الملف `googleXXXX.html` وضعه داخل مجلد `GitHubPages/` (في الجذر) وارفعه ثم Verify.
4. من القائمة **Sitemaps** أضف: `sitemap.xml` ثم Submit.
5. من **URL Inspection** الصق رابط الرئيسية ورابط `/splivo/` واضغط **Request indexing**.
الفهرسة تستغرق من أيام إلى أسابيع، ولا يمكن لأحد ضمان ترتيب معيّن.

**ملاحظة تقنية:** الملف `robots.txt` الموجود في مستودع مشروع (`/GitHubPages/`) لا تقرؤه محركات البحث، فهي تقرأ `robots.txt` من جذر النطاق فقط. وهذا لا يضرّ لأن خريطة الموقع تُرسل صراحةً من Search Console. إن أردت تحكماً كاملاً: سمِّ المستودع `belalmomani.github.io` فيخدم من جذر النطاق (وتتغير الروابط إلى بلا `/GitHubPages/`، فعدّل `base_url` في الإعدادات).

## 4) تعديل الموقع أو إضافة تطبيق
المتطلبات: Python 3 مع `pip install pillow numpy scipy`.
- **تعديل اسم الشركة/البريد/الهاتف:** عدّل `generator/config.json` (قسم `company`) ثم:
  `python make_logo_assets.py` (يحدّث صورة المشاركة) ثم `python build_site.py` ثم `python check_site.py`.
- **إضافة تطبيق:** أضف كائناً جديداً في `apps` داخل `config.json` (انسخ بنية Splivo)، وضع أيقونته وصورته الترويجية في `generator/source/`، ثم شغّل `build_site.py` و`check_site.py`. يُنشأ تلقائياً مجلد `/<id>/` مع صفحة التطبيق وسياسة الخصوصية وصفحة الحذف، ويُضاف التطبيق إلى الصفحة الرئيسية وخريطة الموقع.
- **عند نشر التطبيق على Google Play:** غيّر `status` إلى `"live"` وضع رابط المتجر في `play_url`.
- **عند إضافة إعلانات في التطبيق:** غيّر `ads` إلى `true` فتتحول سياسة الخصوصية وصفحة الحذف إلى نسخة الإعلانات. **يجب أن تطابق السياسة المنشورة النسخة الموجودة فعلاً على المتجر.**
- **معاينة محلية:** من داخل مجلد `GitHubPages` شغّل `python -m http.server 8000` وافتح http://localhost:8000/

## 5) ما افترضتُه وعليك مراجعته
- **اسم العلامة:** لم تذكر اسم شركة، فاستعملتُ «Bilal Almomani / بلال المومني» (من بريدك). غيّره من `config.json`.
- **رقم الهاتف** ظاهر علناً في الصفحة الرئيسية والتذييل كما أرسلته (`00962446414047`). أزِله من `config.json` إن لم ترد نشره.
- **صفحة «عن الشركة»** نصها عام ولا يذكر سنة تأسيس أو أرقاماً. عدّله بما تريد.
- **الشعار:** كان بخلفية بيضاء، فاستخرجتُ منه نسخة شفافة تصلح للوضع الداكن. الأصل محفوظ في `generator/source/`.
- **سياسة خصوصية Splivo** مكتوبة لنسخة **بلا إعلانات**. ليست استشارة قانونية.
