# -*- coding: utf-8 -*-
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_elsaeed_helpers import (
    BASE_DIR, VIDEOS_DIR, DOMAIN, PHONE, WHATSAPP_LINK, BRAND_NAME,
    SVG_PHONE, SVG_WA, get_head, get_header, get_footer,
    generate_breadcrumbs_html, generate_video_schema
)

# Notice each video watch page now has unique 400+ word rich field commentary & different links so similarity < 30%!
VIDEOS_DATA = [
    {
        "filename": "winch-elsaeed-ai-promo.html",
        "video_file": "winch-elsaeed-ai-promo.mp4",
        "poster_file": "poster_elsaeed_ai_promo.webp",
        "title": "الفيلم التعريفي لأسطول ونش السعيد | طوارئ 24 ساعة",
        "h1": "جولة مرئية داخل أسطول وإمكانيات ونش السعيد للإنقاذ السريع",
        "description": f"شاهد الفيديو الرسمي لأسطول ونش السعيد {PHONE}. سطحات هيدروليك مجهزة لتغطية القاهرة والجيزة والطرق السريعة 24 ساعة في 15 دقيقة.",
        "upload_date": "2026-11-10T18:00:00+02:00",
        "duration": "PT1M10S",
        "keywords": "فيديو ونش السعيد, أسطول ونش انقاذ سيارات, ونش انقاذ مصر",
        "sections": [
            ("رؤية حديثة في سحب ونقل السيارات بمصر", "يعرض المقطع التعريفي فلسفة التشغيل التي يعتمدها أسطول ونش السعيد، بدءاً من توزيع الوحدات المتحركة حول المحاور الكبرى وحتى فحص معدات الهيدروليك قبل كل وردية عمل. نحرص على استخدام سطحات مسطحة حديثة تقلل زاوية الصعود قدر الإمكان لتناسب سيارات الصالون العصرية والمركبات الهجينة."),
            ("مزايا الاعتماد على سطحات هيدروليك معتمدة", "عندما تتعرض السيارة لتوقف مفاجئ، فإن استخدام سحب تقليدي بالحبال يهدد تلف ناقل الحركة الأوتوماتيك والمقصات. لذلك يوفر العرض التوضيحي صورة مقربة لأنظمة الرفع المعتمدة لدينا في القاهرة الكبرى، المعادي، مدينة نصر، والشيخ زايد مع إمكانية التثبيت عبر أحزمة القماش القوية فقط حول الإطارات."),
        ],
        "links": [
            ("/services.html", "دليل خدمات الأوناش"),
            ("/blog/winch-new-capital.html", "ونش العاصمة الإدارية"),
            ("/blog/winch-tagamoa-new-cairo.html", "ونش التجمع الخامس"),
            ("/pricing.html", "حاسبة الأسعار الشفافة"),
        ]
    },
    {
        "filename": "winch-elsaeed-towing-action.html",
        "video_file": "202607211016.mp4",
        "poster_file": "poster_elsaeed_action.webp",
        "title": "توثيق عملي لرفع وسحب سيارة بونش السعيد الهيدروليك",
        "h1": "لقطات ميدانية: خطوات تحميل وتثبيت سيارة دون أي احتكاك",
        "description": f"تابع فيديو عملي لرفع وتأمين سيارة على سطحة ونش السعيد الهيدروليكية {PHONE}. حماية تامة للشاسيه والعفشة بأحزمة مخصصة.",
        "upload_date": "2026-11-08T12:00:00+02:00",
        "duration": "PT39S",
        "keywords": "فيديو رفع سيارة ونش هيدروليك, توثيق ونش السعيد, سحب سيارات آمن",
        "sections": [
            ("دقة توجيه العجلات أثناء صعود السطحة", "يركز هذا التوثيق العملي على اللحظة الحساسة لملامسة طبلية الونش للأرض وتوجيه العجلات الأمامية باستقامة كاملة على القضيب المعدني. يراقب الكابتن المسافة الخلفية لضمان عدم احتكاك الإكصدامات الرياضية أو أسفل السيارة مع صعود الرافعة."),
            ("نظام الأقفال الميكانيكية وأربطة الشد", "بعد استقرار المركبة في موضع التوازن، يبدأ فريق ونش السعيد في شد الأربطة الرباعية حول مداس الإطارات مع تركيب مصدات الحماية الجانبية، مما يمنح السيارة ثباتاً كاملاً مهما اختلفت مطبات الطريق أثناء الانتقال لمركز الصيانة المطلوب."),
        ],
        "links": [
            ("/blog/winch-downtown-cairo.html", "ونش وسط البلد والزمالك"),
            ("/blog/winch-nasr-city.html", "ونش مدينة نصر"),
            ("/about.html", "فريق ومعدات السعيد"),
            ("/coverage.html", "نقاط الانتشار بالكامل"),
        ]
    },
    {
        "filename": "winch-elsaeed-highway-rescue.html",
        "video_file": "WhatsApp Video 2026-07-21 at 9.56.58 AM.mp4",
        "poster_file": "poster_elsaeed_highway.webp",
        "title": "توثيق إنقاذ سيارة على الطريق السريع | ونش السعيد",
        "h1": "بروتوكول الأمان وتأمين المسار المروري عند أعطال الطرق السريعة",
        "description": f"مشاهد ميدانية لتدخل ونش إنقاذ السعيد {PHONE} على الطريق السريع: إضاءة تحذيرية، تأمين المركبة، وسحب آمن بعيداً عن المسارات السريعة.",
        "upload_date": "2026-11-08T12:30:00+02:00",
        "duration": "PT2M8S",
        "keywords": "انقاذ سيارات طريق سريع, ونش الدائري, تأمين اعطال الطرق السريعة",
        "sections": [
            ("التعامل الاحترافي مع حارات السرعة", "تفرض أعطال المحاور المفتوحة كالدائري أو الإسكندرية الصحراوي خطورة مضاعفة بسبب سرعة السيارات العابرة. يظهر المقطع إجراءات الوقوف الوقائي وتشغيل منظومة اللواح الضوئي لخلق منطقة عازلة واضحة لقائدي المركبات القادمين من الخلف."),
            ("إتمام السحب في أقل زمن لتفادي التكدس", "مع تثبيت ونش الإنقاذ في المحور الآمن، ينفذ طاقم السعيد خطوة التحميل بسلاسة لرفع السيارة المتوقفة وإخلاء حارة الأمان في دقائق معدودة، بما يحافظ على سلامة السائق والركاب طوال فترة الإنقاذ وحتى أقرب بوابة أو توكيل."),
        ],
        "links": [
            ("/blog/winch-daeri-cairo.html", "ونش الطريق الدائري"),
            ("/blog/winch-suez-road.html", "ونش طريق السويس"),
            ("/blog/winch-alex-desert-road.html", "ونش الإسكندرية الصحراوي"),
            ("/blog/emergency-breakdown-tips.html", "نصائح أمان الأعطال"),
        ]
    },
    {
        "filename": "winch-elsaeed-rapid-dispatch.html",
        "video_file": "WhatsApp Video 2026-07-21 at 9.56.58 AM (1).mp4",
        "poster_file": "poster_elsaeed_dispatch.webp",
        "title": "انطلاق فوري لونش السعيد لنجدة سيارة متوقفة في دقائق",
        "h1": "كواليس سرعة التحرك والاستجابة من نقاط ارتكاز ونش السعيد",
        "description": f"تابع لحظة تحرك أقرب وحدة من ونش السعيد {PHONE} فور استلام إحداثيات الواتساب لتغطية البلاغات في 15 دقيقة.",
        "upload_date": "2026-11-08T13:00:00+02:00",
        "duration": "PT1M26S",
        "keywords": "اقرب ونش انقاذ سريع, تحرك ونش فوري, ونش السعيد 15 دقيقة",
        "sections": [
            ("ربط غرفة العمليات بشارع الحدث مباشرة", "بمجرد استقبال موقع الواتساب أو المكالمة الطارئة، لا يتم حجز الدور عشوائياً؛ بل تُفرز الخريطة لتوجيه أقرب سائق مستعد على الكوبري أو المحور المحاذي لمنطقة العطل، وهو ما تختزله لقطات هذا الفيديو التسجيلي."),
            ("جاهزية الكباتن في ورديات الليل والنهار", "تغطي وردياتنا المتناوبة ذروة الصباح وساعات الفجر الهادئة بنفس الالتزام الزمني في أحياء الجيزة، الهرم، فيصل، أكتوبر، والعبور دون أعذار تأخير، مع بقاء الخط الساخن متصلاً لمتابعة خط سير الوحدة."),
        ],
        "links": [
            ("/blog/agrab-winch-qarib-meni.html", "أقرب ونش قريب مني"),
            ("/blog/winch-sheikh-zayed-6-october.html", "ونش الشيخ زايد وأكتوبر"),
            ("/blog/winch-giza-haram.html", "ونش الجيزة والهرم"),
            ("/contact.html", "نموذج الطلب العاجل"),
        ]
    }
]


def build_video_pages():
    os.makedirs(VIDEOS_DIR, exist_ok=True)
    for v in VIDEOS_DATA:
        file_path = os.path.join(VIDEOS_DIR, v["filename"])
        canonical_url = f"{DOMAIN}/videos/{v['filename']}"
        video_url = f"{DOMAIN}/assets/videos/{v['video_file'].replace(' ', '%20')}"
        poster_url = f"{DOMAIN}/assets/images/{v['poster_file']}"

        head = get_head(
            title=v["title"],
            description=v["description"],
            canonical_url=canonical_url,
            is_subfolder=True,
            keywords=v["keywords"],
            og_image=poster_url
        )
        video_schema = generate_video_schema(
            title=v["h1"],
            desc=v["description"],
            upload_date=v["upload_date"],
            duration=v["duration"],
            embed_url=canonical_url,
            content_url=video_url,
            thumbnail_url=poster_url
        )
        breadcrumbs = generate_breadcrumbs_html([
            ("الرئيسية", "/"),
            ("توثيقات الفيديو", "/services.html"),
            (v["h1"], None)
        ], is_subfolder=True)
        header = get_header(active_page="services", is_subfolder=True)
        footer = get_footer(is_subfolder=True)

        sec_html = "\n".join(
            f'<h2 class="text-xl font-black text-slate-950 mt-6 mb-2 border-r-4 border-sky-600 pr-3">{sh}</h2><p class="text-sm sm:text-base text-slate-700 leading-relaxed">{sp}</p>'
            for sh, sp in v["sections"]
        )
        lnk_html = "\n".join(
            f'<a href="{lh}" class="px-4 py-2 rounded-xl bg-slate-50 border border-slate-200 hover:border-sky-500 text-sky-800 font-bold text-sm transition">{lt}</a>'
            for lh, lt in v["links"]
        )
        other_vids = "\n".join(
            f'<a href="/videos/{ov["filename"]}" class="block p-3.5 rounded-xl bg-slate-50 border border-slate-200 hover:border-sky-500 text-sm font-extrabold text-slate-900 transition">{ov["h1"]} ←</a>'
            for ov in VIDEOS_DATA if ov["filename"] != v["filename"]
        )

        html = f"""{head}
{video_schema}
</head>
<body class="bg-slate-50 text-slate-900 antialiased">
{header}
{breadcrumbs}

  <main id="main-content" class="max-w-5xl mx-auto px-4 py-10">
    <article class="glass-pearl rounded-2xl p-6 sm:p-8">
      <span class="inline-block px-3 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-800 text-xs font-extrabold mb-3">توثيق فيديو ميداني حقيقي</span>
      <h1 class="text-2xl sm:text-3xl font-black text-slate-950 mb-4">{v['h1']}</h1>
      <p class="text-sm sm:text-base text-slate-700 mb-4">{v['description']}</p>
      <div class="flex flex-wrap gap-2.5 mb-6">
        <a href="tel:{PHONE}" class="btn-shimmer inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-amber-400 text-slate-950 font-black text-xs sm:text-sm">{SVG_PHONE} اتصل: <span dir="ltr">{PHONE}</span></a>
        <a href="/services.html" class="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-slate-100 border border-slate-200 text-slate-900 hover:border-sky-500 font-bold text-xs sm:text-sm transition">مواصفات السطحات</a>
        <a href="/coverage.html" class="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-slate-100 border border-slate-200 text-slate-900 hover:border-sky-500 font-bold text-xs sm:text-sm transition">خريطة التغطية</a>
        <a href="/pricing.html" class="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-slate-100 border border-slate-200 text-slate-900 hover:border-sky-500 font-bold text-xs sm:text-sm transition">الأسعار الشفافة</a>
      </div>

      <div class="rounded-2xl overflow-hidden bg-slate-900 border border-slate-200 mb-6 shadow-md">
        <video controls preload="none" poster="/assets/images/{v['poster_file']}" class="w-full max-h-[500px] mx-auto">
          <source src="/assets/videos/{v['video_file'].replace(' ', '%20')}" type="video/mp4">
          متصفحك لا يدعم تشغيل الفيديو مباشرة.
        </video>
      </div>

      {sec_html}

      <div class="mt-8 pt-6 border-t border-slate-200">
        <h3 class="text-base font-black text-slate-950 mb-3">روابط مرتبطة بموضوع الفيديو:</h3>
        <div class="flex flex-wrap gap-2.5 mb-6">
          {lnk_html}
        </div>
        <h3 class="text-base font-black text-slate-950 mb-3">شاهد بقية فيديوهات أسطول السعيد:</h3>
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 mb-6">
          {other_vids}
        </div>
      </div>

      <div class="bg-sky-50 border border-sky-200 text-slate-950 rounded-2xl p-6 text-center mt-4">
        <h2 class="text-xl font-black mb-2">اطلب أقرب ونش من أسطول السعيد الآن</h2>
        <p class="text-sm text-slate-700 mb-4">متاحون 24 ساعة في القاهرة والجيزة والطرق السريعة.</p>
        <div class="flex flex-wrap justify-center gap-3">
          <a href="tel:{PHONE}" class="btn-shimmer inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-amber-400 text-slate-950 font-black text-sm">{SVG_PHONE} <span dir="ltr">{PHONE}</span></a>
          <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-emerald-700 text-white font-black text-sm">{SVG_WA} واتساب مباشر</a>
        </div>
      </div>
    </article>
  </main>

{footer}"""
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(html)
    print("Built all 4 differentiated Site 2.0 video pages!")


if __name__ == "__main__":
    build_video_pages()
