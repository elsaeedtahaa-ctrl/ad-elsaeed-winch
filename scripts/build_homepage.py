# -*- coding: utf-8 -*-
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_elsaeed_helpers import (
    BASE_DIR, DOMAIN, PHONE, PHONE_FORMATTED, WHATSAPP_LINK, EMAIL,
    BRAND_NAME, BRAND_FULL, SVG_PHONE, SVG_WA,
    get_head, get_header, get_footer, generate_local_business_schema,
    generate_website_schema, generate_faq_schema
)


def build_homepage():
    canonical_url = f"{DOMAIN}/"
    head = get_head(
        title=f"ونش إنقاذ السعيد {PHONE} | أسرع ونش سيارات بمصر 24 ساعة",
        description=f"أقرب ونش إنقاذ سيارات السعيد في القاهرة والجيزة {PHONE}. سحب هيدروليك وسطحة خلال 15 دقيقة على الدائري والتجمع وأكتوبر والمحافظات طوال 24 ساعة.",
        canonical_url=canonical_url,
        preload_hero=True,
        keywords="ونش انقاذ, ونش السعيد, اقرب ونش انقاذ سيارات, ونش انقاذ القاهرة, ونش الجيزة, رقم ونش انقاذ سريع, ونش هيدروليك 01041316499"
    )
    local_schema = generate_local_business_schema("الصفحة الرئيسية - ونش السعيد للإنقاذ السريع", canonical_url)
    web_schema = generate_website_schema()

    home_faqs = [
        (
            "كم يستغرق وصول ونش إنقاذ السعيد بعد الاتصال؟",
            f"نصل إليك خلال 15 إلى 20 دقيقة كحد أقصى في مناطق القاهرة الكبرى والجيزة والتجمع وأكتوبر، لأن وحداتنا تتمركز مباشرة عند مداخل المحاور والطرق الدائرية. اتصل الآن على {PHONE}."
        ),
        (
            "هل الأوناش لديكم مجهزة للسيارات الحديثة والفارهة والكهربائية؟",
            "نعم، يضم أسطول السعيد أوناش فلات بد هيدروليك بنزول كامل لمستوى الأرض مع أحزمة ربط ناعمة للإطارات فقط دون ملامسة الإكصدامات أو البطارية السفلية للسيارات الكهربائية."
        ),
        (
            "كيف تحسبون سعر ونش الإنقاذ وهل توجد إكراميات إجبارية؟",
            "يُحدَّد السعر بشفافية قبل تحرك السائق بناءً على المسافة الفعلية ونوع المركبة وطبيعة العطل، والسعر المتفق عليه نهائي ولا توجد أي رسوم خفية أو إكراميات إجبارية."
        ),
        (
            "هل تعملون ليلاً وفي العطلات لنقل السيارات بين المحافظات؟",
            f"غرفة عمليات السعيد تعمل 24 ساعة يومياً 7 أيام أسبوعياً، مع خصومات تصل إلى 20% على رحلات النقل الطويلة بين المحافظات على مدار اليوم عبر الرقم {PHONE}."
        ),
    ]
    faq_schema = generate_faq_schema(home_faqs)

    header = get_header(active_page="home")
    footer = get_footer()

    services_bento = [
        (
            "إنقاذ أعطال وسط القاهرة والجيزة",
            "تغطية مركزة لميادين التحرير، الزمالك، الدقي، المهندسين، والهرم بأوناش مرنة تناور في الشوارع المزدحمة والأنفاق دون تأخير.",
            "/assets/images/cards/winch-caravan-transport.webp",
            "سيارة سيدان محملة على ونش سطحة السعيد أمام برج القاهرة في وسط البلد",
            "/blog/winch-downtown-cairo.html",
            "تفاصيل التغطية"
        ),
        (
            "سطحة هيدروليك للسيارات الفارهة والـ EV",
            "نظام تحميل مائل بزاوية منخفضة مع وسادات مطاطية مخصصة للسيارات المنخفضة والرياضية والكهربائية دون خدش الشاسيه.",
            "/assets/images/cards/winch-porsche-highway.webp",
            "سيارة رياضية بيضاء مرفوعة على سطحة هيدروليك بيضاء بدون تلامس للشاسيه",
            "/services.html",
            "مواصفات السطحة"
        ),
        (
            "طوارئ الدائري والمحاور السريعة",
            "تأمين فوري بالأقماع والإضاءة التحذيرية على الطريق الدائري ومحور 26 يوليو والأوتوستراد لضمان سحب السيارة بعيداً عن مسار السرعة.",
            "/assets/images/cards/winch-highway-patrol.webp",
            "ونش إنقاذ سريع ينقل سيارة على الطريق الدائري في القاهرة الكبرى",
            "/blog/winch-daeri-cairo.html",
            "نقاط الدائري"
        ),
        (
            "انتشال سيارات الحوادث والبدرومات",
            "روافع وينش قوية وبكرات توجيه لاستخراج السيارات المتضررة أو العالقة في الجراجات الضيقة والرمال ومنحدرات المقطم.",
            "/assets/images/cards/winch-red-truck-heavy.webp",
            "أعمال انتشال وتحميل سيارة متضررة بأمان على ونش السعيد المجهز",
            "/blog/winch-mokattam.html",
            "خدمة الانتشال"
        ),
        (
            "سحب السيارات الزيرو بين المعارض والمحافظات",
            "نقل مغلف وآمن لسيارات العرض الجديدة والمستعملة من الموانئ أو المعارض إلى الإسكندرية والدلتا والسويس والصعيد بخصومات المسافات.",
            "/assets/images/cards/s3.webp",
            "نقل سيارة رياضية زيرو ليلاً على سطح ونش السعيد أمام معرض سيارات",
            "/pricing.html",
            "أسعار المحافظات"
        ),
        (
            "دعم الفحص الأولي وإنقاذ البطاريات والفانات",
            "فحص مبدئي لأعطال البطارية والسيور والإطارات قبل السحب عند الحاجة، بالإضافة لأوناش تتحمل أوزان سيارات الدفع الرباعي والفانات التجارية.",
            "/assets/images/cards/s2.webp",
            "فني ونش السعيد يفحص محرك سيارة معطلة ليلاً مع تأمين الطريق بأقماع مضيئة",
            "/blog/emergency-breakdown-tips.html",
            "إرشادات الطوارئ"
        ),
    ]

    bento_html = []
    for title, desc, img, alt, link, link_lbl in services_bento:
        bento_html.append(f"""        <article class="bento-card bg-white rounded-2xl border border-slate-200 overflow-hidden shadow-sm flex flex-col justify-between">
          <div>
            <div class="aspect-[16/10] bg-slate-900 overflow-hidden">
              <img src="{img}" alt="{alt}" width="420" height="262" loading="lazy" class="w-full h-full object-cover">
            </div>
            <div class="p-6">
              <h3 class="text-lg font-extrabold text-slate-950 mb-2.5">{title}</h3>
              <p class="text-sm text-slate-700 leading-relaxed">{desc}</p>
            </div>
          </div>
          <div class="px-6 pb-5 pt-2 flex items-center justify-between border-t border-slate-100">
            <a href="{link}" class="text-sm font-extrabold text-sky-700 hover:text-sky-900 transition">{link_lbl} ←</a>
            <a href="tel:{PHONE}" class="text-xs font-extrabold text-slate-900 bg-amber-400 hover:bg-amber-300 px-3 py-1.5 rounded-lg transition">اطلب الآن</a>
          </div>
        </article>""")

    steps = [
        ("01", "تحديد الموقع عبر الاتصال أو واتساب", f"اتصل على {PHONE} أو شارك اللوكيشن على واتساب مع ذكر نوع السيارة وسبب التوقف لنحدد نوع السطحة المناسبة فوراً."),
        ("02", "انطلاق أقرب نقطة ارتكاز إليك", "توجه غرفة العمليات أقرب وحدة متمركزة عند مخرجك أو المحور المجاور لتصلك في زمن مستهدف 15 دقيقة داخل القاهرة والجيزة."),
        ("03", "تأمين الطريق والرفع الهيدروليكي", "يضع الكابتن أقماع التحذير الفسفورية، ثم يخفض السطحة بالكامل للأرض ويثبت الإطارات الأربعة بأربطة قماشية مخصصة دون خدش."),
        ("04", "التوصيل المباشر بأجرة شفافة", "تتحرك المركبة نحو مركز الصيانة أو منزلك بالسعر المسبق دون إكراميات إجبارية مع متابعة لحظية حتى التسليم التام."),
    ]

    steps_html = []
    for num, stitle, sdesc in steps:
        steps_html.append(f"""        <div class="elsaeed-step-node relative bg-navy-850 border border-sky-500/25 rounded-2xl p-6 flex flex-col justify-between">
          <div>
            <div class="flex items-center justify-between mb-4">
              <span class="inline-flex items-center justify-center w-12 h-12 rounded-xl bg-amber-400 text-slate-950 font-black text-xl shadow">{num}</span>
              <span class="text-xs font-bold text-sky-400 bg-sky-500/10 border border-sky-400/25 px-3 py-1 rounded-full">خطوة قياسية</span>
            </div>
            <h3 class="text-lg font-extrabold text-white mb-2.5">{stitle}</h3>
            <p class="text-sm text-slate-300 leading-relaxed">{sdesc}</p>
          </div>
        </div>""")

    corridors = [
        ("الطريق الدائري و26 يوليو", "10-15 د", "/assets/images/cards/winch-highway-patrol.webp", "/blog/winch-daeri-cairo.html", "دليل أعطال الدائري"),
        ("التجمع الخامس والقاهرة الجديدة", "12-18 د", "/assets/images/cards/winch-luxury-car-flatbed.webp", "/blog/winch-tagamoa-new-cairo.html", "تغطية شارع التسعين"),
        ("الشيخ زايد ومدينة 6 أكتوبر", "12-18 د", "/assets/images/cards/winch-porsche-towing.webp", "/blog/winch-sheikh-zayed-6-october.html", "دهشور والواحات"),
        ("مدينة نصر ومصر الجديدة", "10-15 د", "/assets/images/cards/winch-red-truck-patrol.webp", "/blog/winch-nasr-city.html", "شرق القاهرة والمطار"),
        ("المعادي والأوتوستراد", "12-15 د", "/assets/images/cards/winch-night-pickup.webp", "/blog/winch-maadi.html", "الكورنيش ودجلة"),
        ("الهرم وفيصل والجيزة", "10-15 د", "/assets/images/cards/winch-rescue-cairo-1.webp", "/blog/winch-giza-haram.html", "أحياء غرب النيل"),
        ("المقطم والهضبة الوسطى", "15-20 د", "/assets/images/cards/winch-red-truck-heavy.webp", "/blog/winch-mokattam.html", "محور الشهيد وصلاح سالم"),
        ("الرحاب ومدينتي والمستقبل", "15-20 د", "/assets/images/cards/winch-cupra-safe-loading.webp", "/blog/winch-rehab-madinaty.html", "طريق السويس الجديد"),
        ("العاصمة الإدارية وبن زايد", "15-22 د", "/assets/images/cards/winch-hero-fleet.webp", "/blog/winch-new-capital.html", "الدائري الأوسطي"),
        ("طريق مصر إسكندرية الصحراوي", "20-25 د", "/assets/images/cards/winch-rescue-cairo-2.webp", "/blog/winch-alex-desert-road.html", "الكيلو 28 لوادي النطرون"),
    ]

    corridor_cards = []
    for ctitle, eta, cimg, chref, csub in corridors:
        corridor_cards.append(f"""          <a href="{chref}" class="snap-start shrink-0 w-72 bg-navy-900 border border-slate-700/80 hover:border-sky-400 rounded-2xl overflow-hidden transition group block">
            <div class="relative aspect-[16/10] bg-slate-950 overflow-hidden">
              <img src="{cimg}" alt="ونش إنقاذ السعيد في {ctitle}" width="420" height="262" loading="lazy" class="w-full h-full object-cover group-hover:scale-105 transition duration-300">
              <span class="absolute top-3 right-3 px-2.5 py-1 rounded-lg bg-amber-400 text-slate-950 text-xs font-black shadow">{eta}</span>
            </div>
            <div class="p-4">
              <h3 class="text-base font-extrabold text-white group-hover:text-amber-400 transition mb-1">{ctitle}</h3>
              <p class="text-xs text-sky-400 font-bold">{csub} ←</p>
            </div>
          </a>""")

    videos_home = [
        ("الفيلم التعريفي لأسطول السعيد", "جولة تعريفية بإمكانيات أسطول أوناش السعيد الهيدروليكية.", "/assets/images/poster_elsaeed_ai_promo.webp", "/videos/winch-elsaeed-ai-promo.html", "1:10 د"),
        ("عملية سحب ورفع احترافية", "توثيق ميداني لرفع سيارة وتأمين عجلاتها بدون احتكاك.", "/assets/images/poster_elsaeed_action.webp", "/videos/winch-elsaeed-towing-action.html", "0:39 د"),
        ("تأمين عطل على الطريق السريع", "تطبيق معايير السلامة وتأمين المسار عند سحب المركبة.", "/assets/images/poster_elsaeed_highway.webp", "/videos/winch-elsaeed-highway-rescue.html", "2:08 د"),
        ("انطلاق سريع خلال دقائق", "سرعة التحرك والاستجابة من أقرب نقطة تمركز للونش.", "/assets/images/poster_elsaeed_dispatch.webp", "/videos/winch-elsaeed-rapid-dispatch.html", "1:26 د"),
    ]
    video_cards_html = []
    for vtitle, vdesc, vimg, vhref, vdur in videos_home:
        video_cards_html.append(f"""        <a href="{vhref}" class="bento-card bg-white rounded-2xl border border-slate-200 overflow-hidden shadow-sm block group">
          <div class="relative aspect-video bg-slate-900 overflow-hidden">
            <img src="{vimg}" alt="{vtitle}" width="640" height="360" loading="lazy" class="w-full h-full object-cover object-top group-hover:scale-105 transition duration-300">
            <div class="absolute inset-0 bg-slate-950/35 flex items-center justify-center">
              <span class="w-12 h-12 rounded-full bg-amber-400 text-slate-950 flex items-center justify-center font-black shadow-lg text-lg" aria-hidden="true">▶</span>
            </div>
            <span class="absolute bottom-2.5 left-2.5 px-2.5 py-0.5 rounded bg-navy-950/90 text-white text-xs font-bold">{vdur}</span>
          </div>
          <div class="p-4">
            <h3 class="text-base font-extrabold text-slate-950 group-hover:text-sky-700 transition mb-1">{vtitle}</h3>
            <p class="text-xs text-slate-600 leading-relaxed">{vdesc}</p>
          </div>
        </a>""")

    gallery_items = [
        ("/assets/images/cards/winch-red-truck-patrol.webp", "ونش السعيد في دورية إنقاذ أمام قلعة صلاح الدين بالقاهرة"),
        ("/assets/images/cards/winch-caravan-transport.webp", "نقل سيارة حديثة في الزمالك ووسط البلد خلف برج القاهرة"),
        ("/assets/images/cards/winch-rescue-cairo-3.webp", "كابتن فريق ونش السعيد أمام شاحنة السحب المجهزة"),
        ("/assets/images/cards/winch-cupra-safe-loading.webp", "رفع سيارة ملاكي على سطحة السعيد قرب كورنيش النيل"),
        ("/assets/images/cards/s1.webp", "مهمة سحب ليلية لسيارة كوبيه على محور حضري بالقاهرة"),
        ("/assets/images/cards/winch-caterpillar-loader.webp", "سطحة نقل سيارات على طريق السفر وقت الغروب"),
        ("/assets/images/cards/winch-heavy-equipment.webp", "سحب سيارة سيدان بهيدروليك متزن وأحزمة تثبيت آمنة"),
        ("/assets/images/cards/winch-hero-fleet.webp", "ونش هيدروليك السعيد يرفع سيارة ملاكي بأمان نحو مراكز الصيانة"),
    ]
    gallery_html = []
    for gimg, galt in gallery_items:
        gallery_html.append(f"""        <figure class="rounded-2xl overflow-hidden border border-slate-200 bg-slate-900 shadow-sm">
          <img src="{gimg}" alt="{galt}" width="420" height="262" loading="lazy" class="w-full aspect-[16/10] object-cover">
          <figcaption class="px-3.5 py-2.5 bg-white text-xs font-bold text-slate-800">{galt}</figcaption>
        </figure>""")

    zone_links = [
        ("التجمع الخامس", "/blog/winch-tagamoa-new-cairo.html"),
        ("الشيخ زايد", "/blog/winch-sheikh-zayed-6-october.html"),
        ("6 أكتوبر والواحات", "/blog/winch-sheikh-zayed-6-october.html"),
        ("مدينة نصر", "/blog/winch-nasr-city.html"),
        ("مصر الجديدة", "/blog/winch-heliopolis-masr-gedida.html"),
        ("المعادي", "/blog/winch-maadi.html"),
        ("المقطم", "/blog/winch-mokattam.html"),
        ("الطريق الدائري", "/blog/winch-daeri-cairo.html"),
        ("الهرم وفيصل", "/blog/winch-giza-haram.html"),
        ("وسط البلد والزمالك", "/blog/winch-downtown-cairo.html"),
        ("شبرا والقناطر", "/blog/winch-shobra.html"),
        ("العبور والسلام", "/blog/winch-obour-city.html"),
        ("الشروق وبدر", "/blog/winch-shorouk-badr.html"),
        ("مدينتي والرحاب", "/blog/winch-rehab-madinaty.html"),
        ("العاصمة الإدارية", "/blog/winch-new-capital.html"),
        ("طريق السويس", "/blog/winch-suez-road.html"),
        ("الإسكندرية الصحراوي", "/blog/winch-alex-desert-road.html"),
        ("أقرب ونش منك", "/blog/agrab-winch-qarib-meni.html"),
    ]
    zone_pills = [
        f'<a href="{zh}" class="px-3.5 py-2 rounded-xl bg-navy-800 border border-sky-400/25 hover:border-amber-400 hover:text-amber-400 text-sm font-bold text-slate-100 transition">{zn}</a>'
        for zn, zh in zone_links
    ]

    faq_blocks = []
    for idx, (fq, fa) in enumerate(home_faqs):
        open_attr = " open" if idx == 0 else ""
        faq_blocks.append(f"""        <details{open_attr} class="group bg-white border border-slate-200 rounded-2xl p-5 shadow-sm">
          <summary class="flex items-center justify-between cursor-pointer list-none font-extrabold text-slate-950 text-base">
            <span>{fq}</span>
            <span class="text-sky-700 font-black text-xl group-open:rotate-45 transition" aria-hidden="true">+</span>
          </summary>
          <p class="mt-3 text-sm text-slate-700 leading-relaxed border-t border-slate-100 pt-3">{fa}</p>
        </details>""")

    html = f"""{head}
{local_schema}
{web_schema}
{faq_schema}
</head>
<body class="bg-navy-950 text-slate-100 antialiased">
{header}

  <main id="main-content" class="pt-16">
    <!-- 1. HERO SPLIT COMMAND CENTER -->
    <section class="relative overflow-hidden bg-navy-950 py-12 lg:py-20 border-b border-sky-500/20">
      <div class="absolute inset-0 z-0">
        <picture>
          <source media="(max-width: 767px)" srcset="/assets/images/hero-bg-mobile.webp" width="560" height="315">
          <img src="/assets/images/hero-bg-pro.webp" alt="أسطول أوناش السعيد الهيدروليكية في مقر التمركز" width="1120" height="630" fetchpriority="high" decoding="sync" class="w-full h-full object-cover opacity-35">
        </picture>
        <div class="absolute inset-0 bg-gradient-to-l from-navy-950 via-navy-950/88 to-navy-900/75"></div>
      </div>

      <div class="relative z-10 max-w-7xl mx-auto px-4 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
        <div class="lg:col-span-7 space-y-5">
          <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-sky-500/15 border border-sky-400/40 text-sky-300 text-xs sm:text-sm font-extrabold">
            <span class="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse" aria-hidden="true"></span>
            <span>نقاط تمركز متحركة الآن — الوصول خلال 15 إلى 20 دقيقة</span>
          </div>

          <h1 class="text-3xl sm:text-4xl lg:text-5xl font-black text-white">
            أقرب <span class="word-accent-gold">ونش إنقاذ سيارات</span> في مصر من <span class="word-accent-cyan">السعيد للإنقاذ</span> 24 ساعة
          </h1>

          <p class="text-base sm:text-lg text-slate-200 leading-relaxed max-w-2xl">
            تعطلت سيارتك على الدائري أو داخل أحياء القاهرة والجيزة؟ فريق <strong>{BRAND_NAME}</strong> يوفر أوناش سطحة هيدروليك مجهزة لحمل الملاكي والسيارات الفارهة والكهربائية بأربطة إطارات آمنة وأسعار نهائية دون إكراميات عبر الخط الساخن
            <a href="tel:{PHONE}" class="text-amber-400 font-black underline underline-offset-4" dir="ltr">{PHONE}</a>.
          </p>

          <div class="flex flex-wrap gap-3 pt-1">
            <a href="tel:{PHONE}" class="inline-flex items-center justify-center gap-2.5 px-6 py-4 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-base shadow-lg transition min-h-[52px]">
              {SVG_PHONE}
              <span>اطلب الونش الآن: <span dir="ltr">{PHONE}</span></span>
            </a>
            <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center justify-center gap-2.5 px-6 py-4 rounded-xl bg-emerald-700 hover:bg-emerald-600 text-white font-black text-base shadow-lg transition min-h-[52px]">
              {SVG_WA}
              <span>إرسال اللوكيشن واتساب</span>
            </a>
          </div>

          <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-3">
            <div class="bg-navy-900/90 border border-slate-700/80 rounded-xl p-3 text-center">
              <span class="block text-xl font-black text-amber-400">15 دقيقة</span>
              <span class="text-xs font-bold text-slate-300">متوسط الوصول</span>
            </div>
            <div class="bg-navy-900/90 border border-slate-700/80 rounded-xl p-3 text-center">
              <span class="block text-xl font-black text-sky-400">24 / 7</span>
              <span class="text-xs font-bold text-slate-300">طوارئ مستمرة</span>
            </div>
            <div class="bg-navy-900/90 border border-slate-700/80 rounded-xl p-3 text-center">
              <span class="block text-xl font-black text-amber-400">هيدروليك</span>
              <span class="text-xs font-bold text-slate-300">سطحة نزول كامل</span>
            </div>
            <div class="bg-navy-900/90 border border-slate-700/80 rounded-xl p-3 text-center">
              <span class="block text-xl font-black text-sky-400">0% خفية</span>
              <span class="text-xs font-bold text-slate-300">أسعار بلا إكراميات</span>
            </div>
          </div>
        </div>

        <!-- LIVE INTERACTIVE ESTIMATOR CARD -->
        <div class="lg:col-span-5">
          <div id="calc-form" class="bg-navy-900/95 border border-sky-400/35 rounded-2xl p-6 shadow-2xl space-y-4">
            <div class="flex items-center justify-between border-b border-slate-800 pb-3">
              <div>
                <h2 class="text-lg font-black text-white">حاسبة وقت الوصول والتكلفة الفورية</h2>
                <p class="text-xs text-sky-400 font-bold">اختر منطقتك ونوع السيارة لمعاينة التقدير المبدئي</p>
              </div>
              <span class="px-2.5 py-1 rounded-lg bg-amber-400/15 border border-amber-400/40 text-amber-300 text-xs font-black">فوري</span>
            </div>

            <div class="space-y-3">
              <div>
                <label for="calc-zone" class="block text-xs font-bold text-slate-200 mb-1">منطقة التوقف أو المحور الأقرب</label>
                <select id="calc-zone" class="w-full px-3.5 py-2.5 rounded-xl bg-navy-950 border border-slate-700 text-white text-sm font-bold focus:outline-none focus:border-sky-400">
                  <option value="cairo-center" data-eta="12 - 16 دقيقة">وسط البلد / الزمالك / الدقي / الجيزة</option>
                  <option value="daeri" data-eta="10 - 15 دقيقة">الطريق الدائري / محور 26 يوليو</option>
                  <option value="new-cairo" data-eta="12 - 18 دقيقة">التجمع الخامس / القاهرة الجديدة / الرحاب</option>
                  <option value="october-zayed" data-eta="12 - 18 دقيقة">الشيخ زايد / 6 أكتوبر / حدائق الأهرام</option>
                  <option value="east-cairo" data-eta="10 - 15 دقيقة">مدينة نصر / مصر الجديدة / المطار</option>
                  <option value="south-cairo" data-eta="12 - 16 دقيقة">المعادي / الأوتوستراد / المقطم</option>
                  <option value="highways" data-eta="18 - 25 دقيقة">طريق السويس / الإسماعيلية / مصر إسكندرية</option>
                </select>
              </div>

              <div>
                <label for="calc-vehicle" class="block text-xs font-bold text-slate-200 mb-1">فئة المركبة المطلوب سحبها</label>
                <select id="calc-vehicle" class="w-full px-3.5 py-2.5 rounded-xl bg-navy-950 border border-slate-700 text-white text-sm font-bold focus:outline-none focus:border-sky-400">
                  <option value="500">سيارة ملاكي / سيدان / هاتشباك</option>
                  <option value="650">SUV دفع رباعي / سيارة عائلية</option>
                  <option value="750">سيارة فارهة / كهربائية EV (هيدروليك منخفض)</option>
                  <option value="800">فان تجاري / نقل خفيف / حوادث خاصة</option>
                </select>
              </div>

              <div>
                <label for="calc-distance" class="block text-xs font-bold text-slate-200 mb-1">نطاق مسافة التوصيل</label>
                <select id="calc-distance" class="w-full px-3.5 py-2.5 rounded-xl bg-navy-950 border border-slate-700 text-white text-sm font-bold focus:outline-none focus:border-sky-400">
                  <option value="0">مشوار قصير (حتى 15 كم داخل القطاع)</option>
                  <option value="250">مشوار متوسط (15 – 35 كم داخل القاهرة الكبرى)</option>
                  <option value="650">مشوار ممتد (أطراف العاصمة / مدن جديدة)</option>
                </select>
              </div>
            </div>

            <div class="grid grid-cols-2 gap-3 bg-navy-950 border border-slate-800 rounded-xl p-3.5">
              <div>
                <span class="block text-[11px] font-bold text-slate-400">زمن الوصول المتوقع</span>
                <span id="calc-eta-result" class="text-sm font-black text-sky-400">12 - 16 دقيقة</span>
              </div>
              <div>
                <span class="block text-[11px] font-bold text-slate-400">النطاق التقديري</span>
                <span id="calc-price-result" class="text-sm font-black text-amber-400">500 - 680 ج.م</span>
              </div>
            </div>

            <div class="grid grid-cols-2 gap-2.5">
              <button id="calc-submit-btn" type="button" class="px-4 py-3 rounded-xl bg-sky-700 hover:bg-sky-600 text-white font-black text-xs sm:text-sm transition">
                تحديث التقدير الآن
              </button>
              <a id="calc-wa-link" href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="px-4 py-3 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-xs sm:text-sm text-center transition">
                تثبيت السعر واتساب
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 2. SERVICES BENTO GRID (CRISP PEARL ICE CONTRAST) -->
    <section class="bg-slate-50 text-slate-900 py-14 lg:py-18">
      <div class="max-w-7xl mx-auto px-4">
        <div class="flex flex-col md:flex-row md:items-end justify-between gap-4 mb-10">
          <div>
            <span class="inline-block px-3 py-1 rounded-full bg-sky-100 text-sky-800 text-xs font-extrabold mb-2">منظومة نقل هيدروليكية متخصصة</span>
            <h2 class="text-2xl sm:text-3xl font-black text-slate-950">خدمات ونش إنقاذ السعيد المتكاملة على الطريق</h2>
          </div>
          <a href="/services.html" class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-navy-900 text-white hover:bg-navy-800 font-bold text-sm transition shrink-0">
            استعراض كل الخدمات ←
          </a>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {"".join(bento_html)}
        </div>
      </div>
    </section>

    <!-- 3. INTERACTIVE TIMELINE WORKFLOW (NAVY & GOLD TRACK) -->
    <section class="bg-navy-900 text-white py-14 lg:py-18 border-y border-sky-500/20">
      <div class="max-w-7xl mx-auto px-4">
        <div class="text-center max-w-2xl mx-auto mb-10">
          <span class="inline-block px-3 py-1 rounded-full bg-amber-400/15 border border-amber-400/35 text-amber-300 text-xs font-extrabold mb-2">بروتوكول أمان السعيد</span>
          <h2 class="text-2xl sm:text-3xl font-black text-white mb-3">كيف نضمن <span class="word-accent-gold">سحباً آمناً</span> ووصولاً فورياً لسيارتك؟</h2>
          <p class="text-sm sm:text-base text-slate-300">أربع خطوات منظمة من لحظة اتصالك وحتى استلام السيارة أمام ورشة الصيانة أو التوكيل دون أي خسائر إضافية.</p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-5">
          {"".join(steps_html)}
        </div>
      </div>
    </section>

    <!-- 4. SMOOTH DRAG CORRIDORS STRIP (ZERO VISIBLE SCROLLBAR) -->
    <section class="bg-navy-950 text-white py-14 border-b border-slate-800">
      <div class="max-w-7xl mx-auto px-4">
        <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 mb-8">
          <div>
            <span class="text-xs font-extrabold text-sky-400 block mb-1">ارتكازات على أهم المحاور والميادين</span>
            <h2 class="text-2xl sm:text-3xl font-black text-white">أدلة التمركز السريعة في القاهرة والجيزة</h2>
          </div>
          <a href="/blog/" class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-sm transition shrink-0">
            تصفح أرشيف أدلة المناطق ←
          </a>
        </div>

        <div id="corridor-track" class="no-scrollbar flex gap-4 overflow-x-auto snap-x cursor-grab active:cursor-grabbing pb-2">
          {"".join(corridor_cards)}
        </div>
      </div>
    </section>

    <!-- 5. FIELD VIDEO PROOF (LAZY POSTER WATCH CARDS) -->
    <section class="bg-slate-100 text-slate-900 py-14">
      <div class="max-w-7xl mx-auto px-4">
        <div class="text-center max-w-2xl mx-auto mb-10">
          <span class="inline-block px-3 py-1 rounded-full bg-sky-100 text-sky-800 text-xs font-extrabold mb-2">توثيق عمليات حقيقية</span>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-950 mb-2">شاهد أوناش السعيد أثناء الرفع والإنقاذ الميداني</h2>
          <p class="text-sm sm:text-base text-slate-700">مقاطع مصورة توضح انخفاض السطحة الهيدروليكية وطريقة تثبيت العجلات على الطرق السريعة.</p>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
          {"".join(video_cards_html)}
        </div>
      </div>
    </section>

    <!-- 6. CURATED FLEET GALLERY -->
    <section class="bg-white text-slate-900 py-14 border-t border-slate-200">
      <div class="max-w-7xl mx-auto px-4">
        <div class="text-center max-w-2xl mx-auto mb-10">
          <h2 class="text-2xl sm:text-3xl font-black text-slate-950 mb-2">صور من مهام وأسطول السعيد على طرق مصر</h2>
          <p class="text-sm text-slate-600">لقطات واقعية من عمليات السحب داخل وسط القاهرة والزمالك والمحاور الصحراوية.</p>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {"".join(gallery_html)}
        </div>
      </div>
    </section>

    <!-- 7. COVERAGE HUBS + QUICK DISPATCH FORM -->
    <section class="bg-navy-900 text-white py-14 border-t border-sky-500/20">
      <div class="max-w-7xl mx-auto px-4 grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        <div class="lg:col-span-7 space-y-5">
          <span class="inline-block px-3 py-1 rounded-full bg-sky-500/15 border border-sky-400/35 text-sky-300 text-xs font-extrabold">خريطة انتشار شاملة</span>
          <h2 class="text-2xl sm:text-3xl font-black text-white">نغطي جميع أحياء القاهرة والجيزة والطرق السريعة</h2>
          <p class="text-sm sm:text-base text-slate-300 leading-relaxed">
            اختر منطقتك للاطلاع على نقاط تمركز أوناش السعيد القريبة، أو راجع <a href="/coverage.html" class="text-amber-400 font-bold underline">صفحة التغطية الكاملة</a> و<a href="/pricing.html" class="text-sky-400 font-bold underline">جدول الأسعار</a>.
          </p>

          <div class="flex flex-wrap gap-2.5 pt-2">
            {"".join(zone_pills)}
          </div>
        </div>

        <div class="lg:col-span-5 bg-navy-950 border border-sky-400/30 rounded-2xl p-6 shadow-xl">
          <h3 class="text-xl font-black text-white mb-1">إرسال طلب ونش فوري بالواتساب</h3>
          <p class="text-xs text-slate-300 mb-4">سجل موقعك ونوع السيارة لفتح محادثة مباشرة مع مسؤول الحركة خلال ثوانٍ.</p>

          <form id="quick-dispatch-form" class="space-y-3">
            <div>
              <label for="qd-area" class="block text-xs font-bold text-slate-200 mb-1">مكان التوقف الحالي</label>
              <input id="qd-area" type="text" required placeholder="مثال: الدائري نزلة المعادي" class="w-full px-3.5 py-2.5 rounded-xl bg-navy-900 border border-slate-700 text-white text-sm focus:outline-none focus:border-sky-400">
            </div>
            <div>
              <label for="qd-car" class="block text-xs font-bold text-slate-200 mb-1">نوع وموديل السيارة</label>
              <input id="qd-car" type="text" required placeholder="مثال: هيونداي توسان 2024" class="w-full px-3.5 py-2.5 rounded-xl bg-navy-900 border border-slate-700 text-white text-sm focus:outline-none focus:border-sky-400">
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label for="qd-issue" class="block text-xs font-bold text-slate-200 mb-1">طبيعة العطل</label>
                <input id="qd-issue" type="text" placeholder="عطل محرك / كاوتش" class="w-full px-3.5 py-2.5 rounded-xl bg-navy-900 border border-slate-700 text-white text-sm focus:outline-none focus:border-sky-400">
              </div>
              <div>
                <label for="qd-phone" class="block text-xs font-bold text-slate-200 mb-1">رقم للتواصل</label>
                <input id="qd-phone" type="tel" dir="ltr" placeholder="01xxxxxxxxx" class="w-full px-3.5 py-2.5 rounded-xl bg-navy-900 border border-slate-700 text-white text-sm focus:outline-none focus:border-sky-400">
              </div>
            </div>
            <button type="submit" class="w-full py-3.5 px-4 rounded-xl bg-emerald-700 hover:bg-emerald-600 text-white font-black text-sm shadow transition">
              إرسال الطلب وتحديد الموقع عبر واتساب
            </button>
          </form>
        </div>
      </div>
    </section>

    <!-- 8. TESTIMONIALS & INTERACTIVE FAQ ACCORDION -->
    <section class="bg-slate-50 text-slate-900 py-14">
      <div class="max-w-7xl mx-auto px-4 grid grid-cols-1 lg:grid-cols-12 gap-8">
        <div class="lg:col-span-5 space-y-4">
          <span class="inline-block px-3 py-1 rounded-full bg-amber-100 text-amber-900 text-xs font-extrabold">تجارب عملائنا</span>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-950">آراء السائقين في سرعة وأمان ونش السعيد</h2>
          <div class="bg-white border border-slate-200 rounded-2xl p-5 shadow-sm">
            <p class="text-sm text-slate-700 leading-relaxed mb-3">"السيارة وقفت فجأة على محور 26 يوليو في ساعة ذروة، وبمجرد اتصالي برقم السعيد وصل ونش سطحة خلال 14 دقيقة والتزم بنفس السعر المتفق عليه من غير ولا مليم زيادة."</p>
            <p class="text-xs font-black text-sky-800">أ. حسام عبد الرحمن — الشيخ زايد</p>
          </div>
          <div class="bg-white border border-slate-200 rounded-2xl p-5 shadow-sm">
            <p class="text-sm text-slate-700 leading-relaxed mb-3">"نقلوا سيارتي الكهربائية من التجمع الخامس لمركز الخدمة في مدينة نصر على سطحة هيدروليك واطئة تماماً مع تثبيت محترف للإطارات دون لمس الإكصدام."</p>
            <p class="text-xs font-black text-sky-800">م. طارق المنياوي — القاهرة الجديدة</p>
          </div>
        </div>

        <div class="lg:col-span-7 space-y-3">
          <h2 class="text-2xl font-black text-slate-950 mb-4">أسئلة متكررة حول طلب ونش إنقاذ السعيد</h2>
          {"".join(faq_blocks)}
        </div>
      </div>
    </section>
  </main>

{footer}"""

    with open(os.path.join(BASE_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    print("Built Site 2.0 Homepage: index.html")


if __name__ == "__main__":
    build_homepage()
