# -*- coding: utf-8 -*-
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_elsaeed_helpers import (
    BASE_DIR, DOMAIN, PHONE, WHATSAPP_LINK, EMAIL, BRAND_NAME,
    SVG_PHONE, SVG_WA, get_head, get_header, get_footer,
    generate_breadcrumbs_html, generate_local_business_schema, generate_faq_schema,
    get_customer_reviews_widget
)
from diagram_assets import (
    get_hydraulic_infographic_card,
    get_radar_network_infographic_card,
    get_rescue_flow_cards
)


def _cta_banner(heading: str, sub: str) -> str:
    return f"""    <section class="glass-pearl bg-gradient-to-br from-sky-50 to-white border border-sky-200 rounded-2xl p-6 sm:p-8 text-center mt-10">
      <h2 class="text-xl sm:text-2xl font-black text-slate-950 mb-2">{heading}</h2>
      <p class="text-sm sm:text-base text-slate-700 max-w-2xl mx-auto mb-6">{sub}</p>
      <div class="flex flex-wrap justify-center gap-3">
        <a href="tel:{PHONE}" class="btn-shimmer inline-flex items-center gap-2 px-6 py-3.5 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-sm sm:text-base shadow">
          {SVG_PHONE}
          <span>اتصل بالخط الساخن: <span dir="ltr">{PHONE}</span></span>
        </a>
        <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-2 px-6 py-3.5 rounded-xl bg-emerald-700 hover:bg-emerald-600 text-white font-black text-sm sm:text-base shadow">
          {SVG_WA}
          <span>أرسل اللوكيشن واتساب</span>
        </a>
      </div>
    </section>"""


def build_services_page():
    canonical = f"{DOMAIN}/services.html"
    head = get_head(
        title=f"خدمات ونش إنقاذ السعيد 24 ساعة في مصر | {BRAND_NAME}",
        description=f"اطلب خدمات ونش السعيد {PHONE}: سطحة هيدروليك للملاكي والسيارات الفارهة، إنقاذ الدائري والمحاور السريعة، انتشال الحوادث، ونقل المحافظات 24 ساعة.",
        canonical_url=canonical,
        keywords="خدمات ونش انقاذ, سطحة هيدروليك, ونش سيارات فارهة, نقل سيارات بين المحافظات"
    )
    breadcrumbs = generate_breadcrumbs_html([("الرئيسية", "/"), ("الخدمات", None)])
    header = get_header(active_page="services")
    footer = get_footer()
    local_schema = generate_local_business_schema("خدمات ونش إنقاذ السعيد", canonical)

    faqs = [
        ("ما الفرق بين السطحة الهيدروليك والونش التقليدي للسيارات المنخفضة؟", "السطحة الهيدروليك تنخفض بالكامل لتلامس الأسفلت بزاوية آمنة تمنع احتكاك المصد الأمامي أو البطارية السفلية، أما سحب الإطارات المعلقة فيناسب السيارات القياسية في الأماكن شديدة الضيق."),
        ("هل تؤمّنون السيارة أثناء النقل لمحافظات بعيدة؟", "نعم، نربط العجلات الأربع بأربطة قماشية معتمدة دون ملامسة الشاسيه مع التحقق من نقطة الإغلاق الهيدروليكي طوال الرحلة."),
        ("هل تقدمون إنقاذاً ميدانياً لأعطال البطارية أو الإطارات قبل السحب؟", f"نعم، قبل تحميل المركبة يفحص الكابتن إمكانية شحن البطارية أو تركيب الاستبن أو توجيهك فوراً عبر {PHONE}."),
    ]
    faq_schema = generate_faq_schema(faqs)

    cards = [
        ("سحب الملاكي والسيدان داخل المدن", "أوناش مدمجة وسريعة للمرور من الشوارع الجانبية في وسط البلد والمعادي ومدينة نصر والدقي وتوصيل السيارة للتوكيل.", "/assets/images/cards/winch-luxury-car-flatbed.webp", "/blog/winch-enqaz-cairo.html"),
        ("سطحة نزول كامل للسيارات الفارهة والكهرباء", "تحميل لطيف تماماً بزاوية 11 درجة يمنع تلامس المصدات والدفاشير لسيارات الصالون الفاخرة والـ EV الهجينة.", "/assets/images/cards/winch-night-supercar.webp", "/blog/winch-tagamoa-new-cairo.html"),
        ("إنقاذ الدائري والمحاور الصحراوية", "استجابة مسلحة بوسائل التحذير الفسفورية على الدائري ومحور 26 يوليو وطريقي السويس والإسكندرية الصحراوي.", "/assets/images/cards/winch-highway-patrol.webp", "/blog/winch-daeri-cairo.html"),
        ("انتشال الحوادث والانحراف عن الأسفلت", "تجهيزات وينش سحب خلفي عالي العزم لانتشال المركبات العالقة في الرمال أو البدرومات ومحيط الحوادث بأقل احتكاك.", "/assets/images/cards/winch-red-truck-heavy.webp", "/blog/winch-mokattam.html"),
        ("النقل بين المحافظات والرحلات الطويلة", "نقل منتظم ومؤمن من القاهرة والجيزة نحو الإسكندرية والمنصورة وطنطا والسويس والصعيد بخصومات تصل إلى 20%.", "/assets/images/cards/winch-porsche-highway.webp", "/pricing.html"),
        ("نقل السيارات التجارية والدفع الرباعي 4x4", "أسطول يتحمل أوزان الجيوب الثقيلة والفانات ومعدات المواقع الخفيفة مع أحزمة تثبيت إضافية للمحور الخلفي.", "/assets/images/cards/s4.webp", "/coverage.html"),
    ]
    cards_html = "\n".join(
        f"""        <article class="glass-pearl rounded-2xl overflow-hidden flex flex-col justify-between group">
          <div>
            <div class="overflow-hidden bg-slate-100">
              <img src="{img}" alt="{t}" width="420" height="262" loading="lazy" class="w-full aspect-[16/10] object-cover group-hover:scale-105 transition duration-300">
            </div>
            <div class="p-6">
              <h3 class="text-lg font-extrabold text-slate-950 group-hover:text-sky-700 transition mb-2">{t}</h3>
              <p class="text-sm text-slate-700 leading-relaxed">{d}</p>
            </div>
          </div>
          <div class="px-6 pb-5 pt-3 border-t border-slate-100 flex items-center justify-between">
            <a href="{lnk}" class="text-sm font-extrabold text-sky-700 hover:text-sky-900 transition">التفاصيل والتغطية ←</a>
            <a href="tel:{PHONE}" class="text-xs font-black bg-amber-400 hover:bg-amber-300 text-slate-950 px-3 py-1.5 rounded-lg transition">اتصل الآن</a>
          </div>
        </article>"""
        for t, d, img, lnk in cards
    )

    faq_html = "\n".join(
        f"""        <details class="group bg-white border border-slate-200 rounded-2xl p-5 shadow-sm">
          <summary class="font-extrabold text-slate-950 cursor-pointer list-none flex items-center justify-between"><span>{q}</span><span class="text-sky-700 text-xl font-black transition-transform group-open:rotate-45 inline-block" aria-hidden="true">+</span></summary>
          <p class="mt-3 pt-3 border-t border-slate-100 text-sm text-slate-700 leading-relaxed">{a}</p>
        </details>"""
        for q, a in faqs
    )

    html = f"""{head}
{local_schema}
{faq_schema}
</head>
<body class="bg-slate-50 text-slate-900 antialiased">
{header}
{breadcrumbs}

  <main id="main-content" class="max-w-7xl mx-auto px-4 py-10">
    <div class="max-w-3xl mx-auto text-center mb-10">
      <span class="inline-block px-3 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-800 text-xs font-extrabold mb-3">حلول إنقاذ هيدروليكية متخصصة</span>
      <h1 class="text-3xl sm:text-4xl font-black text-slate-950 mb-4">خدمات ونش إنقاذ وسحب سيارات السعيد في مصر 24 ساعة</h1>
      <p class="text-base text-slate-700 leading-relaxed">
        يقدم أسطول <strong>{BRAND_NAME}</strong> منظومة إنقاذ ونقل سيارات متكاملة تغطي كافة حالات الأعطال المفاجئة، الحوادث المرورية، والرحلات بين المحافظات على مدار 24 ساعة عبر <a href="tel:{PHONE}" class="text-sky-800 font-black" dir="ltr">{PHONE}</a>.
      </p>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-10">
      {cards_html}
    </div>

    <div class="mb-10">
      <h2 class="text-xl sm:text-2xl font-black text-slate-950 mb-4 text-center">مقارنة الأمان الهندسية: سطحة السعيد 11° مقابل السحب التقليدي</h2>
      {get_hydraulic_infographic_card()}
    </div>

    <section class="glass-pearl rounded-2xl p-6 sm:p-8 mb-10">
      <h2 class="text-2xl font-black text-slate-950 mb-4">مقارنة تقنيات السحب والرفع في أسطول السعيد</h2>
      <p class="text-sm text-slate-700 mb-5">نختار نوع الونش فور مكالمتك بناءً على ارتفاع شاسيه سيارتك، حالة ناقل الحركة الأوتوماتيك، ومكان التوقف الفعلي:</p>
      <div class="overflow-x-auto">
        <table class="w-full text-sm text-right border-collapse">
          <thead>
            <tr class="bg-sky-800 text-white">
              <th class="p-3.5 rounded-tr-xl font-extrabold">نوع المعدة</th>
              <th class="p-3.5 font-extrabold">السيارات المناسبة</th>
              <th class="p-3.5 rounded-tl-xl font-extrabold">ميزة الأمان الأساسية</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-200">
            <tr>
              <td class="p-3.5 font-bold text-slate-950">سطحة هيدروليك كاملة (Flatbed)</td>
              <td class="p-3.5 text-slate-700">الملاكي، الفارهة، الكهربائية EV، السيارات المنخفضة</td>
              <td class="p-3.5 text-slate-700">رفع الإطارات الأربعة كاملة بعيداً عن الطريق لحماية الفتيس والماتور</td>
            </tr>
            <tr class="bg-slate-50">
              <td class="p-3.5 font-bold text-slate-950">ونش استخراج ووايرات سحب</td>
              <td class="p-3.5 text-slate-700">سيارات الحوادث، المغمورة بالرمال، الأعطال في البدرومات</td>
              <td class="p-3.5 text-slate-700">بكرات توجيه متدرجة الشد لمنع انحراف أو خدش الشاسيه</td>
            </tr>
            <tr>
              <td class="p-3.5 font-bold text-slate-950">ونش نقل ثقيل ومحاور متعددة</td>
              <td class="p-3.5 text-slate-700">سيارات SUV الكبيرة، الفان التجاري، الميكروباص والمعدات</td>
              <td class="p-3.5 text-slate-700">شاسيه معزز بقدرة تحمل عالية وتوزيع متوازن للأحمال</td>
            </tr>
          </tbody>
        </table>
      </div>
    </section>

    <section class="grid grid-cols-1 md:grid-cols-2 gap-6 mb-10">
      <div class="glass-pearl rounded-2xl p-6">
        <h2 class="text-xl font-black text-slate-950 mb-3">شاهد توثيق أوناشنا بالفيديو</h2>
        <p class="text-sm text-slate-700 leading-relaxed mb-4">اطلع على فيديوهات حية لعمليات الرفع والإنقاذ الميداني على الطرق السريعة أو راجع <a href="/coverage.html" class="text-sky-700 font-bold underline">نقاط التمركز على الخريطة</a> و<a href="/pricing.html" class="text-sky-700 font-bold underline">دليل التسعير الواضح</a>.</p>
        <div class="flex flex-wrap gap-2">
          <a href="/videos/winch-elsaeed-towing-action.html" class="px-4 py-2 rounded-xl bg-sky-700 hover:bg-sky-600 text-white text-sm font-bold transition">مقطع الرفع الاحترافي</a>
          <a href="/videos/winch-elsaeed-highway-rescue.html" class="px-4 py-2 rounded-xl bg-slate-100 border border-slate-200 hover:border-sky-500 text-slate-900 text-sm font-bold transition">مقطع إنقاذ الطريق السريع</a>
        </div>
      </div>

      <div class="glass-pearl rounded-2xl p-6">
        <h2 class="text-xl font-black text-slate-950 mb-3">روابط سريعة حسب المنطقة والحالة</h2>
        <ul class="space-y-2 text-sm text-sky-700 font-bold">
          <li><a href="/blog/agrab-winch-qarib-meni.html" class="hover:underline">طلب أقرب ونش إنقاذ قريب مني الآن</a></li>
          <li><a href="/blog/winch-daeri-cairo.html" class="hover:underline">ونش إنقاذ الطريق الدائري ومحور 26 يوليو</a></li>
          <li><a href="/blog/winch-tagamoa-new-cairo.html" class="hover:underline">ونش التجمع الخامس والقاهرة الجديدة</a></li>
          <li><a href="/blog/winch-sheikh-zayed-6-october.html" class="hover:underline">ونش الشيخ زايد ومدينة 6 أكتوبر</a></li>
          <li><a href="/blog/ar5as-winch-enqaz-misr.html" class="hover:underline">أرخص ونش إنقاذ سيارات بأسعار شفافة</a></li>
        </ul>
      </div>
    </section>

    <section class="space-y-3 mb-8">
      <h2 class="text-2xl font-black text-slate-950 mb-4">أسئلة شائعة عن خدمات الإنقاذ</h2>
      {faq_html}
    </section>

    {get_customer_reviews_widget("السطحات وخدمات الإنقاذ بمصر", "محور 26 يوليو", "مركز الخدمة المعتمد", "15 دقيقة", seed=101)}

    {_cta_banner("سيارتك متوقفة الآن وتحتاج لسطحة هيدروليك مجهزة؟", f"غرفة طوارئ {BRAND_NAME} توجه لك أقرب ونش خلال 15 دقيقة في أي حي أو محور بمصر.")}
  </main>

{footer}"""
    with open(os.path.join(BASE_DIR, "services.html"), "w", encoding="utf-8") as f:
        f.write(html)


def build_coverage_page():
    canonical = f"{DOMAIN}/coverage.html"
    head = get_head(
        title=f"مناطق تغطية ونش إنقاذ السعيد بمصر | {BRAND_NAME}",
        description=f"تغطية 24 ساعة لأوناش السعيد {PHONE} في القاهرة الكبرى، الجيزة، التجمع، الشيخ زايد، أكتوبر، المعادي، الدائري، والساحل والمحافظات.",
        canonical_url=canonical,
        keywords="مناطق تغطية ونش انقاذ, ونش القاهرة, ونش الجيزة, ونش الدائري, ونش المحافظات"
    )
    breadcrumbs = generate_breadcrumbs_html([("الرئيسية", "/"), ("مناطق التغطية", None)])
    header = get_header(active_page="coverage")
    footer = get_footer()
    local_schema = generate_local_business_schema("مناطق تغطية ونش السعيد", canonical)

    areas = [
        ("الطريق الدائري ومحور 26 يوليو", "ارتكازات متواصلة عند نزلات المنيب والمعادي والسلام والمرج والمريوطية ومطلع 26 يوليو.", "/blog/winch-daeri-cairo.html", "/assets/images/cards/winch-highway-patrol.webp", "10 - 15 د"),
        ("التجمع الخامس والقاهرة الجديدة", "تغطية شارع التسعين الشمالي والجنوبي، اللوتس، الجامعة الأمريكية، النرجس والبنفسج.", "/blog/winch-tagamoa-new-cairo.html", "/assets/images/cards/winch-luxury-car-flatbed.webp", "12 - 18 د"),
        ("الشيخ زايد ومدينة 6 أكتوبر", "وحدات جاهزة عند وصلة دهشور، محور المركزي، طريق الواحات، مول العرب وحدائق أكتوبر.", "/blog/winch-sheikh-zayed-6-october.html", "/assets/images/cards/winch-porsche-towing.webp", "12 - 18 د"),
        ("مدينة نصر ومصر الجديدة والمطار", "تغطية عباس العقاد، مكرم عبيد، طريق النصر، صلاح سالم، شيراتون، والنزهة على مدار 24 ساعة.", "/blog/winch-nasr-city.html", "/assets/images/cards/winch-red-truck-patrol.webp", "10 - 15 د"),
        ("المعادي وأوتوستراد المعادي", "تغطية كورنيش النيل، دجلة، ثكنات المعادي، زهراء المعادي، والمدخل الجنوبي للأوتوستراد.", "/blog/winch-maadi.html", "/assets/images/cards/winch-night-pickup.webp", "12 - 16 د"),
        ("الجيزة والهرم وفيصل والدقي", "أوناش حاضرة في شوارع الهرم، فيصل، ميدان الرماية، المهندسين، العجوزة، والدقي.", "/blog/winch-giza-haram.html", "/assets/images/cards/winch-rescue-cairo-1.webp", "10 - 15 د"),
        ("وسط البلد والزمالك", "مناورة سلسة حول كوبري 6 أكتوبر و15 مايو وكورنيش ماسبيرو ورمسيس ومحيط التوكيلات.", "/blog/winch-downtown-cairo.html", "/assets/images/cards/winch-caravan-transport.webp", "12 - 16 د"),
        ("المقطم والهضبة الوسطى", "دعم سريع لمطالع الأباجية، شارع 9، الهضبة الوسطى، ونزلات محور الشهيد.", "/blog/winch-mokattam.html", "/assets/images/cards/winch-red-truck-heavy.webp", "15 - 20 د"),
        ("شبرا وشبرا الخيمة والطريق الزراعي", "استجابة سريعة من دوران شبرا حتى المؤسسة ومسطرد ومطلع طريق الإسكندرية الزراعي.", "/blog/winch-shobra.html", "/assets/images/cards/winch-rescue-cairo-3.webp", "12 - 18 د"),
        ("مدينتي والرحاب والمستقبل والشروق", "أوناش فلات بد مخصصة للكمبوندات وبوابات طريق السويس ومدينتي والشروق وبدر.", "/blog/winch-rehab-madinaty.html", "/assets/images/cards/winch-cupra-safe-loading.webp", "15 - 20 د"),
        ("العبور والسلام والحرفيين", "وحدات ارتكاز بمدينة العبور، خط 10، سوق العبور، الحرفيين، والنهضة ومؤسسة الزكاة.", "/blog/winch-obour-city.html", "/assets/images/cards/winch-caterpillar-loader.webp", "12 - 16 د"),
        ("العاصمة الإدارية وطريقا السويس والإسكندرية", "خدمة طرق سريعة مفتوحة 24 ساعة حتى البوابات، وادي النطرون، والعاصمة الإدارية.", "/blog/winch-new-capital.html", "/assets/images/cards/winch-rescue-cairo-2.webp", "15 - 25 د"),
    ]

    area_cards = "\n".join(
        f"""        <article class="glass-pearl rounded-2xl overflow-hidden flex flex-col justify-between group">
          <div>
            <div class="relative overflow-hidden bg-slate-100">
              <img src="{img}" alt="ونش إنقاذ السعيد في {t}" width="420" height="262" loading="lazy" class="w-full aspect-[16/10] object-cover group-hover:scale-105 transition duration-300">
              <span class="absolute top-3 right-3 px-2.5 py-1 rounded-lg bg-amber-400 text-slate-950 text-xs font-black shadow-sm">{eta}</span>
            </div>
            <div class="p-5">
              <h3 class="text-lg font-extrabold text-slate-950 group-hover:text-sky-700 transition mb-2">{t}</h3>
              <p class="text-sm text-slate-700 leading-relaxed">{d}</p>
            </div>
          </div>
          <div class="px-5 pb-5 pt-3 border-t border-slate-100">
            <a href="{lnk}" class="inline-flex items-center gap-1 text-sm font-extrabold text-sky-700 hover:text-sky-900 transition">دليل المنطقة الكامل ←</a>
          </div>
        </article>"""
        for t, d, lnk, img, eta in areas
    )

    html = f"""{head}
{local_schema}
</head>
<body class="bg-slate-50 text-slate-900 antialiased">
{header}
{breadcrumbs}

  <main id="main-content" class="max-w-7xl mx-auto px-4 py-10">
    <div class="max-w-3xl mx-auto text-center mb-10">
      <span class="inline-block px-3 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-800 text-xs font-extrabold mb-3">خريطة الانتشار الاستراتيجي</span>
      <h1 class="text-3xl sm:text-4xl font-black text-slate-950 mb-4">مناطق تغطية ونش إنقاذ السعيد في القاهرة والجيزة ومصر</h1>
      <p class="text-base text-slate-700 leading-relaxed">
        لا ينطلق الونش من جراج بعيد ليؤخرك لساعات؛ موزّع أسطول <strong>{BRAND_NAME}</strong> مباشرة قرب الميادين الرئيسية ومداخل الطرق السريعة لتصلك أقرب سطحة خلال دقائق عبر <a href="tel:{PHONE}" class="text-sky-800 font-black" dir="ltr">{PHONE}</a>.
      </p>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-10">
      {area_cards}
    </div>

    <div class="mb-10">
      <h2 class="text-xl sm:text-2xl font-black text-slate-950 mb-4 text-center">خريطة شبكة الارتكاز الثمانية حول القاهرة والجيزة</h2>
      {get_radar_network_infographic_card()}
    </div>

    <section class="glass-pearl rounded-2xl p-6 sm:p-8">
      <h2 class="text-2xl font-black text-slate-950 mb-3">تغطية إضافية وروابط سريعة لكل الأحياء</h2>
      <p class="text-sm text-slate-700 mb-5">انتقل مباشرة لدليل منطقتك لمعرفة نقاط التمركز، متوسط وقت الوصول، وخيارات التوصيل لأقرب مركز صيانة:</p>
      <div class="flex flex-wrap gap-2.5">
        <a href="/blog/winch-heliopolis-masr-gedida.html" class="px-3.5 py-2 rounded-xl bg-slate-50 border border-slate-200 hover:border-sky-500 hover:bg-sky-50 text-slate-900 font-bold text-sm transition">مصر الجديدة والنزهة</a>
        <a href="/blog/winch-shorouk-badr.html" class="px-3.5 py-2 rounded-xl bg-slate-50 border border-slate-200 hover:border-sky-500 hover:bg-sky-50 text-slate-900 font-bold text-sm transition">الشروق وبدر</a>
        <a href="/blog/winch-salam-herfeyein-nahda.html" class="px-3.5 py-2 rounded-xl bg-slate-50 border border-slate-200 hover:border-sky-500 hover:bg-sky-50 text-slate-900 font-bold text-sm transition">السلام والحرفيين والنهضة</a>
        <a href="/blog/winch-suez-road.html" class="px-3.5 py-2 rounded-xl bg-slate-50 border border-slate-200 hover:border-sky-500 hover:bg-sky-50 text-slate-900 font-bold text-sm transition">طريق السويس الصحراوي</a>
        <a href="/blog/winch-alex-desert-road.html" class="px-3.5 py-2 rounded-xl bg-slate-50 border border-slate-200 hover:border-sky-500 hover:bg-sky-50 text-slate-900 font-bold text-sm transition">طريق الإسكندرية الصحراوي</a>
        <a href="/blog/winch-offers-discounts-cairo.html" class="px-3.5 py-2 rounded-xl bg-slate-50 border border-slate-200 hover:border-sky-500 hover:bg-sky-50 text-slate-900 font-bold text-sm transition">عروض القاهرة والمحافظات</a>
        <a href="/services.html" class="px-3.5 py-2 rounded-xl bg-sky-700 hover:bg-sky-600 text-white font-bold text-sm transition">كل خدمات الأوناش</a>
        <a href="/pricing.html" class="px-3.5 py-2 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-sm transition">جدول الأسعار</a>
      </div>
    </section>

    {get_customer_reviews_widget("القاهرة والجيزة والتجمع وأكتوبر", "الدائري والشيخ زايد", "التوكيل المعتمد", "12 - 18 دقيقة", seed=202)}

    {_cta_banner("متوقف في أي منطقة غير مذكورة أعلاه؟", f"اتصل برقم {PHONE} وأرسل موقع GPS لنوجه لك أقرب وحدة من أوناش السعيد المنتشرة بين القاهرة والمحافظات.")}
  </main>

{footer}"""
    with open(os.path.join(BASE_DIR, "coverage.html"), "w", encoding="utf-8") as f:
        f.write(html)


def build_pricing_page():
    canonical = f"{DOMAIN}/pricing.html"
    head = get_head(
        title=f"أسعار ونش إنقاذ السيارات بمصر 2026 | {BRAND_NAME}",
        description=f"احسب تكلفة ونش إنقاذ السعيد {PHONE} بشفافية كاملة: أسعار سحب الملاكي، الـ SUV، السطحة الهيدروليك، وخصم 20% للمحافظات بدون إكراميات.",
        canonical_url=canonical,
        keywords="اسعار ونش الانقاذ, تكلفة سحب سيارة, ارخص ونش انقاذ في مصر, سعر ونش السعيد"
    )
    breadcrumbs = generate_breadcrumbs_html([("الرئيسية", "/"), ("دليل الأسعار", None)])
    header = get_header(active_page="pricing")
    footer = get_footer()
    local_schema = generate_local_business_schema("دليل أسعار ونش السعيد", canonical)

    faqs = [
        ("هل يتغير سعر ونش الإنقاذ المتفق عليه بعد وصول السائق؟", "مطلقاً. السعر الذي تسمعه وتوافق عليه هاتفياً مع غرفة عمليات السعيد شامل التحميل والتثبيت والتوصيل، ولا تُطلب أي إكراميات إجبارية."),
        ("هل يوجد فرق في السعر ليلاً أو في عطلات نهاية الأسبوع؟", "تعتمد تسعيرتنا على المسافة والفئة أولاً؛ ونحافظ على ثبات أسعارنا العادلة طوال 24 ساعة مع تقديم تخفيض يصل إلى 20% لمشاوير المحافظات."),
    ]
    faq_schema = generate_faq_schema(faqs)

    html = f"""{head}
{local_schema}
{faq_schema}
</head>
<body class="bg-slate-50 text-slate-900 antialiased">
{header}
{breadcrumbs}

  <main id="main-content" class="max-w-7xl mx-auto px-4 py-10">
    <div class="max-w-3xl mx-auto text-center mb-10">
      <span class="inline-block px-3 py-1 rounded-full bg-amber-50 border border-amber-200 text-amber-900 text-xs font-extrabold mb-3">سياسة تسعير واضحة قبل التحرك</span>
      <h1 class="text-3xl sm:text-4xl font-black text-slate-950 mb-4">دليل أسعار ونش إنقاذ السيارات في مصر 2026</h1>
      <p class="text-base text-slate-700 leading-relaxed">
        في <strong>{BRAND_NAME}</strong> نرفض استغلال ظرف السائق على الطريق. تتعرف على السعر التقديري عبر الحاسبة أو خلال مكالمة سريعة على <a href="tel:{PHONE}" class="text-sky-800 font-black" dir="ltr">{PHONE}</a> قبل إرسال الونش.
      </p>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 mb-12 items-start">
      <div class="lg:col-span-7 grid grid-cols-1 sm:grid-cols-2 gap-5">
        <article class="glass-pearl rounded-2xl overflow-hidden">
          <img src="/assets/images/cards/winch-luxury-car-flatbed.webp" alt="سحب ملاكي داخل القاهرة" width="420" height="262" loading="lazy" class="w-full aspect-[16/10] object-cover">
          <div class="p-5">
            <h2 class="text-lg font-extrabold text-slate-950 mb-2">مشاوير الملاكي داخل الحي</h2>
            <p class="text-sm text-slate-700 mb-3">تسعير اقتصادي لنقل السيدان والهاتشباك لأقرب ورشة صيانة أو محطة وقود في نفس النطاق الجغرافي.</p>
            <span class="inline-block text-xs font-black text-sky-800 bg-sky-50 border border-sky-200 px-3 py-1 rounded-lg">بداية تسعير اقتصادي عادل</span>
          </div>
        </article>

        <article class="glass-pearl rounded-2xl overflow-hidden">
          <img src="/assets/images/cards/winch-porsche-towing.webp" alt="سحب سيارات SUV وفارهة" width="420" height="262" loading="lazy" class="w-full aspect-[16/10] object-cover">
          <div class="p-5">
            <h2 class="text-lg font-extrabold text-slate-950 mb-2">الدفع الرباعي والسيارات الفارهة</h2>
            <p class="text-sm text-slate-700 mb-3">أوناش فلات بد هيدروليك متزنة لتحميل SUV والـ EV بأربطة خاصة دون أي احتكاك أو ضغط على نظام التعليق.</p>
            <span class="inline-block text-xs font-black text-amber-900 bg-amber-50 border border-amber-200 px-3 py-1 rounded-lg">تشمل أربطة العجل الكاملة</span>
          </div>
        </article>

        <article class="glass-pearl rounded-2xl overflow-hidden sm:col-span-2">
          <div class="p-6">
            <h2 class="text-xl font-black text-slate-950 mb-3">العوامل الأربعة المحددة للتكلفة الفعلية</h2>
            <ul class="space-y-2.5 text-sm text-slate-700 list-disc pr-5">
              <li><strong class="text-slate-950">المسافة الكيلومترية:</strong> المسافة بين نقطة التوقف والوجهة المطلوبة عبر أقصر مسار متاح.</li>
              <li><strong class="text-slate-950">حجم ووزن المركبة:</strong> الملاكي المدمج يختلف عن الدفع الرباعي الكبير أو الفانات التجارية.</li>
              <li><strong class="text-slate-950">جاهزية الحركة:</strong> تحرك الإطارات بحرية مقارنة بوجود كسر بالعفشة أو حاجة لانتشال بالوايرات.</li>
              <li><strong class="text-slate-950">الخصم التلقائي للمسافات:</strong> خصم مباشر حتى 20% عند النقل بين القاهرة والمحافظات.</li>
            </ul>
            <div class="mt-4 flex flex-wrap gap-3 text-sm font-bold text-sky-700">
              <a href="/blog/ar5as-winch-enqaz-misr.html" class="underline">تفاصيل أرخص ونش إنقاذ</a>
              <a href="/blog/winch-offers-discounts-cairo.html" class="underline">عروض وخصومات 2026</a>
              <a href="/services.html" class="underline">كل الخدمات الفنية</a>
              <a href="/coverage.html" class="underline">خريطة التغطية الكاملة</a>
              <a href="/blog/winch-daeri-cairo.html" class="underline">ونش الطريق الدائري</a>
              <a href="/blog/winch-tagamoa-new-cairo.html" class="underline">ونش التجمع الخامس</a>
              <a href="/blog/winch-sheikh-zayed-6-october.html" class="underline">ونش الشيخ زايد وأكتوبر</a>
              <a href="/about.html" class="underline">عن أسطول السعيد</a>
              <a href="/contact.html" class="underline">طلب تسعير فوري</a>
            </div>
          </div>
        </article>
      </div>

      <div id="calc-form" class="lg:col-span-5 glass-pearl rounded-2xl p-6 text-slate-900 shadow-lg space-y-4">
        <h2 class="text-xl font-black text-slate-950">احسب سعرك التقديري الآن</h2>
        <div>
          <label for="calc-zone" class="block text-xs font-bold text-slate-700 mb-1">المنطقة</label>
          <select id="calc-zone" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 border border-slate-300 text-slate-900 text-sm font-bold focus:outline-none focus:border-sky-600">
            <option value="cairo-center" data-eta="12 - 16 دقيقة">وسط البلد / الجيزة / المهندسين</option>
            <option value="daeri" data-eta="10 - 15 دقيقة">الطريق الدائري / محور 26 يوليو</option>
            <option value="new-cairo" data-eta="12 - 18 دقيقة">التجمع الخامس / القاهرة الجديدة</option>
            <option value="october-zayed" data-eta="12 - 18 دقيقة">الشيخ زايد / 6 أكتوبر</option>
            <option value="highways" data-eta="18 - 25 دقيقة">طرق السفر والمحافظات</option>
          </select>
        </div>
        <div>
          <label for="calc-vehicle" class="block text-xs font-bold text-slate-700 mb-1">نوع السيارة</label>
          <select id="calc-vehicle" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 border border-slate-300 text-slate-900 text-sm font-bold focus:outline-none focus:border-sky-600">
            <option value="500">ملاكي / سيدان</option>
            <option value="650">دفع رباعي SUV</option>
            <option value="750">فارهة / كهربائية EV</option>
            <option value="800">فان / نقل خفيف</option>
          </select>
        </div>
        <div>
          <label for="calc-distance" class="block text-xs font-bold text-slate-700 mb-1">المسافة</label>
          <select id="calc-distance" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 border border-slate-300 text-slate-900 text-sm font-bold focus:outline-none focus:border-sky-600">
            <option value="0">حتى 15 كم (داخل المنطقة)</option>
            <option value="250">15 – 35 كم (بين المناطق)</option>
            <option value="650">مسافات طويلة / أطراف القاهرة</option>
          </select>
        </div>
        <div class="grid grid-cols-2 gap-3 bg-slate-50 border border-slate-200 rounded-xl p-3.5">
          <div><span class="block text-[11px] text-slate-600">الوصول</span><span id="calc-eta-result" class="text-sm font-black text-sky-700">12 - 16 دقيقة</span></div>
          <div><span class="block text-[11px] text-slate-600">التكلفة التقديرية</span><span id="calc-price-result" class="text-sm font-black text-amber-800">500 - 680 ج.م</span></div>
        </div>
        <button id="calc-submit-btn" type="button" class="w-full py-3 rounded-xl bg-sky-700 hover:bg-sky-600 text-white font-black text-sm transition">احسب السعر المبدئي</button>
        <a id="calc-wa-link" href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="btn-shimmer block w-full py-3 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-sm text-center transition">تثبيت السعر عبر واتساب</a>
      </div>
    </div>

    <div class="space-y-3">
      {"".join(f'<details class="group bg-white border border-slate-200 rounded-2xl p-5 shadow-sm"><summary class="font-extrabold text-slate-950 cursor-pointer list-none flex items-center justify-between"><span>{q}</span><span class="text-sky-700 text-xl font-black transition-transform group-open:rotate-45 inline-block" aria-hidden="true">+</span></summary><p class="mt-2.5 text-sm text-slate-700">{a}</p></details>' for q, a in faqs)}
    </div>

    {get_customer_reviews_widget("التسعير العادل والشفاف", "القاهرة الكبرى", "الورشة المختارة", "15 دقيقة", seed=303)}

    {_cta_banner("تعرف على السعر النهائي لسيارتك الآن في مكالمة مدتها 30 ثانية", f"اتصل بغرفة عمليات ونش السعيد على {PHONE} دون أي التزام مسبق.")}
  </main>

{footer}"""
    with open(os.path.join(BASE_DIR, "pricing.html"), "w", encoding="utf-8") as f:
        f.write(html)


def build_about_page():
    canonical = f"{DOMAIN}/about.html"
    head = get_head(
        title=f"من نحن — قصة وخبرة أسطول {BRAND_NAME}",
        description=f"تعرف على شركة ونش إنقاذ السعيد {PHONE}: أسطول أوناش هيدروليك حديث، كباتن مدربون، وفاتورة إلكترونية وتغطية 24 ساعة في مصر.",
        canonical_url=canonical,
        keywords="عن ونش السعيد, شركة انقاذ سيارات, اسطول اوناش هيدروليك, ونش السعادة طه النجار"
    )
    breadcrumbs = generate_breadcrumbs_html([("الرئيسية", "/"), ("من نحن", None)])
    header = get_header(active_page="about")
    footer = get_footer()
    local_schema = generate_local_business_schema("من نحن - ونش السعيد", canonical)

    html = f"""{head}
{local_schema}
</head>
<body class="bg-slate-50 text-slate-900 antialiased">
{header}
{breadcrumbs}

  <main id="main-content" class="max-w-5xl mx-auto px-4 py-10">
    <div class="text-center mb-10">
      <span class="inline-block px-3 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-800 text-xs font-extrabold mb-3">الثقة والانضباط الميداني</span>
      <h1 class="text-3xl sm:text-4xl font-black text-slate-950 mb-4">من نحن — {BRAND_NAME} لإنقاذ ونقل السيارات في مصر</h1>
      <p class="text-base text-slate-700 leading-relaxed max-w-3xl mx-auto">
        انطلقنا برؤية واضحة: تحويل تجربة طلب ونش الإنقاذ في مصر من قلق التأخير والمفاوضات المرهقة إلى استجابة سريعة، معدة هيدروليكية حديثة، وسعر عادل ومعلن قبل التحرك.
      </p>
    </div>

    <div class="rounded-2xl overflow-hidden border border-slate-200 shadow-sm bg-white mb-10">
      <img src="/assets/images/winch-hero-fleet.webp" alt="ونش هيدروليك السعيد أثناء تحميل سيارة سيدان" width="800" height="600" class="w-full max-h-[420px] object-cover">
      <div class="p-5 bg-sky-50 border-t border-slate-200 text-slate-800 text-sm font-bold">أسطول السعيد للإنقاذ السريع — انتشار فعلي في القاهرة الكبرى والجيزة والطرق السريعة 24 ساعة.</div>
    </div>

    <div class="mb-10">
      <h2 class="text-xl font-black text-slate-950 mb-4 text-center">مراحل تشغيل وإنقاذ السعيد من الاتصال للتسليم</h2>
      {get_rescue_flow_cards()}
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 gap-6 mb-10">
      <div class="glass-pearl rounded-2xl p-6">
        <h2 class="text-xl font-black text-slate-950 mb-3">معايير التشغيل لدينا</h2>
        <ul class="space-y-2.5 text-sm text-slate-700 list-disc pr-5">
          <li>فحص دوري لمضخات الهيدروليك والوايرات وأحزمة تثبيت الإطارات قبل كل وردية.</li>
          <li>اختيار كباتن ذوي خبرة عملية في طرق القاهرة والمحاور الصحراوية والأنفاق.</li>
          <li>توفير فاتورة إلكترونية للعملاء والشركات وأساطيل النقل عند الطلب.</li>
          <li>استبعاد الأسلوب التجاري العشوائي والالتزام التام بأمان شاسيه المركبة.</li>
        </ul>
      </div>
      <div class="glass-pearl rounded-2xl p-6">
        <h2 class="text-xl font-black text-slate-950 mb-3">ماذا يميز خدمة ونش السعيد؟</h2>
        <ul class="space-y-2.5 text-sm text-slate-700 list-disc pr-5">
          <li><strong class="text-slate-950">زمن استجابة 15 دقيقة:</strong> بتمركز حقيقي لا بوهم مركزي في جراج واحد.</li>
          <li><strong class="text-slate-950">تغطية متعددة الطبقات:</strong> من قلب <a href="/blog/winch-downtown-cairo.html" class="text-sky-700 font-bold underline">وسط البلد</a> حتى <a href="/blog/winch-new-capital.html" class="text-sky-700 font-bold underline">العاصمة الإدارية</a> و<a href="/blog/winch-sheikh-zayed-6-october.html" class="text-sky-700 font-bold underline">زايد وأكتوبر</a>، أو اتصل على <a href="tel:{PHONE}" class="text-sky-800 font-black" dir="ltr">{PHONE}</a>.</li>
          <li><strong class="text-slate-950">تسعير معلن:</strong> راجع <a href="/pricing.html" class="text-sky-700 font-bold underline">صفحة الأسعار</a> وتصفح <a href="/coverage.html" class="text-sky-700 font-bold underline">نقاط الانتشار</a> وتأكد بنفسك.</li>
          <li><strong class="text-slate-950">مستند مرئي حقيقي:</strong> تصفح <a href="/videos/winch-elsaeed-towing-action.html" class="text-sky-700 font-bold underline">توثيقات الفيديو</a> أو <a href="/blog/" class="text-sky-700 font-bold underline">دليل الإنقاذ</a>.</li>
        </ul>
      </div>
    </div>

    <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 mb-10">
      <figure class="glass-pearl rounded-2xl overflow-hidden">
        <img src="/assets/images/cards/winch-rescue-cairo-3.webp" alt="كابتن ونش السعيد أمام شاحنة السحب Isuzu" width="420" height="262" loading="lazy" class="w-full aspect-[16/10] object-cover">
        <figcaption class="p-3 text-xs font-bold text-slate-800 border-t border-slate-100">فريق التشغيل الميداني — ونش السعيد</figcaption>
      </figure>
      <figure class="glass-pearl rounded-2xl overflow-hidden">
        <img src="/assets/images/cards/winch-red-truck-patrol.webp" alt="ونش السعيد في مهمة إنقاذ أمام قلعة صلاح الدين" width="420" height="262" loading="lazy" class="w-full aspect-[16/10] object-cover">
        <figcaption class="p-3 text-xs font-bold text-slate-800 border-t border-slate-100">انتشار داخل أحياء القاهرة التاريخية</figcaption>
      </figure>
      <figure class="glass-pearl rounded-2xl overflow-hidden">
        <img src="/assets/images/cards/winch-cupra-safe-loading.webp" alt="تحميل آمن لسيارة على سطحة السعيد" width="420" height="262" loading="lazy" class="w-full aspect-[16/10] object-cover">
        <figcaption class="p-3 text-xs font-bold text-slate-800 border-t border-slate-100">تثبيت آمن بالإطارات دون خدش</figcaption>
      </figure>
    </div>

    {get_customer_reviews_widget("خدمات شركة ونش السعيد", "كافة المحاور", "مراكز الصيانة المعتمدة", "15 دقيقة", seed=404)}

    {_cta_banner("تحتاج مساعدة طارئة أو نقل سيارة مجدول؟", f"تواصل مباشرة عبر {PHONE} أو تصفح دليل خدماتنا على الطرق السريعة.")}
  </main>

{footer}"""
    with open(os.path.join(BASE_DIR, "about.html"), "w", encoding="utf-8") as f:
        f.write(html)


def build_contact_page():
    canonical = f"{DOMAIN}/contact.html"
    head = get_head(
        title=f"اتصل بونش إنقاذ السعيد {PHONE} | {BRAND_NAME}",
        description=f"تواصل فوراً مع غرفة طوارئ ونش السعيد على {PHONE} أو أرسل لوكيشن واتساب لتحريك أقرب ونش إنقاذ سيارات خلال 15 دقيقة 24 ساعة.",
        canonical_url=canonical,
        keywords="اتصل بونش السعيد, رقم ونش انقاذ 01041316499, واتساب ونش سيارات"
    )
    breadcrumbs = generate_breadcrumbs_html([("الرئيسية", "/"), ("اتصل بنا", None)])
    header = get_header(active_page="contact")
    footer = get_footer()
    local_schema = generate_local_business_schema("اتصل بنا - ونش السعيد", canonical)

    html = f"""{head}
{local_schema}
</head>
<body class="bg-slate-50 text-slate-900 antialiased">
{header}
{breadcrumbs}

  <main id="main-content" class="max-w-5xl mx-auto px-4 py-10">
    <div class="text-center mb-10">
      <span class="inline-block px-3 py-1 rounded-full bg-amber-50 border border-amber-200 text-amber-900 text-xs font-extrabold mb-3">غرفة عمليات متاحة 24 ساعة</span>
      <h1 class="text-3xl sm:text-4xl font-black text-slate-950 mb-4">اتصل بونش إنقاذ {BRAND_NAME} الآن</h1>
      <p class="text-base text-slate-700 max-w-2xl mx-auto">نستقبل اتصالات الطوارئ وطلبات النقل المجدول طوال أيام الأسبوع، مع توجيه أقرب وحدة فوراً بمجرد تحديد موقعك.</p>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 gap-6 mb-10">
      <div class="glass-pearl text-slate-900 rounded-2xl p-6 space-y-4">
        <h2 class="text-xl font-black text-slate-950">قنوات التواصل المباشرة</h2>
        <div class="bg-sky-50/70 border border-sky-200 rounded-xl p-4">
          <span class="text-xs font-bold text-sky-800 block mb-1">خط الطوارئ الهاتفي الموحد</span>
          <a href="tel:{PHONE}" class="text-2xl font-black text-slate-950 hover:text-sky-700" dir="ltr">{PHONE}</a>
        </div>
        <div class="bg-emerald-50/70 border border-emerald-200 rounded-xl p-4">
          <span class="text-xs font-bold text-emerald-800 block mb-1">إرسال اللوكيشن عبر واتساب</span>
          <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="text-sm font-black text-emerald-800 underline">اضغط لبدء محادثة واتساب فورية ←</a>
        </div>
        <div class="bg-amber-50/70 border border-amber-200 rounded-xl p-4">
          <span class="text-xs font-bold text-amber-900 block mb-1">طلب استدعاء عاجل للطريق السريع</span>
          <a href="tel:{PHONE}" class="inline-flex items-center gap-2 text-sm font-black text-slate-950 underline" dir="ltr">اتصل الآن: {PHONE}</a>
        </div>
        <div class="pt-2 text-xs text-slate-700 leading-relaxed">
          روابط مفيدة قبل الطلب: <a href="/services.html" class="text-sky-700 font-bold underline">أنواع الأوناش</a> • <a href="/coverage.html" class="text-sky-700 font-bold underline">نقاط التغطية</a> • <a href="/pricing.html" class="text-sky-700 font-bold underline">حاسبة الأسعار</a> • <a href="mailto:{EMAIL}" class="text-sky-700 font-bold underline">{EMAIL}</a>
        </div>
      </div>

      <div class="glass-pearl rounded-2xl p-6">
        <h2 class="text-xl font-black text-slate-950 mb-1">نموذج طلب ونش سريع عبر واتساب</h2>
        <p class="text-xs text-slate-600 mb-4">املأ البيانات التالية لإرسال رسالتك جاهزة مباشرة لفريق المتابعة.</p>
        <form id="quick-dispatch-form" class="space-y-3">
          <div>
            <label for="qd-area" class="block text-xs font-bold text-slate-700 mb-1">مكان التوقف الحالي</label>
            <input id="qd-area" type="text" required placeholder="مثال: شارع التسعين أو محور 26 يوليو" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 border border-slate-300 text-slate-900 text-sm focus:outline-none focus:border-sky-600">
          </div>
          <div>
            <label for="qd-car" class="block text-xs font-bold text-slate-700 mb-1">نوع وموديل السيارة</label>
            <input id="qd-car" type="text" required placeholder="مثال: كيا سبورتاج" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 border border-slate-300 text-slate-900 text-sm focus:outline-none focus:border-sky-600">
          </div>
          <div>
            <label for="qd-issue" class="block text-xs font-bold text-slate-700 mb-1">سبب العطل</label>
            <input id="qd-issue" type="text" placeholder="مثال: ارتفاع حرارة / عطل بطارية" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 border border-slate-300 text-slate-900 text-sm focus:outline-none focus:border-sky-600">
          </div>
          <div>
            <label for="qd-phone" class="block text-xs font-bold text-slate-700 mb-1">رقم هاتفك</label>
            <input id="qd-phone" type="tel" dir="ltr" placeholder="01xxxxxxxxx" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 border border-slate-300 text-slate-900 text-sm focus:outline-none focus:border-sky-600">
          </div>
          <button type="submit" class="w-full py-3.5 px-4 rounded-xl bg-emerald-700 hover:bg-emerald-600 text-white font-black text-sm shadow transition">
            إرسال تفاصيل الطلب عبر واتساب
          </button>
        </form>
      </div>
    </div>

    <div class="glass-pearl rounded-2xl p-6">
      <h2 class="text-xl font-black text-slate-950 mb-3">أربع خطوات تنقذ وقتك أثناء انتظار الونش</h2>
      <ol class="space-y-2 text-sm text-slate-700 list-decimal pr-5">
        <li>انقل السيارة لأقصى يمين الطريق أو كتف الأسفلت إن أمكن، وشغل إشارات الانتظار الرباعية فوراً.</li>
        <li>ضع مثلث التحذير خلف السيارة بمسافة كافية خاصة على <a href="/blog/winch-daeri-cairo.html" class="text-sky-700 font-bold underline">الطريق الدائري</a> و<a href="/blog/winch-suez-road.html" class="text-sky-700 font-bold underline">طريق السويس</a>.</li>
        <li>أخرج الركاب إلى مكان آمن خلف الحاجز الجانبي، وأبقِ الهاتف مشحوناً للرد على كابتن السعيد.</li>
        <li>اقرأ <a href="/blog/emergency-breakdown-tips.html" class="text-sky-700 font-bold underline">دليل إرشادات الطوارئ الكامل</a> أو تصفح <a href="/blog/" class="text-sky-700 font-bold underline">مكتبة أدلة الإنقاذ</a>.</li>
      </ol>
    </div>

    {get_customer_reviews_widget("غرفة عمليات السعيد 24/7", "موقع البلاغ GPS", "الوجهة النهائية", "15 دقيقة", seed=505)}
  </main>

{footer}"""
    with open(os.path.join(BASE_DIR, "contact.html"), "w", encoding="utf-8") as f:
        f.write(html)


def build_legal_and_thank_you_pages():
    # 1. Privacy Policy (Daylight Pearl)
    priv_canon = f"{DOMAIN}/privacy-policy.html"
    priv_html = f"""{get_head(f"سياسة الخصوصية وحماية البيانات | {BRAND_NAME}", f"سياسة الخصوصية الرسمية لموقع {BRAND_NAME} لخدمات إنقاذ ونقل السيارات في مصر ({PHONE}): كيفية معالجة بيانات الموقع الجغرافي والاتصال.", priv_canon)}
{generate_local_business_schema("سياسة الخصوصية - ونش السعيد", priv_canon)}
</head>
<body class="bg-slate-50 text-slate-900 antialiased">
{get_header()}
{generate_breadcrumbs_html([("الرئيسية", "/"), ("سياسة الخصوصية", None)])}
  <main id="main-content" class="max-w-4xl mx-auto px-4 py-10">
    <article class="bg-white border border-slate-200 rounded-2xl p-6 sm:p-10 shadow-sm article-prose">
      <h1 class="text-3xl font-black text-slate-950 mb-4">سياسة الخصوصية — {BRAND_NAME}</h1>
      <p>يلتزم فريق <strong>{BRAND_NAME}</strong> بحماية خصوصية بيانات قائدي السيارات الذين يتواصلون معنا عبر الخط الساخن <a href="tel:{PHONE}" dir="ltr">{PHONE}</a> أو تطبيق واتساب أو نموذج الموقع لطلب خدمة سحب أو إنقاذ المركبات داخل جمهورية مصر العربية.</p>
      <h2>1. البيانات التي نجمعها لتنفيذ الإنقاذ</h2>
      <ul>
        <li>بيانات التواصل الأساسية مثل الاسم ورقم الهاتف لتنسيق وصول الكابتن الميداني إليك.</li>
        <li>إحداثيات الموقع الجغرافي (GPS) أو وصف المعلم القريب التي يشاركها العميل طوعياً لتقليص زمن الوصول إلى 15 دقيقة.</li>
        <li>تفاصيل المركبة (النوع والموديل وطبيعة العطل) لتحديد السطحة الهيدروليكية أو ونش الانتشال المناسب قبل التحرك.</li>
        <li>بيانات تقنية عامة للتشغيل وتأمين تجربة التصفح عبر الهواتف الذكية.</li>
      </ul>
      <h2>2. كيف نستخدم بياناتك ونحميها</h2>
      <p>تُستخدم المعلومات المرسلة حصراً لتأكيد السعر المبدئي، وتوجيه أقرب وحدة متحركة في <a href="/coverage.html">نقاط تغطيتنا</a> بالقاهرة والجيزة والمحافظات، وإصدار الفواتير الإلكترونية عند الطلب. لا نبيع أو نشارك بيانات عملائنا مع أي أطراف تسويقية خارجية، وتقتصر المشاركة فقط على كابتن الونش المكلف بالمهمة أو عند الالتزام القانوني الرسمي.</p>
      <h2>3. ملفات تعريف الارتباط وحقوق العميل</h2>
      <p>يعتمد الموقع على تحميل مؤشرات الأداء ووسوم التتبع بشكل منضبط دون التأثير على سرعة طلب النجدة. ويحق للعميل في أي وقت طلب مراجعة بيانات التواصل الخاصة برحلته أو طلب حذفها بالتواصل عبر <a href="mailto:{EMAIL}">{EMAIL}</a> أو الاتصال على <a href="tel:{PHONE}" dir="ltr">{PHONE}</a>.</p>
      <h2>4. صفحات ومستندات مرتبطة</h2>
      <p>يمكنك مراجعة <a href="/terms.html">الشروط والأحكام</a> الخاصة بالخدمة، أو الاطلاع على <a href="/services.html">تفاصيل الخدمات</a>، <a href="/pricing.html">سياسة التسعير</a>، <a href="/about.html">نبذة عن الشركة</a>، و<a href="/contact.html">صفحة اتصل بنا</a> و<a href="/blog/">دليل الإنقاذ الكامل</a>.</p>
    </article>
  </main>
{get_footer()}"""
    with open(os.path.join(BASE_DIR, "privacy-policy.html"), "w", encoding="utf-8") as f:
        f.write(priv_html)

    # 2. Terms & Conditions (New trust & Google Ads compliance page)
    terms_canon = f"{DOMAIN}/terms.html"
    terms_html = f"""{get_head(f"الشروط والأحكام لخدمة الإنقاذ | {BRAND_NAME}", f"الشروط والأحكام المنظمة لخدمات ونش إنقاذ ونقل السيارات من {BRAND_NAME} ({PHONE}) في القاهرة والجيزة والمحافظات.", terms_canon)}
{generate_local_business_schema("الشروط والأحكام - ونش السعيد", terms_canon)}
</head>
<body class="bg-slate-50 text-slate-900 antialiased">
{get_header()}
{generate_breadcrumbs_html([("الرئيسية", "/"), ("الشروط والأحكام", None)])}
  <main id="main-content" class="max-w-4xl mx-auto px-4 py-10">
    <article class="bg-white border border-slate-200 rounded-2xl p-6 sm:p-10 shadow-sm article-prose">
      <h1 class="text-3xl font-black text-slate-950 mb-4">الشروط والأحكام — {BRAND_NAME}</h1>
      <p>بتواصلك وطلبك خدمة الونش أو السطحة عبر <a href="tel:{PHONE}" dir="ltr">{PHONE}</a> أو قنواتنا الرقمية فإنك توافق على الضوابط التشغيلية الواضحة التالية التي تضمن حقوق العميل وسلامة المركبة.</p>
      <h2>1. إثبات الملكية أو التفويض ونوع الحمولة</h2>
      <p>يشترط وجود رخصة تسيير المركبة أو إثبات هوية مالك السيارة أو المفوض أثناء التحميل والتنزيل. ولا تتحمل الشركة مسؤولية نقل متعلقات شخصية غير مصرح بها داخل المقصورة إذا تركت السيارة غير مؤمنة.</p>
      <h2>2. الاتفاق المسبق على التكلفة وسرعة التنفيذ</h2>
      <p>يُعلن السعر الإجمالي قبل تحرك الونش استناداً إلى دقة الوصف المقدم من العميل لطبيعة العطل والموقع في <a href="/coverage.html">نقاط التغطية</a> ونوع السيارة وفق <a href="/pricing.html">دليل التسعير</a>. وفي حال اكتشاف عطل إضافي ميدانياً كتعطل الجيربوكس أو كسر المحور وتطلب الأمر تجهيزاً إضافياً، يتم إخطار العميل وموافقته قبل البدء.</p>
      <h2>3. السلامة المرورية والتوصيل الآمن</h2>
      <p>يلتزم فريق السعيد باستخدام السطحات الهيدروليكية وأربطة العجلات المعتمدة في <a href="/services.html">قسم الخدمات</a>، وتنتهي المسؤولية التشغيلية بتسليم المركبة وفحص حالتها في الوجهة المتفق عليها. تواصل لأي استفسار عبر <a href="/contact.html">صفحة الاتصال</a> أو اتصل مباشرة على <a href="tel:{PHONE}" dir="ltr">{PHONE}</a>، أو راجع <a href="/privacy-policy.html">سياسة الخصوصية</a> و<a href="/about.html">عن الشركة</a> و<a href="/blog/">مقالات الإرشاد</a>.</p>
    </article>
  </main>
{get_footer()}"""
    with open(os.path.join(BASE_DIR, "terms.html"), "w", encoding="utf-8") as f:
        f.write(terms_html)

    # 3. Thank-you page (Clean <main>, canonical, noindex)
    ty_canon = f"{DOMAIN}/thank-you.html"
    ty_html = f"""{get_head(f"تم استلام طلبك بنجاح | {BRAND_NAME}", f"تم تأكيد طلب ونش إنقاذ السعيد. للتحرك العاجل تواصل مباشرة على الخط الساخن {PHONE} على مدار 24 ساعة.", ty_canon, noindex=True)}
</head>
<body class="bg-slate-50 text-slate-900 antialiased">
{get_header()}
{generate_breadcrumbs_html([("الرئيسية", "/"), ("تأكيد الطلب", None)])}
  <main id="main-content" class="max-w-3xl mx-auto px-4 py-14 text-center">
    <div class="glass-pearl border border-sky-200 rounded-2xl p-8 sm:p-10 space-y-5">
      <div class="w-16 h-16 rounded-2xl bg-emerald-700 text-white flex items-center justify-center mx-auto text-3xl font-black shadow">✓</div>
      <h1 class="text-3xl font-black text-slate-950">شكراً لتواصلك مع {BRAND_NAME}</h1>
      <p class="text-base text-slate-700 leading-relaxed">تم تسجيل طلبك وسيتولى مسؤول المتابعة التوجيه الفوري لأقرب ونش إنقاذ سيارات قريب من موقعك خلال دقائق.</p>
      <div class="py-3">
        <span class="text-xs font-bold text-sky-700 block mb-1">للاستعجال الفوري اتصل مباشرة:</span>
        <a href="tel:{PHONE}" class="text-3xl font-black text-slate-950" dir="ltr">{PHONE}</a>
      </div>
      <div class="flex flex-wrap justify-center gap-3">
        <a href="tel:{PHONE}" class="btn-shimmer px-6 py-3.5 rounded-xl bg-amber-400 text-slate-950 font-black text-sm">اتصال هاتفي فوري</a>
        <a href="/" class="px-6 py-3.5 rounded-xl bg-sky-700 text-white font-black text-sm">العودة للرئيسية</a>
        <a href="/coverage.html" class="px-5 py-3.5 rounded-xl bg-slate-100 border border-slate-200 text-slate-900 font-bold text-sm">مناطق التغطية</a>
        <a href="/services.html" class="px-5 py-3.5 rounded-xl bg-slate-100 border border-slate-200 text-slate-900 font-bold text-sm">خدماتنا</a>
        <a href="/pricing.html" class="px-5 py-3.5 rounded-xl bg-slate-100 border border-slate-200 text-slate-900 font-bold text-sm">الأسعار</a>
        <a href="/blog/" class="px-5 py-3.5 rounded-xl bg-slate-100 border border-slate-200 text-slate-900 font-bold text-sm">دليل الإنقاذ</a>
      </div>
    </div>

    {get_customer_reviews_widget("غرفة عمليات السعيد 24/7", "موقع البلاغ GPS", "الوجهة النهائية", "15 دقيقة", seed=505)}
  </main>
{get_footer()}"""
    with open(os.path.join(BASE_DIR, "thank-you.html"), "w", encoding="utf-8") as f:
        f.write(ty_html)


if __name__ == "__main__":
    build_services_page()
    build_coverage_page()
    build_pricing_page()
    build_about_page()
    build_contact_page()
    build_legal_and_thank_you_pages()
    print("Built all 8 core/legal Site 2.0 pages cleanly!")
