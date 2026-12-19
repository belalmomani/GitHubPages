package com.gameblueprint.app.game

/**
 * صفحة البداية عند فتح اللعبة لقالب «SUPER JORDAN»: القائمة الرئيسية وشاشاتها وأزرارها (ابدأ اللعبة، متابعة، المراحل، مخطط المراحل،
 * الخريطة، الإعدادات، الاعتمادات، خروج) ومخطط التنقل. لا يُكرَّر الموجود: شاشات قالب السرقات وخريطة الشاحنة تبقى كما هي.
 * الشاشات في قسم «ui» لأن مُصدِّر Godot يحوّله إلى مشاهد Control، والأزرار والتنقل تصميم فقط بلا مشاهد فارغة.
 * كل العناصر تُبنى داخل Godot بلا أصل خارجي، عدا موسيقى القائمة وصوت الأزرار فنواقص تُطلب من GPT (مجانية فقط).
 */
object GbStartPageTemplate {
    private fun b(cat: String, ar: String, en: String, dAr: String, dEn: String, specs: String, notes: String) =
        GbPresetItem(cat, ar, en, dAr, dEn, "", "", GbStatuses.NOT_SEARCHED, specs, notes, GbSourceKind.BUILTIN)

    private fun x(cat: String, ar: String, en: String, dAr: String, dEn: String, specs: String, notes: String) =
        GbPresetItem(cat, ar, en, dAr, dEn, "", "", GbStatuses.NOT_SEARCHED, specs, notes, GbSourceKind.EXTERNAL)

    /** الأقسام الجاهزة في الكتالوج التي تحتاجها صفحة البداية، تُضاف إلى أقسام القالب. */
    val categoryKeys = listOf("ui", "ui_button", "navigation", "audio")

    val presets: List<GbPresetItem> = listOf(
        b("ui", "شاشة البداية (القائمة الرئيسية)", "Main Menu Screen (Start Page)",
            "أول شاشة تظهر عند فتح اللعبة: عنوان SUPER JORDAN وشعارها، وأزرار ابدأ اللعبة ومتابعة والمراحل ومخطط المراحل والخريطة والإعدادات والاعتمادات وخروج، فوق خلفية سينمائية.",
            "The first screen when the game opens: the SUPER JORDAN title and logo, with Start Game, Continue, Levels, Level Planner, Map, Settings, Credits and Exit buttons over a cinematic background.",
            "مشهد Control · هاتف أفقي · عربي وإنجليزي RTL/LTR · الخلفية من حزمة المدينة الموجودة في القالب", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("ui", "شاشة اختيار المرحلة", "Level Select Screen",
            "تعرض المراحل كبطاقات: المفتوحة والمقفلة وأفضل نتيجة، وتفتح المرحلة المختارة.",
            "Shows the stages as cards: unlocked and locked, best result, and opens the chosen stage.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("ui", "شاشة مخطط المراحل", "Level Planner Screen",
            "تعرض مخطط تسلسل المراحل: ترتيبها وهدف كل مرحلة وكيف ترتبط ببعضها، للعرض قبل الدخول إليها.",
            "Shows the stage plan: the order of the stages, each stage's goal and how they connect, for viewing before entering them.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN. المعنى مفترض (عرض تسلسل المراحل وأهدافها): عدّل الوصف إن كنت تقصد شيئاً آخر."),
        b("ui", "شاشة الخريطة", "Map Screen",
            "خريطة المهمات: أماكن المراحل المفتوحة والمقفلة ونقطة البداية. هنا الشاشة وزر الدخول إليها فقط؛ تفاصيل رسم الخريطة (مناطق وطرق ونقاط) تُضاف من قسم الخريطة عند الحاجة.",
            "Mission map: where the unlocked and locked stages are and the starting point. This is the screen and its entry button only; map drawing details (regions, roads, points) are added from the map section when needed.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("ui", "شاشة الإعدادات", "Settings Screen",
            "اللغة (عربي أو إنجليزي)، والصوت، وجودة الرسوميات، والتحكم. تُحفظ محلياً وتبقى بعد إغلاق اللعبة.",
            "Language (Arabic or English), sound, graphics quality and controls. Saved locally and kept after the game is closed.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("ui", "شاشة الاعتمادات", "Credits Screen",
            "تعرض أسماء صانعي الأصول التي ترخيصها CC-BY وروابطها، إذ ذكر المصدر داخل اللعبة إلزامي. القائمة الجاهزة في الملف blueprint/CREDITS.md.",
            "Shows the creators of the CC-BY assets and their links, since credit inside the game is mandatory. The ready list is in blueprint/CREDITS.md.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("ui", "نافذة تأكيد الخروج", "Exit Confirmation Dialog",
            "نافذة صغيرة تسأل «هل تريد الخروج؟» بزري نعم ولا، لتجنب الإغلاق بالخطأ.",
            "A small dialog asking Do you want to exit? with Yes and No, to avoid closing by mistake.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("ui_button", "زر ابدأ اللعبة", "Start Game Button",
            "يبدأ لعبة جديدة من المرحلة الأولى. إن وُجد تقدم محفوظ يسأل أولاً هل تريد البدء من جديد.",
            "Starts a new game from the first stage. If saved progress exists, it first asks whether to start over.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("ui_button", "زر متابعة", "Continue Button",
            "يكمل من آخر نقطة محفوظة. يظهر فقط إذا وُجد حفظ محلي.",
            "Continues from the last saved point. Shown only when a local save exists.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("ui_button", "زر المراحل", "Levels Button",
            "يفتح شاشة اختيار المرحلة.",
            "Opens the Level Select screen.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("ui_button", "زر مخطط المراحل", "Level Planner Button",
            "يفتح شاشة مخطط المراحل.",
            "Opens the Level Planner screen.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("ui_button", "زر الخريطة", "Map Button",
            "يفتح شاشة الخريطة.",
            "Opens the Map screen.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("ui_button", "زر الإعدادات", "Settings Button",
            "يفتح شاشة الإعدادات.",
            "Opens the Settings screen.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("ui_button", "زر الاعتمادات", "Credits Button",
            "يفتح شاشة الاعتمادات.",
            "Opens the Credits screen.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("ui_button", "زر خروج", "Exit Button",
            "يفتح نافذة تأكيد الخروج، وعند التأكيد تُغلق اللعبة.",
            "Opens the exit confirmation dialog and closes the game once confirmed.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("navigation", "مخطط التنقل من صفحة البداية", "Start Page Navigation Flow",
            "ابدأ اللعبة أو متابعة تفتح المرحلة. المراحل تفتح اختيار المرحلة ثم المرحلة. مخطط المراحل للعرض ثم رجوع. الخريطة تفتح الخريطة ثم المرحلة. الإعدادات والاعتمادات ثم رجوع. خروج يؤكد ثم يغلق.",
            "Start Game or Continue opens the stage. Levels opens Level Select, then the stage. Level Planner is view only, then back. Map opens the map, then the stage. Settings and Credits, then back. Exit confirms, then closes.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("navigation", "زر الرجوع في Android", "Android Back Button",
            "في صفحة البداية يفتح تأكيد الخروج، وفي بقية الشاشات يرجع خطوة واحدة.",
            "On the start page it opens the exit confirmation; on every other screen it goes back one step.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("navigation", "الهاتف الأفقي واللغتان", "Landscape Phone and Two Languages",
            "أزرار بحجم يناسب اللمس، ونصوص عربية من اليمين إلى اليسار وإنجليزية من اليسار إلى اليمين، والتبديل من الإعدادات يُحفظ.",
            "Touch-sized buttons, Arabic text right to left and English left to right, with the language switch saved from Settings.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        b("navigation", "حفظ التقدم محلياً", "Local Progress Save",
            "حفظ آخر مرحلة والمراحل المفتوحة محلياً بلا إنترنت. يعتمد عليه زر متابعة وشاشة اختيار المرحلة.",
            "Saves the last stage and the unlocked stages locally with no internet. The Continue button and the Level Select screen depend on it.",
            "", "يُبنى داخل Godot ولا يحتاج أصلاً خارجياً ولا رابطاً ولا ترخيصاً. من خطة صفحة البداية لقالب SUPER JORDAN."),
        x("audio", "موسيقى صفحة البداية", "Start Page Music Loop",
            "حلقة موسيقية هادئة متوترة تناسب لعبة أكشن وتسلل، تتكرر بلا انقطاع ظاهر.",
            "A calm, tense music loop that suits an action-stealth game and repeats without an audible seam.",
            "OGG أو WAV · حلقة متكررة", "لم يُبحث عنه بعد. ابحث عنه بعد اعتماد الواجهة، ومن المجاني فقط (CC0 أو CC-BY) مع تسجيل المصدر والترخيص."),
        x("audio", "صوت ضغط الأزرار", "Button Click Sound",
            "صوت قصير للضغط والتأكيد في القوائم.",
            "A short press and confirm sound for the menus.",
            "OGG أو WAV · أقل من ثانية", "لم يُبحث عنه بعد. ابحث عنه بعد اعتماد الواجهة، ومن المجاني فقط (CC0 أو CC-BY) مع تسجيل المصدر والترخيص.")
    )
}
