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
    get_hydraulic_infographic_card,
    get_radar_network_infographic_card,
    get_rescue_flow_cards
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

    # Interactive Vehicle Class Spec Switcher Data (Daylight Pearl Theme)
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
            "الكهربائية والهايبرد EV",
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
            "px-4 py-2.5 rounded-xl text-xs sm:text-sm font-black bg-sky-700 text-white border border-sky-700 shadow-md transition"
            if is_first else
            "px-4 py-2.5 rounded-xl text-xs sm:text-sm font-extrabold bg-white text-slate-700 border border-slate-200 hover:border-sky-500 hover:text-sky-700 transition"
        )
        vtab_buttons.append(
            f'<button type="button" data-vtab="{tid}" role="tab" aria-selected="{"true" if is_first else "false"}" class="{b_cls}">{tlbl}</button>'
        )
        vtab_panels.append(f"""        <div data-vpanel="{tid}" class="{"block" if is_first else "hidden"} glass-pearl rounded-3xl overflow-hidden">
          <div class="grid grid-cols-1 lg:grid-cols-12 gap-0 items-center">
            <div class="lg:col-span-6 aspect-[16/10] bg-slate-100 overflow-hidden">
              <img src="{timg}" alt="{talt}" width="560" height="350" loading="lazy" class="w-full h-full object-cover">
            </div>
            <div class="lg:col-span-6 p-6 sm:p-8 space-y-4">
              <span class="inline-block px-3 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-800 text-xs font-black">بروتوكول مخصص لفئة: {tlbl}</span>
              <h3 class="text-xl sm:text-2xl font-black text-slate-950">{tlbl} — رفع هيدروليكي بلا مخاطرة</h3>
              <p class="text-sm sm:text-base text-slate-700 leading-relaxed">{tdesc}</p>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-1">
                <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs font-extrabold text-slate-900">✓ {tsp1}</div>
                <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 text-xs font-extrabold text-slate-900">✓ {tsp2}</div>
              </div>
              <div class="flex flex-wrap gap-3 pt-2">
                <a href="tel:{PHONE}" class="btn-shimmer px-5 py-3 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-xs sm:text-sm transition">اطلب سطحة الآن: <span dir="ltr">{PHONE}</span></a>
                <a href="{tlink}" class="px-5 py-3 rounded-xl bg-sky-700 hover:bg-sky-600 text-white font-bold text-xs sm:text-sm transition">قراءة الدليل التفصيلي ←</a>
              </div>
            </div>
          </div>
        </div>""")

    # 3D Interactive Flip Cards Data (Crisp White Pearl Front -> Clean Sky-Ice Photo Spec Back on Desktop, Stacked on Mobile)
    icon_beacon = '<svg class="w-7 h-7" fill="none" stroke="currentColor" stroke-width="1.9" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M12 3v2m6.364 1.636l-1.414 1.414M5.636 6.636L7.05 8.05M8 14a4 4 0 018 0v4H8v-4zm-2 4h12v2H6v-2z"/></svg>'
    icon_shield = '<svg class="w-7 h-7" fill="none" stroke="currentColor" stroke-width="1.9" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M12 3l7 4v5c0 4.5-3 8.4-7 9.9-4-1.5-7-5.4-7-9.9V7l7-4zm-2 9l2 2 4-4"/></svg>'
    icon_highway = '<svg class="w-7 h-7" fill="none" stroke="currentColor" stroke-width="1.9" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M5 20L9 4m10 16L15 4m-3 3v3m0 4v3"/></svg>'
    icon_winch = '<svg class="w-7 h-7" fill="none" stroke="currentColor" stroke-width="1.9" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M3 16h12l3-4h3v4h-2a2 2 0 11-4 0H9a2 2 0 11-4 0H3v-4l3-5h7l2 5"/></svg>'
    icon_map = '<svg class="w-7 h-7" fill="none" stroke="currentColor" stroke-width="1.9" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M9 20l-5-2.5V5l5 2.5m0 12.5l6-3m-6 3V7.5m6 9.5l5 2.5V7l-5-2.5m0 12.5V4.5m0 0L9 7.5"/></svg>'
    icon_bolt = '<svg class="w-7 h-7" fill="none" stroke="currentColor" stroke-width="1.9" viewBox="0 0 24 24" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="M13 2L4 14h7l-1 8 9-12h-7l1-8z"/></svg>'

    services_flip_spec = [
        (
            "إنقاذ أعطال وسط القاهرة والجيزة",
            "وصول خلال 12-15 دقيقة في الزمالك والدقي والتحرير والهرم بأوناش مرنة تناور الشوارع الحيوية.",
            "تغطية مركزة لميادين التحرير، الزمالك، الدقي، المهندسين، والهرم بأوناش مرنة تناور في الشوارع المزدحمة والأنفاق.",
            "/assets/images/cards/winch-caravan-transport.webp",
            "سيارة محملة على ونش السعيد أمام برج القاهرة",
            "/blog/winch-downtown-cairo.html",
            "تفاصيل التغطية",
            icon_beacon,
            "الأسرع بالمدينة"
        ),
        (
            "سطحة هيدروليك 11° للفارهة والـ EV",
            "نزول مسطح بزاوية 11 درجة مع وسادات مطاطية لعزل الإكصدامات والبطاريات السفلية تماماً.",
            "تحميل مائل بزاوية 11 درجة مع وسادات مطاطية مخصصة للسيارات الرياضية والكهربائية دون خدش الشاسيه.",
            "/assets/images/cards/winch-porsche-highway.webp",
            "نقل سيارة رياضية بيضاء على سطحة هيدروليك",
            "/blog/winch-luxury-sports-cars.html",
            "مواصفات السطحة",
            icon_shield,
            "حماية فارهة"
        ),
        (
            "طوارئ الدائري والمحاور السريعة",
            "تمركز حي عند مطالع الدائري ومحور 26 يوليو والأوتوستراد مع تأمين ليلي بالأقماع المضيئة.",
            "تأمين فوري بالأقماع والإضاءة التحذيرية على الطريق الدائري ومحور 26 يوليو والأوتوستراد.",
            "/assets/images/cards/winch-highway-patrol.webp",
            "ونش السعيد على الطريق الدائري بالقاهرة",
            "/blog/winch-daeri-cairo.html",
            "نقاط الدائري",
            icon_highway,
            "ارتكاز دائري 24/7"
        ),
        (
            "انتشال الحوادث والبدرومات والرمال",
            "وايرات عزم فائق وزلاجات عجل لاستخراج السيارات العالقة بالمنحدرات والجراجات السفلية.",
            "روافع وينش عالية العزم وبكرات توجيه لاستخراج السيارات من الجراجات المنحدرة ومنحدرات المقطم.",
            "/assets/images/cards/winch-red-truck-heavy.webp",
            "انتشال سيارة متضررة بأمان على ونش السعيد",
            "/blog/winch-basement-garage-extraction.html",
            "خدمة الانتشال",
            icon_winch,
            "عزم استخراج ثقيل"
        ),
        (
            "نقل السيارات الزيرو بين المحافظات",
            "شحن مؤمن من المعارض والموانئ للإسكندرية والدلتا والسويس والصعيد بخصومات تصل لـ 20%.",
            "نقل آمن للسيارات الجديدة من المعارض والموانئ إلى الإسكندرية والدلتا والسويس والصعيد بخصومات 20%.",
            "/assets/images/cards/s3.webp",
            "شحن سيارة زيرو ليلاً أمام معرض سيارات",
            "/blog/winch-zero-car-showroom-delivery.html",
            "عروض المحافظات",
            icon_map,
            "خصم 20% للسفر"
        ),
        (
            "دعم البطارية والفتيس الأوتوماتيك",
            "فك تعشيق الجيربوكس بالطوارئ وشحن البطارية الميداني قبل الرفع الآمن بأحزمة الإطارات.",
            "فحص مبدئي لأعطال البطارية وإزالة تعشيق الجيربوكس الأوتوماتيك بالطوارئ قبل التحميل على السطحة.",
            "/assets/images/cards/s2.webp",
            "فحص سيارة معطلة ليلاً مع تأمين الطريق",
            "/blog/winch-automatic-gearbox-towing.html",
            "حماية الجيربوكس",
            icon_bolt,
            "أمان الفتيس CVT"
        ),
    ]

    flip_cards_html = []
    for title, short_spec, desc, img, alt, link, link_lbl, icon_svg, badge in services_flip_spec:
        flip_cards_html.append(f"""        <article class="flip-stage">
          <div class="flip-inner">
            <!-- FRONT FACE: Pure White Porcelain Card with Sky Accent Ribbon -->
            <div class="flip-face flip-front bg-white border border-slate-200 rounded-3xl overflow-hidden shadow-[0_8px_28px_rgba(15,23,42,0.06)] flex flex-col justify-between text-center items-center">
              <div class="h-1.5 w-full bg-gradient-to-r from-sky-600 via-cyan-500 to-emerald-500" aria-hidden="true"></div>
              <div class="w-full px-6 pt-5 flex items-center justify-between">
                <span class="px-3 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-800 text-[11px] font-black">{badge}</span>
                <span class="hidden lg:inline-flex items-center gap-1 text-[11px] font-bold text-amber-700">مرر للتفاصيل ↻</span>
              </div>

              <div class="px-6 my-4 lg:my-auto flex flex-col items-center">
                <div class="w-16 h-16 rounded-2xl bg-sky-50 border border-sky-200 text-sky-700 flex items-center justify-center shadow-sm mb-4">
                  {icon_svg}
                </div>
                <h3 class="text-lg sm:text-xl font-black text-slate-950 mb-2">{title}</h3>
                <p class="text-xs sm:text-sm text-slate-600 leading-relaxed max-w-xs">{short_spec}</p>
              </div>

              <div class="px-6 pb-5 w-full flex justify-center">
                <span class="hidden lg:inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-slate-100 border border-slate-200 text-slate-800 text-xs font-extrabold">
                  حرك الماوس لمعاينة التنفيذ ←
                </span>
              </div>
            </div>

            <!-- BACK FACE: Clean Ice-Sky Elevation with Fleet Photo & Conversion CTA -->
            <div class="flip-face flip-back rounded-3xl bg-gradient-to-b from-white to-sky-50 border-2 border-sky-500 overflow-hidden shadow-xl flex flex-col justify-between">
              <div>
                <div class="relative aspect-[16/10] bg-slate-100 overflow-hidden">
                  <img src="{img}" alt="{alt}" width="420" height="262" loading="lazy" class="w-full h-full object-cover">
                  <span class="hidden lg:inline-block absolute top-3 right-3 px-2.5 py-1 rounded-lg bg-white/95 border border-sky-200 text-sky-900 text-[11px] font-black shadow">{badge}</span>
                </div>
                <div class="p-5">
                  <h4 class="hidden lg:block text-base font-black text-slate-950 mb-1.5">{title}</h4>
                  <p class="text-xs sm:text-sm text-slate-700 leading-relaxed">{desc}</p>
                </div>
              </div>
              <div class="px-5 pb-5 pt-3 flex items-center justify-between border-t border-sky-200/70">
                <a href="{link}" class="text-xs sm:text-sm font-extrabold text-sky-700 hover:text-sky-900 transition">{link_lbl} ←</a>
                <a href="tel:{PHONE}" class="text-xs font-black text-slate-950 bg-amber-400 hover:bg-amber-300 px-3.5 py-2 rounded-lg transition shadow-sm">اطلب الآن</a>
              </div>
            </div>
          </div>
        </article>""")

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
            out.append(f"""          <a href="{ch}" class="snap-start shrink-0 w-72 bg-white border border-slate-200 hover:border-sky-500 rounded-2xl overflow-hidden transition group block shadow-sm hover:shadow-lg">
            <div class="relative aspect-[16/10] bg-slate-100 overflow-hidden">
              <img src="{ci}" alt="ونش إنقاذ السعيد في {ct}" width="420" height="262" loading="lazy" class="w-full h-full object-cover group-hover:scale-105 transition duration-300">
              <span class="absolute top-3 right-3 px-2.5 py-1 rounded-lg bg-amber-400 text-slate-950 text-xs font-black shadow-sm">{eta}</span>
            </div>
            <div class="p-4">
              <h3 class="text-base font-extrabold text-slate-950 group-hover:text-sky-700 transition mb-1">{ct}</h3>
              <p class="text-xs text-sky-700 font-bold">{cs} ←</p>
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
        f"""        <a href="{vh}" class="glass-pearl rounded-2xl overflow-hidden block group">
          <div class="relative aspect-video bg-slate-100 overflow-hidden">
            <img src="{vi}" alt="{vt}" width="640" height="360" loading="lazy" class="w-full h-full object-cover object-top group-hover:scale-105 transition duration-300">
            <div class="absolute inset-0 bg-slate-900/20 flex items-center justify-center">
              <span class="w-12 h-12 rounded-full bg-amber-400 text-slate-950 flex items-center justify-center font-black shadow-lg text-lg group-hover:scale-110 transition" aria-hidden="true">▶</span>
            </div>
            <span class="absolute bottom-2.5 left-2.5 px-2.5 py-0.5 rounded bg-white/95 border border-slate-200 text-slate-900 text-xs font-extrabold">{vdur}</span>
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
        f"""        <figure class="glass-pearl rounded-2xl overflow-hidden group">
          <div class="overflow-hidden bg-slate-100">
            <img src="{gi}" alt="{ga}" width="420" height="262" loading="lazy" class="w-full aspect-[16/10] object-cover group-hover:scale-105 transition duration-500">
          </div>
          <figcaption class="px-4 py-3 text-xs font-extrabold text-slate-800 border-t border-slate-100">{ga}</figcaption>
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
        f'<a href="{zh}" class="px-3.5 py-2 rounded-xl bg-slate-50 border border-slate-200 hover:border-sky-500 hover:bg-sky-50 hover:text-sky-800 text-xs sm:text-sm font-bold text-slate-800 transition">{zn}</a>'
        for zn, zh in zone_links
    ]

    faq_blocks = [
        f"""        <details{" open" if idx == 0 else ""} class="group bg-white border border-slate-200 hover:border-sky-400 rounded-2xl p-5 shadow-sm transition">
          <summary class="flex items-center justify-between cursor-pointer list-none font-extrabold text-slate-950 text-base">
            <span>{fq}</span>
            <span class="text-sky-700 font-black text-xl group-open:rotate-45 transition-transform inline-block" aria-hidden="true">+</span>
          </summary>
          <p class="mt-3 text-sm text-slate-700 leading-relaxed border-t border-slate-100 pt-3">{fa}</p>
        </details>"""
        for idx, (fq, fa) in enumerate(home_faqs)
    ]

    hydraulic_hud_card = get_hydraulic_infographic_card()
    radar_network_card = get_radar_network_infographic_card()
    rescue_flow_cards = get_rescue_flow_cards()

    html = f"""{head}
{local_schema}
{web_schema}
{faq_schema}
</head>
<body class="bg-[#f8fafc] text-slate-900 antialiased">
{header}

  <main id="main-content" class="pt-16 sm:pt-[68px]">
    <!-- 1. DAYLIGHT PEARL & ROYAL COBALT HERO (SUNLIT SHOWCASE + ISSUE SELECTOR + ESTIMATOR) -->
    <section class="relative overflow-hidden bg-gradient-to-br from-sky-50 via-white to-cyan-50/70 elsaeed-dot-grid pt-5 pb-12 lg:py-14 border-b border-slate-200">
      <div class="relative z-10 max-w-7xl mx-auto px-4 space-y-5">
        <!-- Slim Dispatch Status Ribbon -->
        <div class="hidden sm:flex items-center justify-between gap-4 px-4 py-2 rounded-2xl bg-white/95 border border-sky-200 text-xs font-bold text-slate-700 shadow-sm">
          <div class="flex items-center gap-2.5">
            <span class="inline-flex rounded-full h-2.5 w-2.5 bg-emerald-500" aria-hidden="true"></span>
            <span>نقاط ارتكاز نشطة الآن على الدائري والتجمع وزايد وأكتوبر — متوسط الوصول <strong class="text-sky-800">12 إلى 15 دقيقة</strong></span>
          </div>
          <span class="text-emerald-700 font-black">خدمة مباشرة 24/7 بدون وسطاء</span>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 lg:gap-8 items-start">
          <!-- 1. CRISP FRAMED DAYTIME FLEET IMAGE (1st on Mobile for Instant Above-Fold LCP, Left Column on Desktop RTL!) -->
          <div class="lg:col-span-6 lg:col-start-7 lg:row-start-1">
            <div class="relative rounded-3xl overflow-hidden border-2 border-white shadow-[0_20px_50px_rgba(2,132,199,0.16)] bg-white p-1.5">
              <div class="relative rounded-[20px] overflow-hidden bg-slate-100">
                <picture>
                  <source media="(max-width: 767px)" srcset="/assets/images/hero-bg-mobile.webp" width="560" height="315">
                  <img src="/assets/images/hero-bg-pro.webp" alt="أسطول أوناش السعيد الهيدروليكية في القاهرة والجيزة جاهز للانطلاق" width="900" height="506" fetchpriority="high" decoding="sync" class="w-full aspect-[16/9] object-cover">
                </picture>
                <div class="absolute inset-x-2.5 bottom-2.5 rounded-2xl bg-white/95 backdrop-blur-md border border-slate-200 px-3.5 py-2.5 flex items-center justify-between gap-2 shadow-lg">
                  <span class="text-xs sm:text-sm font-black text-slate-900">أسطول السعيد — هيدروليك 11° مؤمّن بالكامل</span>
                  <span class="px-2.5 py-1 rounded-lg bg-amber-400 text-slate-950 text-xs font-black shrink-0" dir="ltr">{PHONE}</span>
                </div>
              </div>
            </div>
          </div>

          <!-- 2. HEADLINE, LOGO, ISSUE SELECTOR & PRIMARY CTAs (Right Column on Desktop RTL) -->
          <div class="lg:col-span-6 lg:col-start-1 lg:row-start-1 lg:row-span-2 space-y-4">
            <div class="flex items-center gap-3.5">
              <img src="/assets/images/logo_sm.webp" alt="درع ونش إنقاذ السعيد" width="56" height="56" class="w-12 h-12 sm:w-14 sm:h-14 rounded-2xl border border-slate-200 shadow-md shrink-0">
              <div>
                <span class="inline-flex items-center gap-1.5 text-xs font-extrabold text-sky-700">
                  <span class="inline-flex rounded-full h-2 w-2 bg-emerald-500 sm:hidden" aria-hidden="true"></span>
                  غرفة عمليات الطوارئ المركزية — مصر
                </span>
                <p class="text-sm sm:text-base font-black text-slate-950 m-0">{BRAND_NAME} — أوناش فلات بد 24/7</p>
              </div>
            </div>

            <h1 class="text-2xl sm:text-4xl lg:text-[2.75rem] font-black text-slate-950 leading-tight">
              أقرب <span class="word-accent-blue">ونش إنقاذ سيارات</span> بمصر بسطحات <span class="word-accent-amber">هيدروليك 11°</span> من السعيد
            </h1>

            <p class="text-sm sm:text-base text-slate-700 leading-relaxed">
              تعطلت سيارتك على الدائري أو في أحياء القاهرة والجيزة؟ فريق <strong>{BRAND_NAME}</strong> يوجه لك أقرب سطحة مجهزة فوراً لحماية الفتيس الأوتوماتيك والبطارية السفلية بتسعير نهائي دون إكراميات على
              <a href="tel:{PHONE}" class="text-sky-800 font-black underline underline-offset-4" dir="ltr">{PHONE}</a>.
            </p>

            <!-- Hero Quick-Issue Selector Pills -->
            <div class="space-y-1.5">
              <span class="block text-[11px] font-bold text-slate-600">حدد حالتك لتسريع توجيه أقرب ونش:</span>
              <div class="flex flex-wrap gap-2">
                <button type="button" data-issue-pill="عطل مفاجئ بالطريق" data-vehicle-preset="500" data-dist-preset="0" aria-pressed="true" class="px-3 py-1.5 rounded-full text-xs font-black bg-sky-700 text-white border border-sky-700 shadow-sm transition cursor-pointer">عطل مفاجئ</button>
                <button type="button" data-issue-pill="فارهة / كهربائية EV" data-vehicle-preset="750" data-dist-preset="0" aria-pressed="false" class="px-3 py-1.5 rounded-full text-xs font-bold bg-white text-slate-700 border border-slate-200 hover:border-sky-500 hover:text-sky-700 transition cursor-pointer">فارهة / EV</button>
                <button type="button" data-issue-pill="حادث / سحب بدروم" data-vehicle-preset="800" data-dist-preset="0" aria-pressed="false" class="px-3 py-1.5 rounded-full text-xs font-bold bg-white text-slate-700 border border-slate-200 hover:border-sky-500 hover:text-sky-700 transition cursor-pointer">حوادث وبدرومات</button>
                <button type="button" data-issue-pill="بطارية / إطار تالف" data-vehicle-preset="500" data-dist-preset="0" aria-pressed="false" class="px-3 py-1.5 rounded-full text-xs font-bold bg-white text-slate-700 border border-slate-200 hover:border-sky-500 hover:text-sky-700 transition cursor-pointer">بطارية / كاوتش</button>
                <button type="button" data-issue-pill="نقل بين المحافظات" data-vehicle-preset="650" data-dist-preset="650" aria-pressed="false" class="px-3 py-1.5 rounded-full text-xs font-bold bg-white text-slate-700 border border-slate-200 hover:border-sky-500 hover:text-sky-700 transition cursor-pointer">سفر محافظات (-20%)</button>
              </div>
            </div>

            <div class="flex flex-wrap gap-3 pt-1">
              <a href="tel:{PHONE}" class="btn-shimmer inline-flex items-center justify-center gap-2.5 px-5 sm:px-6 py-3.5 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-sm sm:text-base shadow-lg transition min-h-[48px]">
                {SVG_PHONE}
                <span>اتصل فوراً: <span dir="ltr">{PHONE}</span></span>
              </a>
              <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center justify-center gap-2.5 px-5 sm:px-6 py-3.5 rounded-xl bg-emerald-700 hover:bg-emerald-600 text-white font-black text-sm sm:text-base shadow-lg transition min-h-[48px]">
                {SVG_WA}
                <span>إرسال اللوكيشن GPS</span>
              </a>
            </div>

            <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-1">
              <div class="glass-pearl rounded-xl p-3 text-center">
                <span class="block text-lg sm:text-xl font-black text-sky-700">12-15 د</span>
                <span class="text-xs font-bold text-slate-600">متوسط الوصول</span>
              </div>
              <div class="glass-pearl rounded-xl p-3 text-center">
                <span class="block text-lg sm:text-xl font-black text-sky-700">+269</span>
                <span class="text-xs font-bold text-slate-600">دليل منطقة وسيارة</span>
              </div>
              <div class="glass-pearl rounded-xl p-3 text-center">
                <span class="block text-lg sm:text-xl font-black text-amber-700">11° فلات</span>
                <span class="text-xs font-bold text-slate-600">نزول هيدروليك كامل</span>
              </div>
              <div class="glass-pearl rounded-xl p-3 text-center">
                <span class="block text-lg sm:text-xl font-black text-emerald-700">0% خفية</span>
                <span class="text-xs font-bold text-slate-600">بلا إكراميات إجبارية</span>
              </div>
            </div>
          </div>

          <!-- 3. INTERACTIVE ROUTE & FARE CALCULATOR (Left Bottom on Desktop) -->
          <div class="lg:col-span-6 lg:col-start-7 lg:row-start-2">
            <div id="calc-form" class="glass-pearl rounded-2xl p-5 shadow-lg space-y-3">
              <div class="flex items-center justify-between border-b border-slate-100 pb-2.5">
                <div>
                  <h2 class="text-base sm:text-lg font-black text-slate-950">حاسبة وقت الوصول والتكلفة الفورية</h2>
                  <p class="text-xs text-sky-700 font-bold">اختر نطاقك ونوع المركبة لتظهر النتيجة فوراً</p>
                </div>
                <span class="px-2.5 py-1 rounded-lg bg-sky-50 border border-sky-200 text-sky-800 text-xs font-black">تفاعلي</span>
              </div>

              <div class="grid grid-cols-1 sm:grid-cols-3 gap-2.5">
                <div>
                  <label for="calc-zone" class="block text-[11px] font-bold text-slate-700 mb-1">المنطقة</label>
                  <select id="calc-zone" class="w-full h-[38px] px-3 py-1.5 rounded-xl bg-slate-50 border border-slate-300 text-slate-900 text-xs sm:text-sm font-bold focus:outline-none focus:border-sky-600">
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
                  <label for="calc-vehicle" class="block text-[11px] font-bold text-slate-700 mb-1">فئة المركبة</label>
                  <select id="calc-vehicle" class="w-full h-[38px] px-3 py-1.5 rounded-xl bg-slate-50 border border-slate-300 text-slate-900 text-xs sm:text-sm font-bold focus:outline-none focus:border-sky-600">
                    <option value="500">ملاكي / سيدان</option>
                    <option value="650">دفع رباعي SUV</option>
                    <option value="750">فارهة / كهرباء EV</option>
                    <option value="800">فان / حوادث خاصة</option>
                  </select>
                </div>
                <div>
                  <label for="calc-distance" class="block text-[11px] font-bold text-slate-700 mb-1">المسافة</label>
                  <select id="calc-distance" class="w-full h-[38px] px-3 py-1.5 rounded-xl bg-slate-50 border border-slate-300 text-slate-900 text-xs sm:text-sm font-bold focus:outline-none focus:border-sky-600">
                    <option value="0">حتى 15 كم</option>
                    <option value="250">15 – 35 كم</option>
                    <option value="650">مسافة ممتدة</option>
                  </select>
                </div>
              </div>

              <div class="grid grid-cols-1 sm:grid-cols-12 gap-2.5 items-center bg-slate-50 border border-slate-200 rounded-xl p-3">
                <div class="sm:col-span-3">
                  <span class="block text-[11px] font-bold text-slate-600">زمن الوصول</span>
                  <span id="calc-eta-result" class="text-sm font-black text-sky-700">12 - 16 دقيقة</span>
                </div>
                <div class="sm:col-span-4">
                  <span class="block text-[11px] font-bold text-slate-600">التقدير المبدئي</span>
                  <span id="calc-price-result" class="text-sm font-black text-amber-800">500 - 680 ج.م</span>
                </div>
                <div class="sm:col-span-5 grid grid-cols-2 gap-2">
                  <button id="calc-submit-btn" type="button" class="px-3 py-2.5 rounded-lg bg-sky-700 hover:bg-sky-600 text-white font-black text-xs transition">احسب الآن</button>
                  <a id="calc-wa-link" href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="px-3 py-2.5 rounded-lg bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-xs text-center transition">تأكيد واتساب</a>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 2. INTERACTIVE 3D HOVER-FLIP SERVICE CARDS MATRIX (DAYLIGHT PEARL) -->
    <section class="bg-white py-14 border-b border-slate-200">
      <div class="max-w-7xl mx-auto px-4">
        <div class="flex flex-col md:flex-row md:items-end justify-between gap-4 mb-10">
          <div>
            <span class="inline-block px-3 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-800 text-xs font-extrabold mb-2">خدمات الإنقاذ على مدار الساعة</span>
            <h2 class="text-2xl sm:text-3xl font-black text-slate-950">خدمات <span class="word-accent-blue">ونش السعيد</span> — حلول متخصصة لكل طارئ</h2>
          </div>
          <a href="/services.html" class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-slate-50 border border-slate-200 hover:border-sky-500 text-sky-800 font-bold text-sm transition shrink-0">
            كافة تفاصيل الخدمات ←
          </a>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {"".join(flip_cards_html)}
        </div>
      </div>
    </section>

    <!-- 3. DAYLIGHT HYDRAULIC ARCHITECTURAL COMPARISON -->
    <section class="bg-slate-50 py-14 border-b border-slate-200">
      <div class="max-w-7xl mx-auto px-4">
        <div class="text-center max-w-3xl mx-auto mb-8">
          <span class="inline-block px-3 py-1 rounded-full bg-amber-50 border border-amber-200 text-amber-900 text-xs font-extrabold mb-2">مقارنة هندسية مرئية</span>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-950 mb-2">تقنية الرفع المسطح <span class="word-accent-blue">11° بدون جر</span> لحماية البطاريات والفتيس</h2>
          <p class="text-sm sm:text-base text-slate-700">مقارنة تقنية واضحة بين الرفع الهيدروليكي الكامل للإطارات الأربعة وبين السحب التقليدي الضار بالعفشة والإكصدام.</p>
        </div>
        {hydraulic_hud_card}
      </div>
    </section>

    <!-- 4. INTERACTIVE VEHICLE CLASS SWITCHER -->
    <section class="bg-white py-14 border-b border-slate-200">
      <div class="max-w-7xl mx-auto px-4">
        <div class="text-center max-w-3xl mx-auto mb-6">
          <span class="inline-block px-3 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-800 text-xs font-extrabold mb-2">اختر نوع سيارتك لمعاينة التجهيز المناسب</span>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-950 mb-2">تجهيزات مخصصة لكل فئة من الملاكي للكهربائية <span class="word-accent-amber">EV</span></h2>
        </div>

        <div role="tablist" aria-label="فئات السيارات المدعومة" class="flex flex-wrap justify-center gap-2.5 mb-6">
          {"".join(vtab_buttons)}
        </div>

        <div>
          {"".join(vtab_panels)}
        </div>
      </div>
    </section>

    <!-- 5. DAYLIGHT CAIRO HUBS RESPONSE COMPARISON -->
    <section class="bg-slate-50 py-14 border-b border-slate-200">
      <div class="max-w-7xl mx-auto px-4">
        <div class="text-center max-w-3xl mx-auto mb-8">
          <span class="inline-block px-3 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-800 text-xs font-extrabold mb-2">شبكة التغطية الذكية والمقارنة</span>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-950 mb-2">كيف تحيط أوناش <span class="word-accent-blue">السعيد</span> بمداخل القاهرة والجيزة؟</h2>
          <p class="text-sm sm:text-base text-slate-700">شبكة ارتكاز مترابطة عبر 8 محاور رئيسية تختصر وقت انتظارك لأقل من ربع ساعة مقارنة بالأوناش العشوائية.</p>
        </div>
        {radar_network_card}
      </div>
    </section>

    <!-- 6. TILTED WATERMARKED 4-STAGE RESCUE PROTOCOL -->
    <section class="bg-white py-14 border-b border-slate-200">
      <div class="max-w-7xl mx-auto px-4 space-y-8">
        <div class="text-center max-w-2xl mx-auto">
          <span class="inline-block px-3 py-1 rounded-full bg-amber-50 border border-amber-200 text-amber-900 text-xs font-extrabold mb-2">انضباط تشغيلي 100%</span>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-950 mb-2">كيف تتم عملية الإنقاذ مع <span class="word-accent-blue">ونش السعيد</span>؟</h2>
          <p class="text-sm sm:text-base text-slate-700">4 خطوات موثقة تبدأ بتحديد الموقع GPS وتنتهي بتسليم سيارتك أمام التوكيل أو الورشة بسعر نهائي.</p>
        </div>

        {rescue_flow_cards}

        <div class="text-center pt-2">
          <a href="tel:{PHONE}" class="btn-shimmer inline-flex items-center justify-center gap-2.5 px-7 py-4 rounded-2xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-sm sm:text-base shadow-lg transition">
            {SVG_PHONE}
            <span>اطلب ونش الإنقاذ الآن: <span dir="ltr">{PHONE}</span></span>
          </a>
        </div>
      </div>
    </section>

    <!-- 7. GPU-COMPOSITED DUAL CORRIDOR CAROUSELS (+269 ARTICLES) -->
    <section class="bg-gradient-to-b from-sky-50/70 via-slate-50 to-white text-slate-900 py-14 border-b border-slate-200">
      <div class="max-w-7xl mx-auto px-4 space-y-6">
        <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4">
          <div>
            <span class="text-xs font-extrabold text-sky-700 block mb-1">موسوعة التغطية الأكبر بمصر — 269+ مقالاً ودليلاً مفصلاً</span>
            <h2 class="text-2xl sm:text-3xl font-black text-slate-950">أدلة الأحياء، المحاور السريعة، وأنواع السيارات</h2>
          </div>
          <a href="/blog/" class="btn-shimmer inline-flex items-center gap-2 px-5 py-3 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-sm shadow-sm transition shrink-0">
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

    <!-- 8. FIELD VIDEO THEATER -->
    <section class="bg-white text-slate-900 py-14 border-b border-slate-200">
      <div class="max-w-7xl mx-auto px-4">
        <div class="text-center max-w-2xl mx-auto mb-10">
          <span class="inline-block px-3 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-800 text-xs font-extrabold mb-2">توثيق عمليات حقيقية</span>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-950 mb-2">شاهد أوناش <span class="word-accent-blue">السعيد</span> أثناء الرفع والإنقاذ الميداني</h2>
          <p class="text-sm sm:text-base text-slate-700">مقاطع مصورة توضح انخفاض السطحة الهيدروليكية وطريقة تثبيت العجلات على الطرق السريعة.</p>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
          {"".join(video_cards_html)}
        </div>
      </div>
    </section>

    <!-- 9. FLEET & CAIRO LANDMARKS GALLERY -->
    <section class="bg-slate-50 text-slate-900 py-14 border-b border-slate-200">
      <div class="max-w-7xl mx-auto px-4">
        <div class="text-center max-w-2xl mx-auto mb-10">
          <h2 class="text-2xl sm:text-3xl font-black text-slate-950 mb-2">لقطات ميدانية لأسطول السعيد في قلب القاهرة والمحاور</h2>
          <p class="text-sm text-slate-700">صور واقعية لعمليات نقل سيارات الملاكي والرياضية في الزمالك والقلعة والدائري والطرق الصحراوية.</p>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          {"".join(gallery_html)}
        </div>
      </div>
    </section>

    <!-- 10. COVERAGE HUBS + QUICK DISPATCH FORM -->
    <section class="bg-white text-slate-900 py-14 border-b border-slate-200">
      <div class="max-w-7xl mx-auto px-4 grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
        <div class="lg:col-span-7 space-y-5">
          <span class="inline-block px-3 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-800 text-xs font-extrabold">خريطة انتشار شاملة</span>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-950">انتقل مباشرة لدليل منطقتك أو ماركة سيارتك</h2>
          <p class="text-sm sm:text-base text-slate-700 leading-relaxed">
            وفرنا أكثر من <strong>269 دليلاً متخصصاً</strong> لكل حي ومحور وطراز سيارة؛ اطلع على <a href="/coverage.html" class="text-sky-700 font-bold underline">صفحة التغطية الكاملة</a> و<a href="/pricing.html" class="text-sky-700 font-bold underline">دليل التسعير الواضح</a>.
          </p>
          <div class="flex flex-wrap gap-2.5 pt-2">
            {"".join(zone_pills)}
          </div>
        </div>

        <div class="lg:col-span-5 glass-pearl rounded-2xl p-6 shadow-lg">
          <h3 class="text-xl font-black text-slate-950 mb-1">إرسال طلب ونش فوري بالواتساب</h3>
          <p class="text-xs text-slate-600 mb-4">سجل موقعك ونوع السيارة لفتح محادثة مباشرة مع مسؤول الحركة خلال ثوانٍ.</p>

          <form id="quick-dispatch-form" class="space-y-3">
            <div>
              <label for="qd-area" class="block text-xs font-bold text-slate-700 mb-1">مكان التوقف الحالي</label>
              <input id="qd-area" type="text" required placeholder="مثال: الدائري نزلة المعادي" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 border border-slate-300 text-slate-900 text-sm focus:outline-none focus:border-sky-600">
            </div>
            <div>
              <label for="qd-car" class="block text-xs font-bold text-slate-700 mb-1">نوع وموديل السيارة</label>
              <input id="qd-car" type="text" required placeholder="مثال: هيونداي توسان 2024" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 border border-slate-300 text-slate-900 text-sm focus:outline-none focus:border-sky-600">
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label for="qd-issue" class="block text-xs font-bold text-slate-700 mb-1">طبيعة العطل</label>
                <input id="qd-issue" type="text" placeholder="عطل محرك / كاوتش" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 border border-slate-300 text-slate-900 text-sm focus:outline-none focus:border-sky-600">
              </div>
              <div>
                <label for="qd-phone" class="block text-xs font-bold text-slate-700 mb-1">رقم للتواصل</label>
                <input id="qd-phone" type="tel" dir="ltr" placeholder="01xxxxxxxxx" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-50 border border-slate-300 text-slate-900 text-sm focus:outline-none focus:border-sky-600">
              </div>
            </div>
            <button type="submit" class="w-full py-3.5 px-4 rounded-xl bg-emerald-700 hover:bg-emerald-600 text-white font-black text-sm shadow transition">
              إرسال الطلب وتحديد الموقع عبر واتساب
            </button>
          </form>
        </div>
      </div>
    </section>

    <!-- 11. TESTIMONIALS & INTERACTIVE FAQ ACCORDION -->
    <section class="bg-slate-50 text-slate-900 py-14">
      <div class="max-w-7xl mx-auto px-4 grid grid-cols-1 lg:grid-cols-12 gap-8">
        <div class="lg:col-span-5 space-y-4">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <span class="inline-block px-3 py-1 rounded-full bg-amber-50 border border-amber-200 text-amber-900 text-xs font-extrabold">تجارب موثقة للعملاء</span>
            <span class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-white border border-amber-200 text-xs font-black text-slate-900 shadow-sm"><span class="text-amber-500" aria-hidden="true">★★★★★</span> <span dir="ltr">4.9 / 5</span> (418 تقييم)</span>
          </div>
          <h2 class="text-2xl sm:text-3xl font-black text-slate-950">آراء السائقين في سرعة وأمان <span class="word-accent-blue">ونش السعيد</span></h2>
          <div class="glass-pearl rounded-2xl p-5">
            <div class="text-amber-500 text-sm font-black mb-2" aria-label="تقييم 5 من 5">★★★★★</div>
            <p class="text-sm text-slate-700 leading-relaxed mb-3">"السيارة وقفت فجأة على محور 26 يوليو في ساعة ذروة، وبمجرد اتصالي برقم السعيد وصل ونش سطحة خلال 14 دقيقة والتزم بنفس السعر المتفق عليه من غير ولا مليم زيادة."</p>
            <p class="text-xs font-black text-sky-800">أ. حسام عبد الرحمن — الشيخ زايد</p>
          </div>
          <div class="glass-pearl rounded-2xl p-5">
            <div class="text-amber-500 text-sm font-black mb-2" aria-label="تقييم 5 من 5">★★★★★</div>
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
    print("Built dynamic V4 Daylight Pearl Homepage: index.html")


if __name__ == "__main__":
    build_homepage()
