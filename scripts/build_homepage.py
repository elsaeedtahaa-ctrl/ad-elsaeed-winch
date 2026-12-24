# -*- coding: utf-8 -*-
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_elsaeed_helpers import (
    BASE_DIR, DOMAIN, PHONE, WHATSAPP_LINK, EMAIL,
    BRAND_NAME, SVG_PHONE, SVG_WA,
    get_head, get_header, get_footer, generate_local_business_schema,
    generate_website_schema, generate_faq_schema
)
from diagram_assets import (
    get_network_hub_diagram_svg,
    get_hydraulic_safety_diagram_svg,
    get_dispatch_timeline_diagram_svg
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
            "نعم، يضم أسطول السعيد أوناش فلات بد هيدروليك بزاوية نزول 11 درجة مع أحزمة ربط ناعمة للإطارات فقط دون ملامسة الإكصدامات أو البطارية السفلية للسيارات الكهربائية."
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

    # Interactive Vehicle Class Spec Switcher Data
    vehicle_tabs_spec = [
        (
            "sedan",
            "الملاكي والسيدان",
            "سطحة هيدروليك مرنة تدخل الشوارع السكنية الضيقة وترفع السيارة دون ملامسة الشاسيه أو الأكصدام الأمامي.",
            "/assets/images/thumbs/winch-hero-fleet.webp",
            "رفع سيارة سيدان فضية على سطح ونش السعيد الهيدروليكي بزاوية مائلة",
            "حماية كاملة لفتيس الأوتوماتيك وCVT",
            "4 أحزمة تثبيت ناعمة للإطارات",
            "/blog/winch-enqaz-cairo.html"
        ),
        (
            "ev",
            "السيارات الكهربائية والهايبرد",
            "معالجة هندسية خاصة لبطاريات الجهد العالي أسفل الأرضية عبر نزول مسطح كامل يمنع دوران العجل وتوليد تيار عكسي.",
            "/assets/images/cards/winch-night-supercar.webp",
            "سطحة هيدروليك واطئة تناسب السيارات الكهربائية EV والهجينة",
            "عزل كامل لحزمة البطاريات السفلية",
            "تفعيل وضع Tow Mode وأربطة الإطارات",
            "/blog/winch-electric-cars-ev.html"
        ),
        (
            "suv",
            "الدفع الرباعي 4x4 والجيوب",
            "سطحات ثقيلة ذات قدرات تحميل حتى 3.5 طن لرفع عجلات الدفع الكلي المستمر دفعة واحدة وحماية الدفرنس.",
            "/assets/images/cards/winch-porsche-towing.webp",
            "ونش سطحة متزن ينقل سيارة SUV دفع رباعي داخل المدينة",
            "منع احتكاك علبة الدبل والترانسفير",
            "شد مزدوج على المحورين الأمامي والخلفي",
            "/blog/winch-suv-4x4-flatbed.html"
        ),
        (
            "vip",
            "الفارهة والسبور VIP",
            "أوناش مبطنة بألواح امتداد تخفض الزاوية إلى 11 درجة لحمل السيارات الرياضية والـ VIP دون أدنى احتكاك للدفاشير.",
            "/assets/images/cards/winch-porsche-highway.webp",
            "نقل سيارة رياضية بيضاء على سطحة هيدروليك VIP من السعيد",
            "زاوية صعود منخفضة بالوسادات المطاطية",
            "نقل لمراكز التوكيل المعتمدة بالضمان",
            "/blog/winch-luxury-sports-cars.html"
        ),
        (
            "accident",
            "الحوادث والبدرومات والمقطوعة",
            "أوناش وايرات متعددة العزم وزلاجات عجل متخصصة لاستخراج المركبات العالقة في الرمال أو البدرومات ومحيط الحوادث.",
            "/assets/images/cards/winch-red-truck-heavy.webp",
            "إنقاذ وانتشال سيارة متضررة بأمان على سطح ونش السعيد",
            "زلاجات عجل وبكرات توجيه مستقيمة",
            "تأمين ليلي كامل بالأقماع المضيئة",
            "/blog/winch-road-accident-recovery.html"
        ),
    ]

    vtab_buttons = []
    vtab_panels = []
    for idx, (tid, tlbl, tdesc, timg, talt, tsp1, tsp2, tlink) in enumerate(vehicle_tabs_spec):
        is_first = idx == 0
        b_cls = (
            "px-4 py-2.5 rounded-xl text-xs sm:text-sm font-black bg-navy-950 text-amber-400 border-2 border-amber-400 shadow transition"
            if is_first else
            "px-4 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold bg-white text-slate-800 border border-slate-300 hover:border-sky-600 transition"
        )
        vtab_buttons.append(
            f'<button type="button" data-vtab="{tid}" role="tab" aria-selected="{"true" if is_first else "false"}" class="{b_cls}">{tlbl}</button>'
        )
        vtab_panels.append(f"""        <div data-vpanel="{tid}" class="{"block" if is_first else "hidden"} bg-white border border-slate-200 rounded-3xl overflow-hidden shadow-md">
          <div class="grid grid-cols-1 lg:grid-cols-12 gap-0 items-center">
            <div class="lg:col-span-6 aspect-[16/10] bg-slate-900 overflow-hidden">
              <img src="{timg}" alt="{talt}" width="560" height="350" loading="lazy" class="w-full h-full object-cover">
            </div>
            <div class="lg:col-span-6 p-6 sm:p-8 space-y-4">
              <span class="inline-block px-3 py-1 rounded-full bg-sky-100 text-sky-900 text-xs font-black">بروتوكول مخصص لفئة: {tlbl}</span>
              <h3 class="text-xl sm:text-2xl font-black text-slate-950">{tlbl} — رفع هيدروليكي بلا مخاطرة</h3>
              <p class="text-sm sm:text-base text-slate-700 leading-relaxed">{tdesc}</p>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-1">
                <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs font-extrabold text-slate-900">✓ {tsp1}</div>
                <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs font-extrabold text-slate-900">✓ {tsp2}</div>
              </div>
              <div class="flex flex-wrap gap-3 pt-2">
                <a href="tel:{PHONE}" class="px-5 py-3 rounded-xl bg-amber-400 text-slate-950 font-black text-xs sm:text-sm">اطلب سطحة الآن: <span dir="ltr">{PHONE}</span></a>
                <a href="{tlink}" class="px-5 py-3 rounded-xl bg-sky-700 text-white font-bold text-xs sm:text-sm">قراءة الدليل التفصيلي ←</a>
              </div>
            </div>
          </div>
        </div>""")

    services_bento = [
        ("إنقاذ أعطال وسط القاهرة والجيزة", "تغطية مركزة لميادين التحرير، الزمالك، الدقي، المهندسين، والهرم بأوناش مرنة تناور في الشوارع المزدحمة والأنفاق.", "/assets/images/cards/winch-caravan-transport.webp", "سيارة محملة على ونش السعيد أمام برج القاهرة", "/blog/winch-downtown-cairo.html", "تفاصيل التغطية"),
        ("سطحة هيدروليك للسيارات الفارهة والـ EV", "تحميل مائل بزاوية 11 درجة مع وسادات مطاطية مخصصة للسيارات الرياضية والكهربائية دون خدش الشاسيه.", "/assets/images/cards/winch-porsche-highway.webp", "نقل سيارة رياضية بيضاء على سطحة هيدروليك", "/blog/winch-luxury-sports-cars.html", "مواصفات السطحة"),
        ("طوارئ الدائري والمحاور السريعة", "تأمين فوري بالأقماع والإضاءة التحذيرية على الطريق الدائري ومحور 26 يوليو والأوتوستراد.", "/assets/images/cards/winch-highway-patrol.webp", "ونش السعيد على الطريق الدائري بالقاهرة", "/blog/winch-daeri-cairo.html", "نقاط الدائري"),
        ("انتشال الحوادث والبدرومات والرمال", "روافع وينش عالية العزم وبكرات توجيه لاستخراج السيارات من الجراجات المنحدرة ومنحدرات المقطم.", "/assets/images/cards/winch-red-truck-heavy.webp", "انتشال سيارة متضررة بأمان على ونش السعيد", "/blog/winch-basement-garage-extraction.html", "خدمة الانتشال"),
        ("نقل السيارات الزيرو بين المحافظات", "نقل آمن للسيارات الجديدة من المعارض والموانئ إلى الإسكندرية والدلتا والسويس والصعيد بخصومات 20%.", "/assets/images/cards/s3.webp", "شحن سيارة زيرو ليلاً أمام معرض سيارات", "/blog/winch-zero-car-showroom-delivery.html", "عروض المحافظات"),
        ("دعم البطارية والفتيس الأوتوماتيك", "فحص مبدئي لأعطال البطارية وإزالة تعشيق الجيربوكس الأوتوماتيك بالطوارئ قبل التحميل على السطحة.", "/assets/images/cards/s2.webp", "فحص سيارة معطلة ليلاً مع تأمين الطريق", "/blog/winch-automatic-gearbox-towing.html", "حماية الجيربوكس"),
    ]

    bento_html = []
    for title, desc, img, alt, link, link_lbl in services_bento:
        bento_html.append(f"""        <article class="kinetic-card bg-white rounded-2xl border border-slate-200 overflow-hidden shadow-sm flex flex-col justify-between group">
          <div>
            <div class="aspect-[16/10] bg-slate-900 overflow-hidden">
              <img src="{img}" alt="{alt}" width="420" height="262" loading="lazy" class="w-full h-full object-cover group-hover:scale-105 transition duration-500">
            </div>
            <div class="p-6">
              <h3 class="text-lg font-black text-slate-950 group-hover:text-sky-800 transition mb-2">{title}</h3>
              <p class="text-sm text-slate-700 leading-relaxed">{desc}</p>
            </div>
          </div>
          <div class="px-6 pb-5 pt-2 flex items-center justify-between border-t border-slate-100">
            <a href="{link}" class="text-sm font-extrabold text-sky-700 hover:text-sky-900 transition">{link_lbl} ←</a>
            <a href="tel:{PHONE}" class="text-xs font-black text-slate-950 bg-amber-400 hover:bg-amber-300 px-3.5 py-1.5 rounded-lg transition">اطلب الآن</a>
          </div>
        </article>""")

    steps = [
        ("01", "اتصال + تحديد GPS فوري", f"اتصل بـ {PHONE} أو أرسل اللوكيشن واتساب مع ذكر نوع المركبة لنحدد أنسب سطحة."),
        ("02", "فرز أقرب نقطة ارتكاز", "تنطلق أقرب وحدة متمركزة عند مخرجك أو المحور المجاور لتصلك خلال 15 إلى 20 دقيقة."),
        ("03", "تأمين الطريق والرفع الهيدروليك", "وضع أقماع الإضاءة، خفض السطحة بزاوية 11°، وشد العجلات الأربع بأحزمة قماش ناعمة."),
        ("04", "التوصيل بسعر متفق ومسبق", "تسليم السيارة لورشتك أو التوكيل بالسعر المحدد هاتفياً بدون إكراميات إجبارية."),
    ]
    steps_html = [
        f"""        <div class="elsaeed-step-node bg-navy-850 border border-sky-500/25 rounded-2xl p-6 flex flex-col justify-between">
          <div>
            <div class="flex items-center justify-between mb-4">
              <span class="inline-flex items-center justify-center w-12 h-12 rounded-xl bg-amber-400 text-slate-950 font-black text-xl shadow">{n}</span>
              <span class="text-xs font-bold text-sky-300 bg-sky-500/10 border border-sky-400/25 px-3 py-1 rounded-full">مسار موثق</span>
            </div>
            <h3 class="text-lg font-extrabold text-white mb-2">{t}</h3>
            <p class="text-sm text-slate-300 leading-relaxed">{d}</p>
          </div>
        </div>"""
        for n, t, d in steps
    ]

    corridors_1 = [
        ("الطريق الدائري و26 يوليو", "10-15 د", "/assets/images/cards/winch-highway-patrol.webp", "/blog/winch-daeri-cairo.html", "دليل أعطال الدائري"),
        ("التجمع الخامس والتسعين", "12-18 د", "/assets/images/cards/winch-luxury-car-flatbed.webp", "/blog/winch-tagamoa-new-cairo.html", "تغطية القاهرة الجديدة"),
        ("مدينة نصر ومصر الجديدة", "10-15 د", "/assets/images/cards/winch-red-truck-patrol.webp", "/blog/winch-nasr-city.html", "شرق القاهرة والمطار"),
        ("المعادي والأوتوستراد", "12-15 د", "/assets/images/cards/winch-night-pickup.webp", "/blog/winch-maadi.html", "الكورنيش ودجلة"),
        ("العاصمة الإدارية وبن زايد", "15-22 د", "/assets/images/cards/winch-hero-fleet.webp", "/blog/winch-new-capital.html", "محور بن زايد والأوسطي"),
        ("الرحاب ومدينتي والمستقبل", "14-18 د", "/assets/images/cards/winch-cupra-safe-loading.webp", "/blog/winch-rehab-madinaty.html", "طريق السويس الجديد"),
        ("وسط البلد والزمالك والدقي", "12-15 د", "/assets/images/cards/winch-caravan-transport.webp", "/blog/winch-downtown-cairo.html", "قلب العاصمة والكباري"),
        ("الشروق وهليوبوليس وبدر", "15-20 د", "/assets/images/cards/winch-porsche-highway.webp", "/blog/winch-shorouk-badr.html", "محور بدر والروبيكي"),
    ]
    corridors_2 = [
        ("الشيخ زايد ومدينة 6 أكتوبر", "12-18 د", "/assets/images/cards/winch-porsche-towing.webp", "/blog/winch-sheikh-zayed-6-october.html", "دهشور والواحات"),
        ("الجيزة والهرم وفيصل", "10-15 د", "/assets/images/cards/winch-heavy-equipment.webp", "/blog/winch-giza-haram.html", "أحياء غرب النيل"),
        ("حدائق الأهرام والمتحف الكبير", "12-16 د", "/assets/images/cards/winch-red-truck-heavy.webp", "/blog/winch-hadayek-ahram.html", "البوابات وطريق الفيوم"),
        ("ونش مرسيدس وBMW VIP", "12-15 د", "/assets/images/cards/winch-night-supercar.webp", "/blog/winch-bmw-flatbed-egypt.html", "أوناش هيدروليك مبطنة"),
        ("إنقاذ السيارات الكهربائية EV", "14-16 د", "/assets/images/cards/s3.webp", "/blog/winch-electric-cars-ev.html", "بروتوكول البطاريات السفلية"),
        ("طريق الإسكندرية الصحراوي", "18-25 د", "/assets/images/cards/winch-rescue-cairo-2.webp", "/blog/winch-alex-desert-road.html", "أبو رواش ووادي النطرون"),
        ("العلمين والساحل الشمالي", "شحن يومي", "/assets/images/cards/winch-caterpillar-loader.webp", "/blog/winch-el-alamein-north-coast.html", "نقل بالسطحة ذهاب وعودة"),
        ("شبرا وبنها الطريق الزراعي", "12-18 د", "/assets/images/cards/s1.webp", "/blog/winch-shobra.html", "شبرا الخيمة والطريق الحر"),
    ]

    def _render_cards(lst):
        out = []
        for ct, eta, ci, ch, cs in lst:
            out.append(f"""          <a href="{ch}" class="snap-start shrink-0 w-72 bg-navy-900 border border-slate-700/80 hover:border-amber-400 rounded-2xl overflow-hidden transition group block shadow-md">
            <div class="relative aspect-[16/10] bg-slate-950 overflow-hidden">
              <img src="{ci}" alt="ونش إنقاذ السعيد في {ct}" width="420" height="262" loading="lazy" class="w-full h-full object-cover group-hover:scale-105 transition duration-300">
              <span class="absolute top-3 right-3 px-2.5 py-1 rounded-lg bg-amber-400 text-slate-950 text-xs font-black shadow">{eta}</span>
            </div>
            <div class="p-4">
              <h3 class="text-base font-extrabold text-white group-hover:text-amber-400 transition mb-1">{ct}</h3>
              <p class="text-xs text-sky-400 font-bold">{cs} ←</p>
            </div>
          </a>""")
        return "".join(out)

    videos_home = [
        ("الفيلم التعريفي لأسطول السعيد", "جولة تعريفية بإمكانيات أسطول أوناش السعيد الهيدروليكية.", "/assets/images/poster_elsaeed_ai_promo.webp", "/videos/winch-elsaeed-ai-promo.html", "1:10 د"),
        ("عملية سحب ورفع احترافية", "توثيق ميداني لرفع سيارة وتأمين عجلاتها بدون احتكاك.", "/assets/images/poster_elsaeed_action.webp", "/videos/winch-elsaeed-towing-action.html", "0:39 د"),
        ("تأمين عطل على الطريق السريع", "تطبيق معايير السلامة وتأمين المسار عند سحب المركبة.", "/assets/images/poster_elsaeed_highway.webp", "/videos/winch-elsaeed-highway-rescue.html", "2:08 د"),
        ("انطلاق سريع خلال دقائق", "سرعة التحرك والاستجابة من أقرب نقطة تمركز للونش.", "/assets/images/poster_elsaeed_dispatch.webp", "/videos/winch-elsaeed-rapid-dispatch.html", "1:26 د"),
    ]
    video_cards_html = [
        f"""        <a href="{vh}" class="kinetic-card bg-white rounded-2xl border border-slate-200 overflow-hidden shadow-sm block group">
          <div class="relative aspect-video bg-slate-900 overflow-hidden">
            <img src="{vi}" alt="{vt}" width="640" height="360" loading="lazy" class="w-full h-full object-cover object-top group-hover:scale-105 transition duration-300">
            <div class="absolute inset-0 bg-slate-950/30 flex items-center justify-center">
              <span class="w-12 h-12 rounded-full bg-amber-400 text-slate-950 flex items-center justify-center font-black shadow-lg text-lg group-hover:scale-110 transition" aria-hidden="true">▶</span>
            </div>
            <span class="absolute bottom-2.5 left-2.5 px-2.5 py-0.5 rounded bg-navy-950/90 text-white text-xs font-bold">{vdur}</span>
          </div>
          <div class="p-4">
            <h3 class="text-base font-extrabold text-slate-950 group-hover:text-sky-700 transition mb-1">{vt}</h3>
            <p class="text-xs text-slate-600 leading-relaxed">{vd}</p>
          </div>
        </a>"""
        for vt, vd, vi, vh, vdur in videos_home
    ]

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
    gallery_html = [
        f"""        <figure class="kinetic-card rounded-2xl overflow-hidden border border-slate-200 bg-white shadow-sm group">
          <div class="overflow-hidden bg-slate-900">
            <img src="{gi}" alt="{ga}" width="420" height="262" loading="lazy" class="w-full aspect-[16/10] object-cover group-hover:scale-105 transition duration-500">
          </div>
          <figcaption class="px-4 py-3 text-xs font-extrabold text-slate-800">{ga}</figcaption>
        </figure>"""
        for gi, ga in gallery_items
    ]

    zone_links = [
        ("التجمع الخامس", "/blog/winch-tagamoa-new-cairo.html"),
        ("الشيخ زايد", "/blog/winch-sheikh-zayed-6-october.html"),
        ("6 أكتوبر والواحات", "/blog/winch-october-mall-masr-wahat.html"),
        ("مدينة نصر", "/blog/winch-nasr-city.html"),
        ("مصر الجديدة والمطار", "/blog/winch-heliopolis-masr-gedida.html"),
        ("المعادي والأوتوستراد", "/blog/winch-maadi.html"),
        ("المقطم والهضبة", "/blog/winch-mokattam.html"),
        ("الطريق الدائري", "/blog/winch-daeri-cairo.html"),
        ("الهرم وفيصل", "/blog/winch-giza-haram.html"),
        ("وسط البلد والزمالك", "/blog/winch-downtown-cairo.html"),
        ("شبرا والطريق الحر", "/blog/winch-shobra.html"),
        ("العبور والسلام", "/blog/winch-obour-city.html"),
        ("الشروق وبدر", "/blog/winch-shorouk-badr.html"),
        ("مدينتي والرحاب", "/blog/winch-rehab-madinaty.html"),
        ("العاصمة الإدارية", "/blog/winch-new-capital.html"),
        ("طريق السويس", "/blog/winch-suez-road.html"),
        ("الإسكندرية الصحراوي", "/blog/winch-alex-desert-road.html"),
        ("ونش مرسيدس", "/blog/winch-mercedes-benz-cairo.html"),
        ("ونش BMW", "/blog/winch-bmw-flatbed-egypt.html"),
        ("سيارات كهرباء EV", "/blog/winch-electric-cars-ev.html"),
        ("الساحل والعلمين", "/blog/winch-el-alamein-north-coast.html"),
        ("الأوسطي والإقليمي", "/blog/winch-middle-ring-road.html"),
        ("أرخص ونش بمصر", "/blog/ar5as-winch-enqaz-misr.html"),
        ("دليل 269+ مقالاً ←", "/blog/"),
    ]
    zone_pills = [
        f'<a href="{zh}" class="px-3.5 py-2 rounded-xl bg-navy-800 border border-sky-400/25 hover:border-amber-400 hover:text-amber-400 text-xs sm:text-sm font-bold text-slate-100 transition">{zn}</a>'
        for zn, zh in zone_links
    ]

    faq_blocks = [
        f"""        <details{" open" if idx == 0 else ""} class="group bg-white border border-slate-200 rounded-2xl p-5 shadow-sm">
          <summary class="flex items-center justify-between cursor-pointer list-none font-extrabold text-slate-950 text-base">
            <span>{fq}</span>
            <span class="text-sky-700 font-black text-xl group-open:rotate-45 transition-transform inline-block" aria-hidden="true">+</span>
          </summary>
          <p class="mt-3 text-sm text-slate-700 leading-relaxed border-t border-slate-100 pt-3">{fa}</p>
        </details>"""
        for idx, (fq, fa) in enumerate(home_faqs)
    ]

    net_diagram_svg = get_network_hub_diagram_svg()
    hyd_diagram_svg = get_hydraulic_safety_diagram_svg()
    tl_diagram_svg = get_dispatch_timeline_diagram_svg()

    html = f"""{head}
{local_schema}
{web_schema}
{faq_schema}
</head>
<body class="bg-[#060d1a] text-slate-100 antialiased">
{header}

  <main id="main-content" class="pt-16 sm:pt-[68px]">
    <!-- 1. HIGH-IMPACT KINETIC ARCHITECTURAL HERO (BRIGHT FLEET SHOWCASE + ESTIMATOR) -->
    <section class="relative overflow-hidden bg-[#060d1a] py-10 lg:py-16 border-b border-sky-500/25">
      <div class="absolute inset-0 bg-[radial-gradient(ellipse_at_top_right,rgba(14,165,233,0.18),transparent_55%),radial-gradient(ellipse_at_bottom_left,rgba(245,158,11,0.12),transparent_50%)] pointer-events-none" aria-hidden="true"></div>

      <div class="relative z-10 max-w-7xl mx-auto px-4 grid grid-cols-1 lg:grid-cols-12 gap-6 lg:gap-8 items-start">
        <!-- 1. VIVID FRAMED FLEET IMAGE (1st on Mobile for instant Hero LCP, Top-Left on Desktop RTL grid!) -->
        <div class="lg:col-span-6 lg:col-start-7 lg:row-start-1">
          <div class="relative rounded-3xl overflow-hidden border-2 border-sky-400/40 shadow-2xl bg-navy-900">
            <picture>
              <source media="(max-width: 767px)" srcset="/assets/images/hero-bg-mobile.webp" width="560" height="315">
              <img src="/assets/images/hero-bg-pro.webp" alt="أسطول أوناش السعيد الهيدروليكية في القاهرة والجيزة جاهز للانطلاق" width="900" height="506" fetchpriority="high" decoding="sync" class="w-full aspect-[16/9] object-cover">
            </picture>
            <div class="absolute inset-x-0 bottom-0 bg-gradient-to-t from-navy-950/95 via-navy-950/70 to-transparent px-4 py-2.5 flex items-center justify-between gap-2">
              <span class="text-xs sm:text-sm font-black text-white">أسطول السعيد — جاهزية 24 ساعة في القاهرة والجيزة</span>
              <span class="px-2.5 py-1 rounded-lg bg-amber-400 text-slate-950 text-xs font-black shrink-0" dir="ltr">{PHONE}</span>
            </div>
          </div>
        </div>

        <!-- 2. HEADLINE, LOGO & PRIMARY CTAs (2nd on Mobile directly under truck row, Full Right Column on Desktop RTL!) -->
        <div class="lg:col-span-6 lg:col-start-1 lg:row-start-1 lg:row-span-2 space-y-4 sm:space-y-5">
          <div class="inline-flex items-center gap-2.5 px-3.5 py-1.5 rounded-full bg-sky-500/15 border border-sky-400/40 text-sky-300 text-xs sm:text-sm font-extrabold">
            <span class="inline-flex rounded-full h-2.5 w-2.5 bg-emerald-400" aria-hidden="true"></span>
            <span>نقاط ارتكاز نشطة الآن — الوصول خلال 15 إلى 20 دقيقة</span>
          </div>

          <div class="flex items-center gap-3.5">
            <img src="/assets/images/logo_sm.webp" alt="درع ونش إنقاذ السعيد" width="56" height="56" class="w-12 h-12 sm:w-16 sm:h-16 rounded-2xl border-2 border-amber-400/60 shadow-xl shrink-0">
            <div>
              <span class="block text-xs font-extrabold text-amber-400 uppercase">الخدمة الرسمية المباشرة بدون وسطاء</span>
              <p class="text-sm sm:text-base font-black text-white m-0">{BRAND_NAME} — طوارئ مصر 24/7</p>
            </div>
          </div>

          <h1 class="text-2xl sm:text-4xl lg:text-5xl font-black text-white leading-snug">
            أقرب <span class="word-accent-gold">ونش إنقاذ سيارات</span> بمصر بسطحات <span class="word-accent-cyan">هيدروليك 11°</span> من السعيد
          </h1>

          <p class="text-sm sm:text-lg text-slate-200 leading-relaxed">
            تعطلت سيارتك على الدائري أو في أحياء القاهرة والجيزة؟ فريق <strong>{BRAND_NAME}</strong> يوجه لك أقرب سطحة مجهزة فوراً لحماية الفتيس الأوتوماتيك والبطارية السفلية بتسعير نهائي دون إكراميات على
            <a href="tel:{PHONE}" class="text-amber-400 font-black underline underline-offset-4" dir="ltr">{PHONE}</a>.
          </p>

          <div class="flex flex-wrap gap-3 pt-1">
            <a href="tel:{PHONE}" class="btn-shimmer inline-flex items-center justify-center gap-2.5 px-5 sm:px-6 py-3.5 sm:py-4 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-sm sm:text-base shadow-xl transition min-h-[48px]">
              {SVG_PHONE}
              <span>اتصل فوراً: <span dir="ltr">{PHONE}</span></span>
            </a>
            <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center justify-center gap-2.5 px-5 sm:px-6 py-3.5 sm:py-4 rounded-xl bg-emerald-700 hover:bg-emerald-600 text-white font-black text-sm sm:text-base shadow-xl transition min-h-[48px]">
              {SVG_WA}
              <span>إرسال اللوكيشن GPS</span>
            </a>
          </div>

          <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-2">
            <div class="bg-navy-900/90 border border-sky-500/25 rounded-xl p-3 text-center">
              <span class="block text-lg sm:text-xl font-black text-amber-400">15 د</span>
              <span class="text-xs font-bold text-slate-300">متوسط الوصول</span>
            </div>
            <div class="bg-navy-900/90 border border-sky-500/25 rounded-xl p-3 text-center">
              <span class="block text-lg sm:text-xl font-black text-sky-400">+269</span>
              <span class="text-xs font-bold text-slate-300">دليل منطقة وسيارة</span>
            </div>
            <div class="bg-navy-900/90 border border-sky-500/25 rounded-xl p-3 text-center">
              <span class="block text-lg sm:text-xl font-black text-amber-400">11° فلات</span>
              <span class="text-xs font-bold text-slate-300">نزول هيدروليك كامل</span>
            </div>
            <div class="bg-navy-900/90 border border-sky-500/25 rounded-xl p-3 text-center">
              <span class="block text-lg sm:text-xl font-black text-emerald-400">0% خفية</span>
              <span class="text-xs font-bold text-slate-300">بلا إكراميات إجبارية</span>
            </div>
          </div>
        </div>

        <!-- 3. INTERACTIVE ROUTE & FARE CALCULATOR (3rd on Mobile, cleanly nested beneath Fleet Image on Desktop!) -->
        <div class="lg:col-span-6 lg:col-start-7 lg:row-start-2">
          <div id="calc-form" class="bg-navy-900/95 border border-sky-400/35 rounded-2xl p-5 shadow-2xl space-y-3">
            <div class="flex items-center justify-between border-b border-slate-800 pb-2.5">
              <div>
                <h2 class="text-base sm:text-lg font-black text-white">حاسبة وقت الوصول والتكلفة الفورية</h2>
                <p class="text-xs text-sky-400 font-bold">اختر نطاقك ونوع المركبة لتظهر النتيجة فوراً</p>
              </div>
              <span class="px-2.5 py-1 rounded-lg bg-sky-500/15 border border-sky-400/35 text-sky-300 text-xs font-black">تفاعلي</span>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-3 gap-2.5">
              <div>
                <label for="calc-zone" class="block text-[11px] font-bold text-slate-300 mb-1">المنطقة</label>
                <select id="calc-zone" class="w-full h-[38px] px-3 py-1.5 rounded-xl bg-navy-950 border border-slate-700 text-white text-xs sm:text-sm font-bold focus:outline-none focus:border-sky-400">
                  <option value="cairo-center" data-eta="12 - 16 دقيقة">وسط البلد والزمالك</option>
                  <option value="daeri" data-eta="10 - 15 دقيقة">الدائري و26 يوليو</option>
                  <option value="new-cairo" data-eta="12 - 18 دقيقة">التجمع الخامس</option>
                  <option value="october-zayed" data-eta="12 - 18 دقيقة">الشيخ زايد وأكتوبر</option>
                  <option value="east-cairo" data-eta="10 - 15 دقيقة">مدينة نصر والنزهة</option>
                  <option value="south-cairo" data-eta="12 - 16 دقيقة">المعادي والمقطم</option>
                  <option value="highways" data-eta="18 - 25 دقيقة">الطرق الصحراوية</option>
                </select>
              </div>
              <div>
                <label for="calc-vehicle" class="block text-[11px] font-bold text-slate-300 mb-1">فئة المركبة</label>
                <select id="calc-vehicle" class="w-full h-[38px] px-3 py-1.5 rounded-xl bg-navy-950 border border-slate-700 text-white text-xs sm:text-sm font-bold focus:outline-none focus:border-sky-400">
                  <option value="500">ملاكي / سيدان</option>
                  <option value="650">دفع رباعي SUV</option>
                  <option value="750">فارهة / كهرباء EV</option>
                  <option value="800">فان / حوادث خاصة</option>
                </select>
              </div>
              <div>
                <label for="calc-distance" class="block text-[11px] font-bold text-slate-300 mb-1">المسافة</label>
                <select id="calc-distance" class="w-full h-[38px] px-3 py-1.5 rounded-xl bg-navy-950 border border-slate-700 text-white text-xs sm:text-sm font-bold focus:outline-none focus:border-sky-400">
                  <option value="0">حتى 15 كم</option>
                  <option value="250">15 – 35 كم</option>
                  <option value="650">مسافة ممتدة</option>
                </select>
              </div>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-12 gap-2.5 items-center bg-navy-950 border border-slate-800 rounded-xl p-3">
              <div class="sm:col-span-3">
                <span class="block text-[11px] font-bold text-slate-400">زمن الوصول</span>
                <span id="calc-eta-result" class="text-sm font-black text-sky-400">12 - 16 دقيقة</span>
              </div>
              <div class="sm:col-span-4">
                <span class="block text-[11px] font-bold text-slate-400">التقدير المبدئي</span>
                <span id="calc-price-result" class="text-sm font-black text-amber-400">500 - 680 ج.م</span>
              </div>
              <div class="sm:col-span-5 grid grid-cols-2 gap-2">
                <button id="calc-submit-btn" type="button" class="px-3 py-2.5 rounded-lg bg-sky-700 hover:bg-sky-600 text-white font-black text-xs transition">احسب الآن</button>
                <a id="calc-wa-link" href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="px-3 py-2.5 rounded-lg bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-xs text-center transition">تأكيد واتساب</a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 2. INTERACTIVE COVERAGE RADIAL DIAGRAM (DIAGRAM 1) -->
    <section class="reveal-item bg-[#071121] py-14 border-b border-sky-500/20">
      <div class="max-w-7xl mx-auto px-4">
        <div class="text-center max-w-3xl mx-auto mb-8">
          <span class="inline-block px-3 py-1 rounded-full bg-sky-500/15 border border-sky-400/35 text-sky-300 text-xs font-extrabold mb-2">مخطط شبكة التغطية الذكية</span>
          <h2 class="text-2xl sm:text-3xl font-black text-white mb-2">كيف تحيط أوناش <span class="word-accent-gold">السعيد</span> بمداخل القاهرة والجيزة؟</h2>
          <p class="text-sm sm:text-base text-slate-300">شبكة ارتكاز مترابطة عبر 8 محاور رئيسية تضمن خروج الوحدة من أقرب مطلع إليك دون انتظار قدوم ونش من خارج النطاق.</p>
        </div>
        {net_diagram_svg}
      </div>
    </section>

    <!-- 3. INTERACTIVE VEHICLE CLASS SWITCHER + HYDRAULIC ENGINEERING DIAGRAM (DIAGRAM 2) -->
    <section class="reveal-item bg-slate-50 text-slate-900 py-14">
      <div class="max-w-7xl mx-auto px-4 space-y-10">
        <div>
          <div class="text-center max-w-3xl mx-auto mb-6">
            <span class="inline-block px-3 py-1 rounded-full bg-amber-100 text-amber-900 text-xs font-extrabold mb-2">اختر نوع سيارتك لمعاينة التجهيز المناسب</span>
            <h2 class="text-2xl sm:text-3xl font-black text-slate-950 mb-2">تجهيزات متخصصة لكل فئة سيارة من الملاكي للكهربائية EV</h2>
          </div>

          <div role="tablist" aria-label="فئات السيارات المدعومة" class="flex flex-wrap justify-center gap-2.5 mb-6">
            {"".join(vtab_buttons)}
          </div>

          <div>
            {"".join(vtab_panels)}
          </div>
        </div>

        <div class="pt-4">
          <div class="text-center max-w-2xl mx-auto mb-6">
            <span class="inline-block px-3 py-1 rounded-full bg-sky-100 text-sky-900 text-xs font-extrabold mb-2">مقارنة هندسية مرئية</span>
            <h2 class="text-xl sm:text-2xl font-black text-slate-950">لماذا يفضل السائقون سطحة السعيد 11° على السحب التقليدي؟</h2>
          </div>
          {hyd_diagram_svg}
        </div>
      </div>
    </section>

    <!-- 4. KINETIC SERVICE BENTO MATRIX -->
    <section class="reveal-item bg-white text-slate-900 py-14 border-t border-slate-200">
      <div class="max-w-7xl mx-auto px-4">
        <div class="flex flex-col md:flex-row md:items-end justify-between gap-4 mb-10">
          <div>
            <span class="inline-block px-3 py-1 rounded-full bg-sky-100 text-sky-800 text-xs font-extrabold mb-2">خدمات الإنقاذ على مدار الساعة</span>
            <h2 class="text-2xl sm:text-3xl font-black text-slate-950">باقات وحلول نقل السيارات في القاهرة والجيزة والمحافظات</h2>
          </div>
          <a href="/services.html" class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-navy-900 text-white hover:bg-navy-800 font-bold text-sm transition shrink-0">
            كافة تفاصيل الخدمات ←
          </a>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {"".join(bento_html)}
        </div>
      </div>
    </section>

    <!-- 5. SEQUENCE PIPELINE DIAGRAM (DIAGRAM 3) + 4-STEP KINETIC TRACK -->
    <section class="reveal-item bg-navy-900 text-white py-14 border-y border-sky-500/20">
      <div class="max-w-7xl mx-auto px-4 space-y-8">
        <div class="text-center max-w-2xl mx-auto">
          <span class="inline-block px-3 py-1 rounded-full bg-amber-400/15 border border-amber-400/35 text-amber-300 text-xs font-extrabold mb-2">انضباط تشغيلي 100%</span>
          <h2 class="text-2xl sm:text-3xl font-black text-white mb-2">مسار إنقاذ السيارة خطوة بخطوة مع <span class="word-accent-gold">ونش السعيد</span></h2>
          <p class="text-sm sm:text-base text-slate-300">منظومة واضحة تبدأ بتحديد الموقع وتنتهي باستلام السيارة أمام مركز الخدمة دون أي مصاريف خفية.</p>
        </div>

        {tl_diagram_svg}

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-5">
          {"".join(steps_html)}
        </div>
      </div>
    </section>

    <!-- 6. GPU-COMPOSITED DUAL CORRIDOR CAROUSELS (+269 ARTICLES) -->
    <section class="bg-[#060d1a] text-white py-14 border-b border-slate-800">
      <div class="max-w-7xl mx-auto px-4 space-y-6">
        <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4">
          <div>
            <span class="text-xs font-extrabold text-sky-400 block mb-1">موسوعة التغطية الأكبر بمصر — 269+ مقالاً ودليلاً مفصلاً</span>
            <h2 class="text-2xl sm:text-3xl font-black text-white">أدلة الأحياء، المحاور السريعة، وأنواع السيارات</h2>
          </div>
          <a href="/blog/" class="btn-shimmer inline-flex items-center gap-2 px-5 py-3 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-sm transition shrink-0">
            تصفح الموسوعة الكاملة (+269 دليلاً) ←
          </a>
        </div>

        <div id="corridor-wrap-1" class="glide-wrap no-scrollbar overflow-x-auto lg:overflow-hidden cursor-grab active:cursor-grabbing pb-2">
          <div class="glide-track-fwd flex gap-4 w-max">
            {_render_cards(corridors_1)}
          </div>
        </div>

        <div id="corridor-wrap-2" class="glide-wrap no-scrollbar overflow-x-auto lg:overflow-hidden cursor-grab active:cursor-grabbing pb-2">
          <div class="glide-track-rev flex gap-4 w-max">
            {_render_cards(corridors_2)}
          </div>
        </div>
      </div>
    </section>

    <!-- 7. FIELD VIDEO PROOF -->
    <section class="reveal-item bg-slate-100 text-slate-900 py-14">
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

    <!-- 8. FLEET & CAIRO LANDMARKS GALLERY -->
    <section class="reveal-item bg-white text-slate-900 py-14 border-t border-slate-200">
      <div class="max-w-7xl mx-auto px-4">
        <div class="text-center max-w-2xl mx-auto mb-10">
          <h2 class="text-2xl sm:text-3xl font-black text-slate-950 mb-2">لقطات ميدانية لأسطول السعيد في قلب القاهرة والمحاور</h2>
          <p class="text-sm text-slate-600">صور واقعية لعمليات نقل سيارات الملاكي والرياضية في الزمالك والقلعة والدائري والطرق الصحراوية.</p>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {"".join(gallery_html)}
        </div>
      </div>
    </section>

    <!-- 9. COVERAGE HUBS + QUICK DISPATCH FORM -->
    <section class="reveal-item bg-navy-900 text-white py-14 border-t border-sky-500/20">
      <div class="max-w-7xl mx-auto px-4 grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        <div class="lg:col-span-7 space-y-5">
          <span class="inline-block px-3 py-1 rounded-full bg-sky-500/15 border border-sky-400/35 text-sky-300 text-xs font-extrabold">خريطة انتشار شاملة</span>
          <h2 class="text-2xl sm:text-3xl font-black text-white">انتقل مباشرة لدليل منطقتك أو ماركة سيارتك</h2>
          <p class="text-sm sm:text-base text-slate-300 leading-relaxed">
            وفرنا أكثر من <strong>269 دليلاً متخصصاً</strong> لكل حي ومحور وطراز سيارة؛ اطلع على <a href="/coverage.html" class="text-amber-400 font-bold underline">صفحة التغطية الكاملة</a> و<a href="/pricing.html" class="text-sky-400 font-bold underline">دليل التسعير الواضح</a>.
          </p>
          <div class="flex flex-wrap gap-2.5 pt-2">
            {"".join(zone_pills)}
          </div>
        </div>

        <div class="lg:col-span-5 bg-navy-950 border border-sky-400/35 rounded-2xl p-6 shadow-2xl">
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

    <!-- 10. TESTIMONIALS & INTERACTIVE FAQ ACCORDION -->
    <section class="reveal-item bg-slate-50 text-slate-900 py-14">
      <div class="max-w-7xl mx-auto px-4 grid grid-cols-1 lg:grid-cols-12 gap-8">
        <div class="lg:col-span-5 space-y-4">
          <span class="inline-block px-3 py-1 rounded-full bg-amber-100 text-amber-900 text-xs font-extrabold">تجارب موثقة للعملاء</span>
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
    print("Built dynamic V2 Site 2.0 Homepage: index.html")


if __name__ == "__main__":
    build_homepage()
