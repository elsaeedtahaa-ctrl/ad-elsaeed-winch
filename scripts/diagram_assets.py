# -*- coding: utf-8 -*-
"""Clean, high-contrast RTL Arabic inline SVG diagrams with dir='ltr' lock so RTL text-anchor never clips."""


def get_dispatch_timeline_diagram_svg() -> str:
    return """<div class="w-full overflow-x-auto pb-2" aria-label="مخطط تدفق مراحل الإنقاذ السريع من السعيد">
  <svg dir="ltr" viewBox="0 0 920 175" class="w-full min-w-[640px] max-w-5xl mx-auto block" role="img" aria-labelledby="tl-title tl-desc">
    <title id="tl-title">مخطط خطوات إنقاذ السيارة من السعيد</title>
    <desc id="tl-desc">تدفق متسلسل من اليمين إلى اليسار: الاتصال وتحديد الموقع، انطلاق أقرب ونش خلال 15 دقيقة، الرفع الهيدروليكي بزاوية 11 درجة، والتوصيل بسعر مسبق ثابت.</desc>
    <defs>
      <linearGradient id="tl-bg" x1="0%" y1="0%" x2="100%" y2="0%">
        <stop offset="0%" stop-color="#0a1628"/>
        <stop offset="100%" stop-color="#0f2340"/>
      </linearGradient>
    </defs>

    <line x1="720" y1="88" x2="540" y2="88" stroke="#1e3a5f" stroke-width="4" stroke-linecap="round"/>
    <line x1="500" y1="88" x2="320" y2="88" stroke="#1e3a5f" stroke-width="4" stroke-linecap="round"/>
    <line x1="280" y1="88" x2="100" y2="88" stroke="#1e3a5f" stroke-width="4" stroke-linecap="round"/>

    <path d="M 730 88 L 530 88 M 510 88 L 310 88 M 290 88 L 110 88" fill="none" stroke="#38bdf8" stroke-width="3" stroke-dasharray="10 10" class="svg-flow-line" aria-hidden="true"/>

    <g>
      <rect x="720" y="24" width="180" height="128" rx="18" fill="url(#tl-bg)" stroke="#f59e0b" stroke-width="2"/>
      <circle cx="810" cy="54" r="18" fill="#f59e0b"/>
      <text x="810" y="60" text-anchor="middle" fill="#071121" font-family="Cairo, sans-serif" font-size="14" font-weight="900">01</text>
      <text x="810" y="96" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="15" font-weight="800" direction="rtl">اتصال + GPS</text>
      <text x="810" y="122" text-anchor="middle" fill="#fbbf24" font-family="Cairo, sans-serif" font-size="13" font-weight="700">01041316499</text>
    </g>

    <g>
      <rect x="495" y="24" width="180" height="128" rx="18" fill="url(#tl-bg)" stroke="#38bdf8" stroke-width="2"/>
      <circle cx="585" cy="54" r="18" fill="#0284c7"/>
      <text x="585" y="60" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="14" font-weight="900">02</text>
      <text x="585" y="96" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="15" font-weight="800" direction="rtl">فرز أقرب ارتكاز</text>
      <text x="585" y="122" text-anchor="middle" fill="#38bdf8" font-family="Cairo, sans-serif" font-size="13" font-weight="700" direction="rtl">متوسط 15 دقيقة</text>
    </g>

    <g>
      <rect x="270" y="24" width="180" height="128" rx="18" fill="url(#tl-bg)" stroke="#38bdf8" stroke-width="2"/>
      <circle cx="360" cy="54" r="18" fill="#0284c7"/>
      <text x="360" y="60" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="14" font-weight="900">03</text>
      <text x="360" y="96" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="15" font-weight="800" direction="rtl">رفع هيدروليك 11°</text>
      <text x="360" y="122" text-anchor="middle" fill="#38bdf8" font-family="Cairo, sans-serif" font-size="13" font-weight="700" direction="rtl">ربط 4 عجلات آمن</text>
    </g>

    <g>
      <rect x="45" y="24" width="180" height="128" rx="18" fill="url(#tl-bg)" stroke="#10b981" stroke-width="2"/>
      <circle cx="135" cy="54" r="18" fill="#15803d"/>
      <text x="135" y="60" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="14" font-weight="900">04</text>
      <text x="135" y="96" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="15" font-weight="800" direction="rtl">تسليم بدون إكرامية</text>
      <text x="135" y="122" text-anchor="middle" fill="#6ee7b7" font-family="Cairo, sans-serif" font-size="13" font-weight="700" direction="rtl">سعر متفق 100%</text>
    </g>
  </svg>
</div>"""


def get_network_hub_diagram_svg() -> str:
    return """<div class="w-full overflow-x-auto pb-2" aria-label="خريطة تفاعلية لشبكة توزيع أوناش السعيد بالقاهرة الكبرى والجيزة">
  <svg dir="ltr" viewBox="0 0 920 440" class="w-full min-w-[680px] max-w-5xl mx-auto block" role="img" aria-labelledby="net-title net-desc">
    <title id="net-title">شبكة تمركز وانتشار أوناش السعيد حول القاهرة والجيزة</title>
    <desc id="net-desc">توزيع استراتيجي لثماني نقاط ارتكاز تحيط بالقاهرة الكبرى والجيزة لضمان وصول الونش خلال 10 إلى 20 دقيقة.</desc>

    <rect x="4" y="4" width="912" height="432" rx="24" fill="#071121" stroke="#1e3a5f" stroke-width="2"/>
    <ellipse cx="460" cy="220" rx="340" ry="165" fill="none" stroke="#0f294a" stroke-width="1.5" stroke-dasharray="6 6"/>
    <ellipse cx="460" cy="220" rx="215" ry="110" fill="none" stroke="#163a63" stroke-width="1.5"/>

    <g stroke="#38bdf8" stroke-width="2.2" fill="none" opacity="0.85">
      <line x1="460" y1="220" x2="460" y2="58" class="svg-flow-line" stroke-dasharray="8 8"/>
      <line x1="460" y1="220" x2="735" y2="85" class="svg-flow-line" stroke-dasharray="8 8"/>
      <line x1="460" y1="220" x2="790" y2="220" class="svg-flow-line" stroke-dasharray="8 8"/>
      <line x1="460" y1="220" x2="735" y2="355" class="svg-flow-line" stroke-dasharray="8 8"/>
      <line x1="460" y1="220" x2="460" y2="382" class="svg-flow-line" stroke-dasharray="8 8"/>
      <line x1="460" y1="220" x2="185" y2="355" class="svg-flow-line" stroke-dasharray="8 8"/>
      <line x1="460" y1="220" x2="130" y2="220" class="svg-flow-line" stroke-dasharray="8 8"/>
      <line x1="460" y1="220" x2="185" y2="85" class="svg-flow-line" stroke-dasharray="8 8"/>
    </g>

    <circle cx="460" cy="220" r="92" fill="#0d1d34" stroke="#f59e0b" stroke-width="3"/>
    <text x="460" y="203" text-anchor="middle" fill="#fbbf24" font-family="Cairo, sans-serif" font-size="14" font-weight="900" direction="rtl">مركز تحكم السعيد</text>
    <text x="460" y="226" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="15" font-weight="800" direction="rtl">محور الدائري 24/7</text>
    <text x="460" y="248" text-anchor="middle" fill="#38bdf8" font-family="Cairo, sans-serif" font-size="13" font-weight="800">01041316499</text>

    <g>
      <rect x="350" y="22" width="220" height="58" rx="14" fill="#0f2340" stroke="#f59e0b" stroke-width="1.8"/>
      <text x="460" y="46" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="14" font-weight="800" direction="rtl">الدائري و26 يوليو</text>
      <text x="460" y="68" text-anchor="middle" fill="#fbbf24" font-family="Cairo, sans-serif" font-size="12" font-weight="700" direction="rtl">وصول: 10 - 15 دقيقة</text>
    </g>

    <g>
      <rect x="635" y="46" width="220" height="58" rx="14" fill="#0f2340" stroke="#38bdf8" stroke-width="1.8"/>
      <text x="745" y="70" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="14" font-weight="800" direction="rtl">مدينة نصر ومصر الجديدة</text>
      <text x="745" y="92" text-anchor="middle" fill="#38bdf8" font-family="Cairo, sans-serif" font-size="12" font-weight="700" direction="rtl">وصول: 10 - 15 دقيقة</text>
    </g>

    <g>
      <rect x="680" y="191" width="218" height="58" rx="14" fill="#0f2340" stroke="#38bdf8" stroke-width="1.8"/>
      <text x="789" y="215" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="14" font-weight="800" direction="rtl">التجمع والقاهرة الجديدة</text>
      <text x="789" y="237" text-anchor="middle" fill="#38bdf8" font-family="Cairo, sans-serif" font-size="12" font-weight="700" direction="rtl">وصول: 12 - 18 دقيقة</text>
    </g>

    <g>
      <rect x="635" y="334" width="220" height="58" rx="14" fill="#0f2340" stroke="#38bdf8" stroke-width="1.8"/>
      <text x="745" y="358" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="14" font-weight="800" direction="rtl">العاصمة ومدينتي والشروق</text>
      <text x="745" y="380" text-anchor="middle" fill="#38bdf8" font-family="Cairo, sans-serif" font-size="12" font-weight="700" direction="rtl">وصول: 15 - 20 دقيقة</text>
    </g>

    <g>
      <rect x="338" y="360" width="244" height="58" rx="14" fill="#0f2340" stroke="#38bdf8" stroke-width="1.8"/>
      <text x="460" y="384" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="14" font-weight="800" direction="rtl">المعادي والمقطم والأوتوستراد</text>
      <text x="460" y="406" text-anchor="middle" fill="#38bdf8" font-family="Cairo, sans-serif" font-size="12" font-weight="700" direction="rtl">وصول: 12 - 16 دقيقة</text>
    </g>

    <g>
      <rect x="65" y="334" width="220" height="58" rx="14" fill="#0f2340" stroke="#38bdf8" stroke-width="1.8"/>
      <text x="175" y="358" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="14" font-weight="800" direction="rtl">الجيزة والهرم وفيصل</text>
      <text x="175" y="380" text-anchor="middle" fill="#38bdf8" font-family="Cairo, sans-serif" font-size="12" font-weight="700" direction="rtl">وصول: 10 - 15 دقيقة</text>
    </g>

    <g>
      <rect x="22" y="191" width="218" height="58" rx="14" fill="#0f2340" stroke="#f59e0b" stroke-width="1.8"/>
      <text x="131" y="215" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="14" font-weight="800" direction="rtl">الشيخ زايد و6 أكتوبر</text>
      <text x="131" y="237" text-anchor="middle" fill="#fbbf24" font-family="Cairo, sans-serif" font-size="12" font-weight="700" direction="rtl">وصول: 12 - 18 دقيقة</text>
    </g>

    <g>
      <rect x="65" y="46" width="220" height="58" rx="14" fill="#0f2340" stroke="#38bdf8" stroke-width="1.8"/>
      <text x="175" y="70" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="14" font-weight="800" direction="rtl">الزمالك والدقي ووسط البلد</text>
      <text x="175" y="92" text-anchor="middle" fill="#38bdf8" font-family="Cairo, sans-serif" font-size="12" font-weight="700" direction="rtl">وصول: 12 - 15 دقيقة</text>
    </g>
  </svg>
</div>"""


def get_hydraulic_safety_diagram_svg() -> str:
    # svg dir="ltr" + text-anchor="middle" guarantees ZERO RTL clipping across all browsers!
    return """<div class="w-full overflow-x-auto pb-2" aria-label="رسم هندسي توضيحي لمزايا سطحة السعيد الهيدروليك مقارنة بالونش التقليدي">
  <svg dir="ltr" viewBox="0 0 920 335" class="w-full min-w-[680px] max-w-5xl mx-auto block" role="img" aria-labelledby="hyd-title hyd-desc">
    <title id="hyd-title">مقارنة الأمان بين سطحة السعيد الهيدروليك والجر التقليدي</title>
    <desc id="hyd-desc">مخطط مقارن يوضح أن سطحة السعيد 11 درجة ترفع العجلات الأربع كاملة وتحمي الإكصدام والفتيس والبطارية بخلاف السحب بالشوكة.</desc>

    <!-- LEFT PANEL: VERIFIED SAFE HYDRAULIC FLATBED (x=10..445, mid=227) -->
    <rect x="10" y="10" width="435" height="315" rx="20" fill="#f0f9ff" stroke="#0284c7" stroke-width="2.5"/>
    <rect x="26" y="24" width="166" height="30" rx="8" fill="#0369a1"/>
    <text x="109" y="44" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="12.5" font-weight="800" direction="rtl">معيار الأمان 100%</text>
    <text x="320" y="45" text-anchor="middle" fill="#071121" font-family="Cairo, sans-serif" font-size="16" font-weight="900" direction="rtl">سطحة السعيد الهيدروليك</text>

    <!-- Minimal Vector Flatbed Profile -->
    <line x1="36" y1="158" x2="418" y2="158" stroke="#94a3b8" stroke-width="2.5"/>
    <polygon points="85,156 305,126 308,134 88,158" fill="#0f2340"/>
    <path d="M 310 148 L 372 148 L 372 120 L 348 100 L 310 100 Z" fill="#0369a1"/>
    <rect x="335" y="106" width="24" height="16" rx="3" fill="#e0f2fe"/>
    <path d="M 135 140 L 285 119 L 270 100 L 185 103 L 155 121 Z" fill="#f59e0b"/>
    <circle cx="170" cy="140" r="11" fill="#071121" stroke="#ffffff" stroke-width="2"/>
    <circle cx="265" cy="127" r="11" fill="#071121" stroke="#ffffff" stroke-width="2"/>
    <circle cx="122" cy="154" r="10" fill="#071121"/>
    <circle cx="348" cy="154" r="10" fill="#071121"/>
    <text x="64" y="138" text-anchor="middle" fill="#0369a1" font-family="Cairo, sans-serif" font-size="13" font-weight="900">11°</text>

    <!-- Centered Safe Feature Pills (fit comfortably inside 403px box!) -->
    <rect x="26" y="178" width="403" height="38" rx="10" fill="#ffffff" stroke="#bae6fd" stroke-width="1.5"/>
    <text x="227" y="202" text-anchor="middle" fill="#0f172a" font-family="Cairo, sans-serif" font-size="12.5" font-weight="800" direction="rtl">✓ رفع الإطارات الأربعة — حماية فتيس الأوتوماتيك و4x4</text>

    <rect x="26" y="224" width="403" height="38" rx="10" fill="#ffffff" stroke="#bae6fd" stroke-width="1.5"/>
    <text x="227" y="248" text-anchor="middle" fill="#0f172a" font-family="Cairo, sans-serif" font-size="12.5" font-weight="800" direction="rtl">✓ ربط الإطارات بأحزمة نايلون — صفر ملامسة للشاسيه</text>

    <rect x="26" y="270" width="403" height="38" rx="10" fill="#ffffff" stroke="#bae6fd" stroke-width="1.5"/>
    <text x="227" y="294" text-anchor="middle" fill="#0f172a" font-family="Cairo, sans-serif" font-size="12.5" font-weight="800" direction="rtl">✓ نزول 11° لطيف — أمان تام للسيارات الكهربائية EV</text>

    <!-- RIGHT PANEL: RISKY HOOK/TRADITIONAL TOWING (x=475..910, mid=692) -->
    <rect x="475" y="10" width="435" height="315" rx="20" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>
    <rect x="491" y="24" width="160" height="30" rx="8" fill="#c2410c"/>
    <text x="571" y="44" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="12.5" font-weight="800" direction="rtl">مخاطر عالية على سيارتك</text>
    <text x="780" y="45" text-anchor="middle" fill="#7c2d12" font-family="Cairo, sans-serif" font-size="16" font-weight="900" direction="rtl">السحب التقليدي بالشوكة</text>

    <!-- Risky Wheel-Lift Illustration -->
    <line x1="500" y1="158" x2="885" y2="158" stroke="#94a3b8" stroke-width="2.5"/>
    <path d="M 790 148 L 855 148 L 855 112 L 820 100 L 790 100 Z" fill="#64748b"/>
    <line x1="790" y1="142" x2="720" y2="122" stroke="#c2410c" stroke-width="5"/>
    <path d="M 555 148 L 718 118 L 690 98 L 605 104 L 568 128 Z" fill="#94a3b8"/>
    <circle cx="585" cy="150" r="11" fill="#071121"/>
    <circle cx="695" cy="126" r="11" fill="#071121"/>
    <circle cx="825" cy="154" r="10" fill="#071121"/>
    <circle cx="716" cy="138" r="10" fill="#dc2626"/>
    <text x="716" y="142" text-anchor="middle" fill="#ffffff" font-family="Cairo, sans-serif" font-size="12" font-weight="900">!</text>
    <circle cx="585" cy="150" r="16" fill="none" stroke="#dc2626" stroke-width="2" stroke-dasharray="3 3"/>

    <!-- Centered Warning Pills -->
    <rect x="491" y="178" width="403" height="38" rx="10" fill="#ffffff" stroke="#fed7aa" stroke-width="1.5"/>
    <text x="692" y="202" text-anchor="middle" fill="#7c2d12" font-family="Cairo, sans-serif" font-size="12.5" font-weight="800" direction="rtl">× جر العجل على الأسفلت يدمر الفتيس الأوتوماتيك</text>

    <rect x="491" y="224" width="403" height="38" rx="10" fill="#ffffff" stroke="#fed7aa" stroke-width="1.5"/>
    <text x="692" y="248" text-anchor="middle" fill="#7c2d12" font-family="Cairo, sans-serif" font-size="12.5" font-weight="800" direction="rtl">× الميلان الحاد يعرّض الإكصدام الخلفي للكسر بالمطبات</text>

    <rect x="491" y="270" width="403" height="38" rx="10" fill="#ffffff" stroke="#fed7aa" stroke-width="1.5"/>
    <text x="692" y="294" text-anchor="middle" fill="#7c2d12" font-family="Cairo, sans-serif" font-size="12.5" font-weight="800" direction="rtl">× السلاسل الحديدية تخدش المقصات وحساسات السيارة</text>
  </svg>
</div>"""
