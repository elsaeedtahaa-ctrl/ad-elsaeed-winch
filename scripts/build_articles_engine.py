# -*- coding: utf-8 -*-
import os
import sys
import json
import hashlib

sys.path.insert(0, os.path.dirname(__file__))
from build_elsaeed_helpers import (
    BASE_DIR, BLOG_DIR, DOMAIN, PHONE, WHATSAPP_LINK, EMAIL, BRAND_NAME,
    SVG_PHONE, SVG_WA, get_head, get_header, get_footer,
    generate_breadcrumbs_html, generate_local_business_schema,
    generate_faq_schema, generate_article_schema, get_customer_reviews_widget
)
import data_elsaeed_existing_23 as e23
import data_elsaeed_cairo_east_central as ec
import data_elsaeed_giza_west_newcities as gw
import data_elsaeed_corridors_governorates as cg
import data_elsaeed_guides_vehicles as gv
import data_elsaeed_cars_and_micro_zones as cm
from diagram_assets import (
    get_hydraulic_infographic_card,
    get_radar_network_infographic_card,
    get_rescue_flow_cards
)


def _normalize_items():
    items = []
    for obj in e23.EXISTING_23_TOPICS:
        items.append({
            "slug": obj["slug"],
            "title": obj["title"],
            "h1": obj["h1"],
            "cat": obj["cat"],
            "zone": obj["zone"],
            "eta": obj["eta"],
            "img": obj["img"],
            "alt": obj["alt"],
            "landmarks": obj["landmarks"],
            "workshops": obj["workshops"],
            "risk": obj["risk"],
            "angle": obj.get("angle", 0),
            "notes": obj.get("notes", ""),
        })
    special_notes = {
        "winch-6october-beverly-casa-sodic-gates": (
            "تتطلب كمبوندات بيفرلي هيلز وكازا وسوديك ويست تنسيقاً منظماً عند بوابات الدخول الأمنية مع الالتزام بسرعة السير الهادئة داخل المجمعات السكنية؛ "
            "لذا يرسل كابتن ونش السعيد بيانات الرخصة واللوحة لغرفة الأمن فور تحركه عبر محور 26 يوليو أو وصلة دهشور لضمان دخول سلس وسحب آمن للسيارات الرياضية والهجينة بزاوية 11 درجة دون أي احتكاك بالمطبات المحددة داخل الكمبوند، "
            "مع جاهزية تامة لخدمة طرازات الدفع الرباعي والسيارات الفارهة بمحيط ويست تاون وأركان بلازا وتوصيلها مباشرة إلى توكيلات طريق الواحات أو محور روض الفرج."
        ),
    }
    for row in (ec.CAIRO_EAST_CENTRAL_45 + gw.GIZA_WEST_42 + cg.CORRIDORS_GOV_42 + gv.GUIDES_VEHICLES_24 + cm.CARS_AND_MICRO_90):
        slug, title, h1, cat, zone, eta, img, alt, landmarks, workshops, risk, angle = row
        items.append({
            "slug": slug,
            "title": title,
            "h1": h1,
            "cat": cat,
            "zone": zone,
            "eta": eta,
            "img": img,
            "alt": alt,
            "landmarks": landmarks,
            "workshops": workshops,
            "risk": risk,
            "angle": angle,
            "notes": special_notes.get(slug, ""),
        })
    return items


def _clamp_title(t: str) -> str:
    if len(t) <= 64:
        return t
    parts = t.split("|")
    if len(parts) > 1 and len(parts[0].strip()) <= 64:
        return parts[0].strip()
    return t[:61].rsplit(" ", 1)[0].strip()


def _make_desc(item, seed: int) -> str:
    zone = item["zone"]
    eta = item["eta"]
    lm1 = item["landmarks"][0]
    lm2 = item["landmarks"][1] if len(item["landmarks"]) > 1 else zone
    candidates = [
        f"اتصل الآن بونش السعيد {PHONE} لطلب أسرع إنقاذ سيارات في {zone}. تغطية هيدروليك لمحيط {lm1} و{lm2} ووصول خلال {eta}.",
        f"اتصل الآن بونش السعيد {PHONE} لطلب إنقاذ سيارات في {zone} بمحيط {lm1} مع وصول خلال {eta}.",
        f"خدمة طوارئ ونش إنقاذ {PHONE} في {zone} بسطحات مجهزة 24 ساعة قرب {lm1} ووصول خلال {eta} دون إكراميات.",
        f"أقرب سطحة هيدروليك في {zone} عبر {PHONE} من السعيد للإنقاذ بمحيط {lm1} وتأمين كامل خلال {eta}.",
        f"تحتاج ونش في {zone}؟ تواصل مع {PHONE} فوراً. نوفر أوناش فلات بد لسيارات الملاكي والـ EV قرب {lm1} خلال {eta}.",
    ]
    start = seed % 4
    ordered = [candidates[start], candidates[1], candidates[2], candidates[3], candidates[4]]
    for c in ordered:
        if len(c) <= 158:
            return c
    return f"ونش إنقاذ السعيد {PHONE} في {zone}. سطحات هيدروليك مجهزة 24 ساعة ووصول خلال {eta}."[:158]


def _build_unique_prose(item, all_items, seed: int):
    zone = item["zone"]
    eta = item["eta"]
    lms = item["landmarks"]
    lm_str = "، ".join(lms)
    ws = item["workshops"]
    risk = item["risk"]
    cat = item["cat"]
    custom_note = item["notes"]

    v1 = (seed * 5) % 8
    v2 = (seed // 7 + seed % 3) % 6
    v3 = (seed // 13 + seed % 5) % 5
    v4 = (seed // 29 + seed % 7) % 5
    v5 = (seed // 41) % 6
    v6 = (seed // 19 + seed % 11) % 6

    # Completely independent multi-sentence narrative openings (6 styles)
    intros = [
        (
            f"عندما تتعطل سيارتك فجأة في نطاق <strong>{zone}</strong>، يصبح الوقت الفاصل بين طلب المساعدة ووصول المعدة الصحيحة هو العامل الحاسم لأمانك وأمان أسرتك. "
            f"تشير بيانات التشغيل لدى <strong>{BRAND_NAME}</strong> على الخط الساخن <a href=\"tel:{PHONE}\" dir=\"ltr\">{PHONE}</a> إلى أن وجود وحدات ارتكاز ميدانية بالقرب من {lms[0]} يختصر زمن الانتظار الفعلي إلى {eta} بدلاً من تضييع ساعات تحت حرارة الشمس أو زحام المساء."
        ),
        (
            f"يمر آلاف السائقين يومياً عبر <strong>{zone}</strong> ومحيط {lms[1] if len(lms)>1 else lms[0]}، وقد يواجه أي سائق موقفاً طارئاً يتوقف فيه المحرك أو تنفجر فيه فردة الكاوتش دون إنذار مسبق. "
            f"هنا يبرز الفارق الواضح لاستدعاء سطحة السعيد عبر <a href=\"tel:{PHONE}\" dir=\"ltr\">{PHONE}</a>، حيث ينطلق إليك كابتن متمرس يعرف مداخل ومخارج المنطقة جيداً."
        ),
        (
            f"الحصول على خدمة سحب محترفة في <strong>{zone}</strong> لا ينبغي أن يضعك تحت رحمة سماسرة الطرق أو الأوناش الحديدية القديمة التي تتلف المصد الأمامي. "
            f"يوفر أسطول <strong>{BRAND_NAME}</strong> سطحات هيدروليك مائلة بالكامل مع وصول قياسي خلال {eta} إلى {lms[0]} والمناطق المحيطة بها طوال 24 ساعة عبر <a href=\"tel:{PHONE}\" dir=\"ltr\">{PHONE}</a>."
        ),
        (
            f"تتميز القيادة داخل <strong>{zone}</strong> بطبيعة خاصة نظراً لتشابك الحارات المرورية واقتراب المعالم الحيوية مثل {lm_str}. "
            f"ولذلك لم تعتمد شركتنا على تمركز مركزي بعيد، بل نشرت فرق استجابة سريعة تغطي كل هذه القطاعات في غضون {eta} بمجرد مشاركة موقعك عبر الهاتف <a href=\"tel:{PHONE}\" dir=\"ltr\">{PHONE}</a>."
        ),
        (
            f"إذا واجهت عطلاً كهربائياً أو ميكانيكياً أثناء عبورك في <strong>{zone}</strong>، تذكر أن التصرف المتسرع أو الاستعانة بحبل جر تقليدي قد يضاعف خسائر الفتيس الأوتوماتيك بمبالغ باهظة. "
            f"خيارك الأسلم هو طلب ونش السعيد المجهز على رقم الطوارئ <a href=\"tel:{PHONE}\" dir=\"ltr\">{PHONE}</a> لتحصل على تحميل كامل للإطارات الأربعة ووصول في {eta}."
        ),
        (
            f"صُممت منظومة الإنقاذ لدى <strong>{BRAND_NAME}</strong> لتلبي بدقة احتياجات قائدي السيارات في <strong>{zone}</strong> سواء في ساعات النهار المزدحمة أو في الأوقات المتأخرة بعد منتصف الليل. "
            f"يتكفل طاقمنا بالوصول خلال {eta} إلى محيط {lms[0]} وتنفيذ السحب الآمن حتى {ws} دون أي رسوم غير معلنة."
        ),
        (
            f"سائقو المركبات الحديثة في <strong>{zone}</strong> يحتاجون لخدمة نقل تدرك قيمة الحساسات السفلية وهيكل السيارة؛ ولهذا خصصنا عبر <a href=\"tel:{PHONE}\" dir=\"ltr\">{PHONE}</a> وحدات مسطحة تدخل {lms[0]} وما يجاورها بسرعة وصول تبلغ {eta}."
        ),
        (
            f"من اللحظة الأولى لتوقف سيارتك قرب {lms[0]} داخل <strong>{zone}</strong>، يبدأ فريق متابعة الطوارئ بتوجيه أقرب سائق مزود بالوايرات اللينة والأحزمة الرباعية لتسليم السيارة إلى {ws} بتسعير محدد سلفاً على <a href=\"tel:{PHONE}\" dir=\"ltr\">{PHONE}</a>."
        ),
    ]

    note_para = f'<p class="font-semibold text-sky-950 bg-sky-50 border-r-4 border-sky-600 p-4 rounded-xl my-4">{custom_note}</p>' if custom_note else ""

    cat_context_map = {
        "محاور الطرق السريعة": f"الميزة التنافسية للعمل فوق <strong>{zone}</strong> هي إلمام سائقينا بمداخل الطوارئ ومخارج الكباري قبل حدوث الاختناق، مع تجهيز كل سيارة بإضاءة سقفية قوية وأقماع فسفورية عاكسة.",
        "القاهرة الجديدة والشرق": f"نظراً لانتشار الكمبوندات والسيارات الكهربائية الحديثة في <strong>{zone}</strong>، نوفر حصراً سطحات نزول منخفضة تدخل البوابات بسلاسة وتراعي حساسات الركن والبطاريات السفلية.",
        "الجيزة والشيخ زايد وأكتوبر": f"تنوع الشوارع بين التحويلات الحيوية والطرق الصحراوية المتفرعة في <strong>{zone}</strong> جعلنا نقسم المنطقة إلى مربعات تشغيل متقاربة تقلل زمن التوجه بشكل ملحوظ.",
        "وسط وجنوب وشمال القاهرة": f"تجمع الطرق التاريخية والكباري الحيوية في <strong>{zone}</strong> بين كثافة المرور وضيق الممرات، لذلك نخصص أوناشاً رشيقة سريعة الالتفاف ومجهزة لإخراج السيارة دون تعطيل الشارع.",
        "الطرق الصحراوية والمحافظات": f"خلال السفر البعيد عبر <strong>{zone}</strong> تكون سلامة الركاب واستقرار الحمولة فوق السطحة لساعات طويلة أولوية قصوى، مع مقاعد مريحة بالونش ومراجعة مستمرة لأحزمة الشد.",
        "أدلة الأعطال والفنيات": f"الالتزام بالإرشادات الهندسية الدقيقة في حالة <strong>{zone}</strong> هو الخط الفاصل بين إصلاح بسيط في الورشة وبين أعطال جسيمة تكلف عشرات الآلاف في الجيربوكس أو المحرك.",
        "دليل الوصول السريع": f"بمجرد تواصلك المباشر معنا يتم مطابقة إحداثياتك آلياً مع أقرب وحدة شاغرة في <strong>{zone}</strong> لضمان عدم إضاعة دقيقة واحدة في المكالمات الوسيطة.",
        "دليل الأسعار والتسعير": f"مبدأ الوضوح الكامل هو ما يميز تعاقدات <strong>{zone}</strong> لدينا؛ تحصل على عرض تكلفة صريح قبل تحرك الكابتن بأي حال دون مفاجآت عند التسليم.",
    }
    cat_context_html = f"<p>{cat_context_map.get(cat, '')}</p>" if cat in cat_context_map else ""

    # Section A headings & 15 varied landmark reasons
    secA_heads = [
        f"خريطة التغطية الميدانية ونقاط الارتكاز في {zone}",
        f"أماكن تمركز أوناش السعيد القريبة من {zone}",
        f"أهم الشوارع والمعالم المشمولة بالخدمة داخل {zone}",
        f"كيف تصل سطحاتنا خلال {eta} إلى قلب {zone}؟",
        f"المسارات والمداخل الأسرع للاستجابة في {zone}",
        f"نطاق التدخل الفوري لقاطرات السعيد داخل {zone}",
    ]

    lm_prefixes = ["قطاع", "محيط", "مدخل", "نقطة", "طريق"]
    lm_reasons = [
        "رصد متواصل لحركة الاختناقات الصباحية والمسائية لضمان وصول فوري دون تأخير.",
        "ممر دخول مرن يتماشى مع أبعاد السطحات الحديثة دون إعاقة حركة السير الجانبية.",
        "توجيه أقرب وحدة ارتكاز مزودة بالهيدروليك المنخفض عند مشاركة موقعك عبر واتساب.",
        "ربط مباشر بمسارات التحويل المتجهة نحو تجمعات الورش ومراكز الخدمة.",
        "تأمين ليلي مزود بالأقماع الفسفورية والإشارات المضيئة حتى تمام التحميل.",
        "تغطية مخصصة للأنفاق ومخارج الكباري المعرضة للتوقف المفاجئ وقت الذروة.",
        "انتشار سيارات خفيفة المناورة لتلافي ضيق المساحات أو الصفوف المزدوجة.",
        "تأهب دائم طوال الفجر وعطلات نهاية الأسبوع لخدمة الأسر والعائدين من السفر.",
        "توثيق مسافة التحرك بدقة لضمان أقل تكلفة ممكنة على العميل دون زيادة.",
        "فحص جاهزية أحزمة القماش وبكرات التزحلق قبل التعامل مع حالات التعثر.",
        "سرعة الخروج من المواقف السفلية والجانبية المزدحمة بأدوات سحب لطيفة.",
        "تنسيق لحظي عبر غرفة العمليات لتجنب الإغلاقات والتحويلات المرورية المؤقتة.",
        "نقل مباشر وآمن إلى التوكيلات الرسمية أو الورش المستقلة وفق رغبة السائق.",
        "توفير كباتن على دراية كاملة بكل الشوارع الجانبية والاختصارات الحيوية.",
        "حماية تامة للسيارات الجديدة والهجينة من أي ملامسة أسفل الشاسيه.",
    ]
    landmark_bullets = []
    for i, lm in enumerate(lms):
        pref = lm_prefixes[(seed + i) % len(lm_prefixes)]
        reason = lm_reasons[(seed * 3 + i * 5) % len(lm_reasons)]
        landmark_bullets.append(f"<li><strong>{pref} {lm}:</strong> {reason}</li>")

    secA_bodies = [
        f"<p>يرتكز تشغيلنا في <strong>{zone}</strong> على تحليل مسارات السير الفعلية وتفادي بؤر الزحام التقليدية. وتغطي وحداتنا النقاط التالية:</p><ul>{''.join(landmark_bullets)}</ul>",
        f"<p>تتيح مواقع التمركز الاستراتيجية قرب <strong>{lms[0]}</strong> اختصار وقت الرحلة، فيما يضمن تتبع الكابتن للخرائط الحيّة تخطي الإغلاقات نحو:</p><ol>{''.join(landmark_bullets)}</ol>",
        f"<p>يواجه السائقون تحدياً حقيقياً عند التوقف بسبب <em>{risk}</em>؛ ولذا تتمركز سياراتنا بالقرب من المواقع الآتية في {zone}:</p><ul>{''.join(landmark_bullets)}</ul>",
        f"<p>عقب استلام اتصالك لدى <a href=\"/\">ونش السعيد للإنقاذ</a> نرصد أقرب شاحنة لسيارتك حول المعالم التالية لتحقيق زمن {eta}:</p><ul>{''.join(landmark_bullets)}</ul>",
        f"<p>سواء توقفت مركبتك بمحاذاه {lms[0]} أو قرب {lms[-1]}، تتعامل فرقنا باحترافية مع خطر <em>{risk}</em> وتشمل تغطيتها المواقع التالية:</p><ol>{''.join(landmark_bullets)}</ol>",
    ]

    mid_ctas = [
        (f"خط الطوارئ الفوري في {zone}", f"أقرب سطحة إليك تصلك خلال {eta}", "إرسال GPS واتساب"),
        (f"استغاثة سريعة لمحيط {lms[0]}", f"انطلاق فوري ووصول مضمون في {eta}", "موقع واتساب مباشر"),
        (f"إنقاذ سيارات السعيد — {zone}", f"سطحة هيدروليك متأهبة الآن ({eta})", "أرسل موقعك بالواتساب"),
        (f"تحتاج سحباً آمناً نحو {ws}؟", f"نغطي {zone} طوال 24 ساعة", "شارك اللوكيشن الآن"),
        (f"طلب ونش موثوق دون وسطاء في {zone}", f"اتصل المباشر لتسعير واضح ووصول {eta}", "واتساب غرفة العمليات"),
    ]
    cta_lbl, cta_sub, cta_wa = mid_ctas[v5 % len(mid_ctas)]

    # Section B: Risk & Technical Equipment Comparison (5 distinct structures)
    secB_heads = [
        f"بروتوكول التعامل مع مخاطر {zone} وحماية العفشة والفتيس",
        f"تجهيزات السحب الهيدروليكية المناسبة لطبيعة {zone}",
        f"تجنب أضرار السحب العشوائي أثناء التوقف في {zone}",
        f"معايير الأمان المعتمدة في أوناش السعيد بنطاق {zone}",
        f"حماية سيارتك الملاكي أو الكهربائية من الاحتكاك والجر",
    ]

    secB_bodies = [
        (
            f"<p>أبرز ما يميز طبيعة التوقف هنا هو احتمالية مواجهة: <strong>{risk}</strong>. ولأن السحب التقليدي بسلاسل حديدية أو الخطافات يضر بالمقصات وبصندوق التروس، نعتمد حصراً على سطحة هيدروليك متطورة تنخفض حتى سطح الأسفلت وتستقبل الإطارات الأربعة عبر منزلقات ناعمة نحو منصة السحب دون خدش.</p>"
            f"<p>بعد صعود السيارة بأمان، يتم تثبيت الإطارات بواسطة أربع أحزمة نايلون مقواة ومقاومة للانزلاق دون ملامسة الإكصدامات أو البطارية السفلية في السيارات الكهربائية والهجينة.</p>"
        ),
        (
            f"<div class=\"overflow-x-auto my-5\"><table class=\"w-full text-sm text-right border-collapse border border-slate-200 rounded-xl overflow-hidden\">"
            f"<thead><tr class=\"bg-sky-800 text-white\"><th class=\"p-3\">معيار الأمان الميداني</th><th class=\"p-3\">تطبيق ونش السعيد في {zone}</th></tr></thead>"
            f"<tbody class=\"divide-y divide-slate-200 text-slate-800\">"
            f"<tr><td class=\"p-3 font-bold text-slate-950\">طبيعة التحدي</td><td class=\"p-3\">{risk}</td></tr>"
            f"<tr class=\"bg-slate-50\"><td class=\"p-3 font-bold text-slate-950\">زاوية تحميل السطحة</td><td class=\"p-3\">نزول هيدروليكي مسطح 11° لحماية الدفاشير والشاسيه المنخفض</td></tr>"
            f"<tr><td class=\"p-3 font-bold text-slate-950\">وجهة التوصيل المعتادة</td><td class=\"p-3\">{ws}</td></tr>"
            f"<tr class=\"bg-slate-50\"><td class=\"p-3 font-bold text-slate-950\">التسعير المعتمد</td><td class=\"p-3\">اتفاق هاتفي نهائي على {PHONE} دون إكراميات إجبارية</td></tr>"
            f"</tbody></table></div>"
        ),
        (
            f"<p>يقع كثير من قائدي المركبات في خطأ قبول أي ونش عابر حين يواجهون مشكلة <em>{risk}</em>؛ والنتيجة المعتادة هي انحناء المقص أو تمزق كابل الحساسات السفلية. فريقنا يتبع خطة ميدانية صارمة تبدأ بوضع أقماع التحذير الفسفورية قبل البدء، ثم تحرير الجيربوكس بهدوء واستخدام زلاجات العجل إذا تطلب العطل ذلك.</p>"
            f"<p>وبعد التثبيت الرباعي تتجه الوحدة بسلاسة نحو <strong>{ws}</strong> أو إلى باب منزلك بناءً على اختيارك المباشر.</p>"
        ),
        (
            f"<div class=\"grid grid-cols-1 sm:grid-cols-2 gap-4 my-5\">"
            f"<div class=\"bg-sky-50 border border-sky-200 rounded-xl p-4\"><h3 class=\"text-base font-extrabold text-sky-900 mt-0 mb-1\">تأمين محيط العطل</h3><p class=\"text-sm text-slate-700 mb-0\">إضاءة تحذيرية ساطعة وأقماع عاكسة لتلافي خطر {risk} قبل ملامسة السيارة.</p></div>"
            f"<div class=\"bg-sky-50 border border-sky-200 rounded-xl p-4\"><h3 class=\"text-base font-extrabold text-sky-900 mt-0 mb-1\">التحميل والتسليم</h3><p class=\"text-sm text-slate-700 mb-0\">نقل متوازن للإطارات الأربع حتى {ws} وفق <a href=\"/services.html\">مواصفات الخدمة</a>.</p></div>"
            f"</div>"
        ),
        (
            f"<p>خلال التعامل مع التحديات الحقيقية للطريق مثل <em>{risk}</em>، نختار بين السطحة القياسية وأوناش الرفع المتزنة تبعاً لارتفاع السيارة عن الأرض وحالة الإطارات. يمكنك أيضاً مراجعة <a href=\"/videos/winch-elsaeed-towing-action.html\">فيديو التوثيق العملي للرفع</a> لتطمين قلبك قبل وصول الكابتن، إذ يضمن التثبيت القماشي عزل الشاسيه تماماً عن اهتزازات الطريق حتى الوصول إلى {ws}.</p>"
        ),
    ]

    # Section C: Pricing & Local Destinations (5 variations)
    secC_heads = [
        f"التكلفة الشفافة وتوصيل سيارتك إلى {ws}",
        f"كم سعر ونش الإنقاذ في {zone} وسياسة التسعير؟",
        f"خيارات التوصيل لمراكز الصيانة من {zone} بدون استغلال",
        f"تفاصيل الحساب العادل لمشوار الونش داخل وخارج {zone}",
        f"دليل تسعير السحب نحو {ws} بخصومات السعيد",
    ]

    secC_bodies = [
        f"<p>نرفض بشكل قاطع مبدأ تغيير السعر بعد رفع السيارة؛ بمجرد مكالمتك لخدمة عملاء <a href=\"/pricing.html\">دليل أسعار ونش السعيد</a> يتم احتساب التكلفة العادلة بدقة اعتماداً على نقطة توقفك في {zone} والمسافة الفعلية حتى <strong>{ws}</strong>، بالإضافة إلى فئة السيارة ووضع العجل. يلتزم الكابتن التزاماً تاماً بالرقم المتفق عليه هاتفياً بدون طلب أي مبالغ إضافية عند التنزيل.</p>",
        f"<p>تبدأ رحلة التوفير في تكلفة السحب بالاعتماد على أقرب وحدة متمركزة في نطاق <strong>{zone}</strong> كي لا تدفع ثمن انتقال ونش قادم من أطراف المحافظة. ولأصحاب السيارات المنقولة لمسافات أبعد من {ws} أو بين المحافظات، نطبق تخفيضاً مباشراً يصل إلى 20% مع إتاحة <a href=\"/contact.html\">طلب التسعير الفوري عبر واتساب</a> في 30 ثانية.</p>",
        f"<p>يشكو بعض السائقين من الغموض في تسعير الأوناش العشوائية، ولذا صممنا آلية واضحة: السعر الأساسي يشمل التحرك لمحيط {lms[0]}، الرفع الهيدروليكي الآمن، والتوصيل المباشر إلى <strong>{ws}</strong>. ولتفاصيل أكثر عن باقات المحافظات والشركات يرجى تفقد <a href=\"/blog/winch-offers-discounts-cairo.html\">صفحة العروض والخصومات لعام 2026</a> أو الاتصال على <a href=\"tel:{PHONE}\" dir=\"ltr\">{PHONE}</a>.</p>",
        f"<p>يُحسب سعر نقل سيارتك من <strong>{zone}</strong> استناداً لثلاثة معايير مكشوفة: أولاً طول المسافة الكيلومترية حتى وجهتك في {ws}، ثانياً وزن المركبة (سيدان، SUV، أو فان تجاري)، وثالثاً ما إذا كانت السيارة تستجيب للفك على وضع N أو تتطلب زلاجات عجل مخصصة. ولا توجد أي رسوم مخفية على الساعات الليلية أو العطلات الرسمية.</p>",
        f"<p>سواء كنت تقصد ورشتك الخاصة في <strong>{ws}</strong> أو تفضل نقل السيارة لباب منزلك لحين بدء العمل في الصباح، ستحصل عبر <a href=\"/coverage.html\">خريطة تغطية السعيد</a> على أقل تعريفة متناسبة مع جودة السطحة الهيدروليكية الجديدة وأمان حمولتك.</p>",
        f"<p>لتوفير أعلى درجات الشفافية لسائقي <strong>{zone}</strong>، تصدر إدارة الحركة تأكيداً بالسعر الكامل لرحلة الإنقاذ نحو <strong>{ws}</strong> فور مشاركة إحداثيات الخريطة، دون أي إضافات تخص فترات الذروة أو الانتظار القصير.</p>",
    ]

    # Section D (Pre-arrival safety tips - 6 totally separate narratives!)
    prep_sections = [
        (
            f"تأمين المركبة لحين وصول ونش {zone}",
            f"<p>حتى تقضي الدقائق الفاصلة في أمان قرب {lms[0]}، ثبّت السيارة أقصى اليمين وافتح إشارات الطوارئ الرباعية ولا تحاول دفع السيارة باليد وسط السير عند مواجهة {risk}. يفضل خروج الركاب من جهة الرصيف وتفقد <a href=\"/blog/emergency-breakdown-tips.html\">نصائح الأمان الميداني</a>، ثم أرسل علامة الموقع على الواتساب.</p>"
        ),
        (
            f"إرشادات عملية قبل صعود السيارة على السطحة في {zone}",
            f"<p>قبل أن تبدأ عملية الرفع داخل {zone} تأكد من تحرير فرامل اليد ووضع عصا الفتيس على الحياد إن أمكن، واجمع المتعلقات المهمة من تابلوه السيارة. للمزيد حول الحماية الفنية راجع <a href=\"/blog/winch-automatic-gearbox-towing.html\">دليل سحب السيارات الأوتوماتيك</a> أو اطلب توجيه الفني.</p>"
        ),
        (
            f"نصيحة كباتن السعيد لسائقي {zone} عند التوقف المفاجئ",
            f"<p>لا تقبل أي عرض قطر تقليدي بالحبل أو الشوكة من سيارة عابرة بجوار {lms[1] if len(lms)>1 else lms[0]} لما يسببه من كسر للإكصدام والرادياتير. انتظر قليلاً لوصول السطحة خلال {eta} واستفد كذلك من مراجعة <a href=\"/blog/winch-how-to-choose-trusted-winch.html\">معايير اختيار الونش الآمن بدون سماسرة</a>.</p>"
        ),
        (
            f"قائمة تحضير مختصرة لركاب {zone} في الطوارئ",
            f"<p>جهز رخصة السيارة وأطفئ التكييف والأجهزة الكهربائية فور توقف المحرك للحفاظ على شحنة البطارية الكافية لتشغيل أضواء الانتظار حتى يصل السائق إلى {lms[0]}. وتعرف على طرق اختيار نوع السطحة في <a href=\"/blog/winch-flatbed-vs-wheel-lift.html\">الفرق بين السطحة والشوكة</a>.</p>"
        ),
        (
            f"الوقاية من حوادث الاصطدام الثانوي بمحيط {zone}",
            f"<p>في نقاط الازدحام أو المنعطفات السريعة كـ {lms[0]} ضع مثلث التحذير العاكس خلف السيارة بحوالي ثلاثين خطوة على الأقل لتنبيه القادمين من الخلف، خاصة أثناء حالات {risk}. وشارك تفاصيل المركبة عبر <a href=\"/contact.html\">نموذج المتابعة الفوري</a>.</p>"
        ),
        (
            f"خطوات سريعة لإتمام السحب وتوصيلك إلى {ws}",
            f"<p>عند وصول كابتن السعيد إلى {zone} لا تستغرق خطوة التثبيت غير بضع دقائق؛ أخبره مسبقاً عن وجهتك نحو {ws} وأكد وجود مفتاح الجر الموجود بالحقيبة أو دعه يستخدم أحزمة الإطارات الحديثة، كما يمكنك مشاهدة <a href=\"/videos/winch-elsaeed-rapid-dispatch.html\">فيديو سرعة الانطلاق</a>.</p>"
        ),
    ]
    prep_h, prep_p = prep_sections[(seed // 17) % len(prep_sections)]

    # Section E: Related Neighbors
    idx = all_items.index(item)
    total = len(all_items)
    same_cat = [x for x in all_items if x["cat"] == cat and x["slug"] != item["slug"]]
    neighbors = []
    for step in (1, 3, 5, 7, 11, 17):
        if same_cat:
            cand = same_cat[(idx + step) % len(same_cat)]
            if cand not in neighbors:
                neighbors.append(cand)
    for off in (13, 29, 59):
        c = all_items[(idx + off) % total]
        if c["slug"] != item["slug"] and c not in neighbors:
            neighbors.append(c)
    neighbors = neighbors[:7]

    related_html_items = "".join(
        f'<a href="/blog/{nb["slug"]}.html" class="block p-3.5 rounded-xl bg-slate-50 border border-slate-200 hover:border-sky-500 hover:bg-sky-50 transition no-underline">'
        f'<span class="block text-sm font-extrabold text-slate-950">{nb["h1"]}</span>'
        f'<span class="text-xs font-bold text-sky-700">تغطية {nb["zone"]} ({nb["eta"]}) ←</span></a>'
        for nb in neighbors
    )

    faq_headings = [
        f"أسئلة متكررة حول طلب ونش السعيد في {zone}",
        f"استفسارات شائعة لسائقي السيارات بنطاق {zone}",
        f"أهم ما تسأل عنه قبل استدعاء سطحة في {zone}",
        f"إجابات سريعة حول الإنقاذ والتسعير داخل {zone}",
        f"تفاصيل الوصول والأمان لمنطقة {zone}",
    ]
    faq_h = faq_headings[(seed // 23) % len(faq_headings)]

    rel_headings = [
        f"أدلة مناطق ومحاور مرتبطة بتغطية {cat}",
        f"نقاط تغطية وأدلة أخرى تهمك في {cat}",
        f"استكشف محاور قريبة وموضوعات شبيهة",
        f"صفحات إرشاد إضافية ضمن {cat}",
    ]
    rel_h = rel_headings[(seed // 31) % len(rel_headings)]

    # Dynamic FAQs mixed across 9 completely distinct question/answer templates
    faq_bank = [
        (
            f"ما هو زمن وصول ونش السعيد داخل {zone} الآن؟",
            f"بفضل انتشارنا بمحيط {lms[0]}، تستغرق أقرب وحدة لدينا {eta} للوصول إلى موقعك في {zone}. للمتابعة الحية اتصل على {PHONE}."
        ),
        (
            f"هل تتوفرون ليلاً لسحب سيارة في {zone} نحو {ws}؟",
            f"بكل تأكيد، تعمل غرفة طوارئ ونش السعيد 24 ساعة يومياً بدون إجازات لنقل سيارتك من {zone} إلى {ws} أو لأي محافظة أخرى."
        ),
        (
            f"كيف تحمي سطحة السعيد سيارتي إذا واجهت مشكلة {risk}؟",
            f"نعتمد سطحة هيدروليك مائلة للأسفل مع أربطة إطارات قماشية مخصصة ترفع العجلات الأربع دون احتكاك للبودي أو تضرر العفشة."
        ),
        (
            f"كيف أعرف تكلفة السحب من {zone} قبل تحرك الونش؟",
            f"بمكالمة واحدة على {PHONE} أو مشاركة موقع واتساب نحدد السعر النهائي وفق المسافة وفئة السيارة قبل مغادرة الكابتن لمكانه."
        ),
        (
            f"هل تخدمون السيارات الكهربائية والـ SUV في محيط {lms[1] if len(lms)>1 else zone}؟",
            f"نعم، تجهيزاتنا تنقل سيارات الدفع الرباعي والكهربائية بأمان تام مع الحفاظ على البطارية السفلية ونظام الدفع الكلي."
        ),
        (
            f"هل تطلبون إكراميات إضافية بعد إنزال السيارة في {ws}؟",
            f"لا نهائياً؛ السعر المتفق عليه هاتفياً شامل كل مراحل التحميل والتوصيل دون أي إكراميات أو رسوم مفاجئة عند التسليم."
        ),
        (
            f"ماذا لو كانت السيارة لا تدور ومقودها مقفل في {zone}؟",
            f"نزود وحداتنا بزلاجات عجل وشاحن بوستر ومعدات تحرير الجيربوكس لتحميل السيارة بمرونة كاملة دون جر على الأسفلت."
        ),
        (
            f"هل يصدر ونش السعيد فاتورة رسمية للشركات عن مشاوير {zone}؟",
            f"نعم نوفر فاتورة إلكترونية موثقة للشركات والمعارض وأساطيل التأجير بمجرد التنسيق عبر {EMAIL} أو {PHONE}."
        ),
        (
            f"هل يمكنني مرافقة سيارتي داخل كابينة الونش حتى {ws}؟",
            f"نعم، يتسع صالون الكابينة المكيف لمرافقة صاحب المركبة وأحد أفراد أسرته بأمان وراحة طوال الرحلة."
        ),
    ]
    faqs = [faq_bank[(seed + j * 2) % len(faq_bank)] for j in range(4)]

    # Compose clean unique HTML article sections (also rotating order of B and C!)
    secA_block = f"<h2>{secA_heads[v2]}</h2>\n{secA_bodies[v3]}"
    secB_block = f"<h2>{secB_heads[v3]}</h2>\n{secB_bodies[v4]}"
    secC_block = f"<h2>{secC_heads[v4]}</h2>\n{secC_bodies[v6]}"
    middle_flow = f"{secA_block}\n{secB_block}\n{secC_block}" if (seed % 2 == 0) else f"{secA_block}\n{secC_block}\n{secB_block}"

    diag_choice = seed % 3
    diag_html = (
        get_rescue_flow_cards() if diag_choice == 0 else (
            get_hydraulic_infographic_card() if diag_choice == 1 else get_radar_network_infographic_card()
        )
    )
    diag_caption = (
        f"مراحل وبروتوكول إنقاذ سيارات {zone} مع فريق ونش السعيد في 4 خطوات:"
        if diag_choice == 0 else (
            f"مقارنة هندسية بالأشعة السينية لرفع سيارات {zone} عبر سطحة 11° مقابل السحب التقليدي:"
            if diag_choice == 1 else f"توزيع نقاط ارتكاز ومؤشر سرعة استجابة السعيد لنطاق {zone}:"
        )
    )

    reviews_block = get_customer_reviews_widget(zone, lms[0], ws, eta, seed=seed)

    html_body = f"""
      <p class="lead text-base sm:text-lg font-medium text-slate-800 leading-relaxed">{intros[v1]}</p>
      {note_para}
      {cat_context_html}

      <div class="my-6 bg-gradient-to-br from-sky-50 to-white text-slate-900 rounded-2xl p-6 border border-sky-200 flex flex-col sm:flex-row items-center justify-between gap-4 shadow-sm">
        <div>
          <span class="text-xs font-extrabold text-sky-800 block mb-1">{cta_lbl}</span>
          <p class="text-base font-black text-slate-950 m-0">{cta_sub}</p>
        </div>
        <div class="flex flex-wrap gap-2.5 shrink-0">
          <a href="tel:{PHONE}" class="btn-shimmer inline-flex items-center gap-1.5 px-5 py-2.5 rounded-xl bg-amber-400 text-slate-950 font-black text-sm no-underline">{SVG_PHONE} <span class="inline" dir="ltr">{PHONE}</span></a>
          <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-1.5 px-5 py-2.5 rounded-xl bg-emerald-700 text-white font-black text-sm no-underline">{SVG_WA} <span>{cta_wa}</span></a>
        </div>
      </div>

      {middle_flow}

      <div class="my-7">
        <p class="text-sm font-black text-sky-900 mb-3">{diag_caption}</p>
        {diag_html}
      </div>

      <h2>{prep_h}</h2>
      {prep_p}

      {reviews_block}

      <h2>{faq_h}</h2>
      <div class="space-y-3 my-4">
        {"".join(f'<details class="group bg-slate-50 border border-slate-200 rounded-xl p-4"><summary class="font-extrabold text-slate-950 cursor-pointer list-none flex justify-between items-center"><span>{fq}</span><span class="text-sky-700 font-black transition-transform group-open:rotate-45 inline-block" aria-hidden="true">+</span></summary><p class="mt-2.5 pt-2.5 border-t border-slate-200 text-sm text-slate-700 mb-0">{fa}</p></details>' for fq, fa in faqs)}
      </div>

      <h2>{rel_h}</h2>
      <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 my-4">
        {related_html_items}
      </div>

      {"".join([
        f'<div class="mt-6 pt-5 border-t border-slate-200 flex flex-wrap gap-2 text-xs font-bold">'
        f'<a href="/" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">الصفحة الرئيسية</a>'
        f'<a href="/services.html" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">الخدمات</a>'
        f'<a href="/coverage.html" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">التغطية</a>'
        f'<a href="/pricing.html" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">الأسعار</a>'
        f'<a href="/blog/" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">الأدلة</a>'
        f'<a href="/videos/winch-elsaeed-highway-rescue.html" class="px-3.5 py-2 rounded-lg bg-sky-700 text-white no-underline">التوثيق المرئي</a>'
        f'</div>',
        f'<div class="mt-6 pt-5 border-t border-slate-200 flex flex-wrap gap-2 text-xs font-bold">'
        f'<a href="/" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">الرئيسية</a>'
        f'<a href="/services.html" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">أنواع الأوناش</a>'
        f'<a href="/coverage.html" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">مناطقنا</a>'
        f'<a href="/pricing.html" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">حاسبة التكلفة</a>'
        f'<a href="/blog/" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">مكتبة المقالات</a>'
        f'<a href="/contact.html" class="px-3.5 py-2 rounded-lg bg-sky-700 text-white no-underline">تواصل معنا</a>'
        f'</div>',
        f'<div class="mt-6 pt-5 border-t border-slate-200 flex flex-wrap gap-2 text-xs font-bold">'
        f'<a href="/" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">السعيد للإنقاذ</a>'
        f'<a href="/services.html" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">سطحة هيدروليك</a>'
        f'<a href="/coverage.html" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">خريطة القاهرة</a>'
        f'<a href="/pricing.html" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">تعريفة النقل</a>'
        f'<a href="/about.html" class="px-3.5 py-2 rounded-lg bg-slate-100 text-slate-900 hover:bg-sky-100 no-underline">عن الشركة</a>'
        f'<a href="/videos/winch-elsaeed-ai-promo.html" class="px-3.5 py-2 rounded-lg bg-sky-700 text-white no-underline">شاهد الأسطول</a>'
        f'</div>',
      ][(seed // 11) % 3])}
    """
    return html_body, faqs


def build_articles_and_blog_index():
    os.makedirs(BLOG_DIR, exist_ok=True)
    items = _normalize_items()

    for idx, item in enumerate(items):
        slug = item["slug"]
        title = _clamp_title(item["title"])
        seed = int(hashlib.md5(slug.encode("utf-8")).hexdigest()[:8], 16) + idx
        desc = _make_desc(item, seed)
        canonical_url = f"{DOMAIN}/blog/{slug}.html"
        thumb_rel = f"/assets/images/thumbs/{item['img']}"
        thumb_abs = f"{DOMAIN}{thumb_rel}"

        body_html, faqs = _build_unique_prose(item, items, seed)

        head = get_head(
            title=title,
            description=desc,
            canonical_url=canonical_url,
            is_subfolder=True,
            preload_img=thumb_rel,
            keywords=f"{item['zone']}, ونش انقاذ {item['zone']}, {BRAND_NAME}, {PHONE}",
            og_image=thumb_abs
        )
        local_schema = generate_local_business_schema(item["h1"], canonical_url, area_name=item["zone"])
        faq_schema = generate_faq_schema(faqs)
        art_schema = generate_article_schema(item["h1"], desc, canonical_url, thumb_abs)
        breadcrumbs = generate_breadcrumbs_html([
            ("الرئيسية", "/"),
            ("دليل الإنقاذ والمقالات", "/blog/"),
            (item["zone"], None)
        ], is_subfolder=True)
        header = get_header(active_page="blog", is_subfolder=True)
        footer = get_footer(is_subfolder=True)

        full_html = f"""{head}
{local_schema}
{faq_schema}
{art_schema}
</head>
<body class="bg-slate-50 text-slate-900 antialiased">
{header}
{breadcrumbs}

  <main id="main-content" class="max-w-5xl mx-auto px-4 py-8 sm:py-10">
    <article class="bg-white border border-slate-200 rounded-2xl overflow-hidden shadow-sm">
      <div class="bg-gradient-to-br from-sky-50 via-white to-cyan-50 text-slate-900 p-6 sm:p-10 border-b border-slate-200">
        <div class="flex flex-wrap items-center gap-2 mb-3">
          <span class="px-3 py-1 rounded-full bg-white border border-sky-200 text-sky-800 text-xs font-extrabold">{item['cat']}</span>
          <span class="px-3 py-1 rounded-full bg-amber-400 text-slate-950 text-xs font-black">زمن الوصول: {item['eta']}</span>
        </div>
        <h1 class="text-2xl sm:text-3xl lg:text-4xl font-black text-slate-950 mb-4">{item['h1']}</h1>
        <p class="text-sm sm:text-base text-slate-700 leading-relaxed mb-5">{desc}</p>
        <div class="flex flex-wrap gap-3">
          <a href="tel:{PHONE}" class="btn-shimmer inline-flex items-center gap-2 px-5 py-3 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-sm shadow">
            {SVG_PHONE}
            <span>اطلب الونش: <span dir="ltr">{PHONE}</span></span>
          </a>
          <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-2 px-5 py-3 rounded-xl bg-emerald-700 hover:bg-emerald-600 text-white font-black text-sm shadow">
            {SVG_WA}
            <span>مشاركة اللوكيشن واتساب</span>
          </a>
        </div>
      </div>

      <div class="aspect-[4/3] max-h-[420px] w-full bg-slate-100 overflow-hidden">
        <img src="{thumb_rel}" alt="{item['alt']}" width="560" height="420" fetchpriority="high" decoding="sync" class="w-full h-full object-cover">
      </div>

      <div class="p-6 sm:p-10 article-prose">
        {body_html}
      </div>
    </article>
  </main>

{footer}"""

        with open(os.path.join(BLOG_DIR, f"{slug}.html"), "w", encoding="utf-8") as f:
            f.write(full_html)

    # Build Rich Category-Grouped Blog Hub: /blog/index.html (Daylight Pearl)
    by_cat = {}
    for item in items:
        by_cat.setdefault(item["cat"], []).append(item)

    sections_html = []
    cat_pills = []
    for c_idx, (cat_name, cat_items) in enumerate(by_cat.items(), 1):
        anchor_id = f"cat-{c_idx}"
        cat_pills.append(
            f'<a href="#{anchor_id}" class="px-3.5 py-2 rounded-xl bg-white border border-slate-200 hover:border-sky-500 text-slate-900 text-xs sm:text-sm font-bold shadow-sm transition">{cat_name} ({len(cat_items)})</a>'
        )
        cards = []
        for it in cat_items:
            cards.append(
                f'<a href="/blog/{it["slug"]}.html" data-blog-card data-search-text="{it["h1"]} {it["zone"]} {it["cat"]}" class="glass-pearl rounded-2xl overflow-hidden flex flex-col justify-between group">'
                f'<div><div class="relative aspect-[16/10] bg-slate-100 overflow-hidden">'
                f'<img src="/assets/images/cards/{it["img"]}" alt="{it["alt"]}" width="420" height="262" loading="lazy" class="w-full h-full object-cover group-hover:scale-105 transition duration-300">'
                f'<span class="absolute top-2.5 right-2.5 px-2 py-0.5 rounded bg-amber-400 text-slate-950 text-[11px] font-black">{it["eta"]}</span></div>'
                f'<div class="p-4"><h3 class="text-sm sm:text-base font-extrabold text-slate-950 group-hover:text-sky-700 transition mb-1">{it["h1"]}</h3>'
                f'<p class="text-xs text-slate-600 font-bold">{it["zone"]}</p></div></div>'
                f'<div class="px-4 pb-3.5 pt-2 border-t border-slate-100 text-xs font-extrabold text-sky-700 group-hover:text-sky-900 transition">قراءة الدليل الكامل ←</div></a>'
            )
        sections_html.append(
            f'<section id="{anchor_id}" data-blog-section class="mb-12">'
            f'<div class="flex items-center justify-between border-b border-slate-200 pb-3 mb-6">'
            f'<h2 class="text-xl sm:text-2xl font-black text-slate-950">{cat_name}</h2>'
            f'<span data-section-count class="px-3 py-1 rounded-full bg-sky-50 border border-sky-200 text-sky-800 text-xs font-extrabold">{len(cat_items)} مقال</span></div>'
            f'<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-5">{"".join(cards)}</div>'
            f'</section>'
        )

    hub_canon = f"{DOMAIN}/blog/"
    hub_head = get_head(
        title=f"دليل وأرشيف مقالات ونش إنقاذ السعيد | {PHONE}",
        description=f"تصفح {len(items)} دليلاً شاملاً لمناطق تغطية ونش إنقاذ السعيد {PHONE} في القاهرة والجيزة والطرق السريعة والمحافظات وإرشادات سحب السيارات الآمن.",
        canonical_url=hub_canon,
        is_subfolder=True,
        keywords="دليل ونش انقاذ, مقالات ونش السعيد, تغطية مناطق ونش انقاذ مصر"
    )
    hub_breadcrumbs = generate_breadcrumbs_html([("الرئيسية", "/"), ("دليل الإنقاذ والمقالات", None)], is_subfolder=True)
    hub_schema = generate_local_business_schema("أرشيف مقالات ونش السعيد", hub_canon)

    hub_html = f"""{hub_head}
{hub_schema}
</head>
<body class="bg-slate-50 text-slate-900 antialiased">
{get_header(active_page="blog", is_subfolder=True)}
{hub_breadcrumbs}

  <main id="main-content" class="max-w-7xl mx-auto px-4 py-8 sm:py-10">
    <div class="glass-pearl bg-gradient-to-br from-sky-50 to-white text-slate-900 rounded-3xl p-6 sm:p-10 mb-10 border border-sky-200">
      <span class="inline-block px-3 py-1 rounded-full bg-amber-400 text-slate-950 text-xs font-black mb-3">موسوعة التغطية والإنقاذ السريع</span>
      <h1 class="text-2xl sm:text-4xl font-black text-slate-950 mb-3">أدلة ونش إنقاذ السعيد في مصر ({len(items)} منطقة ودليل متخصص)</h1>
      <p class="text-sm sm:text-base text-slate-700 max-w-3xl mb-5">
        اختر منطقتك، الطريق السريع، أو طراز سيارتك لمعرفة نقاط تمركز أوناش السعيد القريبة، زمن الوصول، وإرشادات الرفع الهيدروليكي، أو اطلب النجدة فوراً على <a href="tel:{PHONE}" class="text-sky-800 font-black underline" dir="ltr">{PHONE}</a>.
      </p>
      <div class="flex flex-col sm:flex-row gap-3 mb-5 max-w-2xl">
        <label for="blog-search-input" class="sr-only">ابحث عن منطقتك أو نوع سيارتك</label>
        <input id="blog-search-input" type="search" placeholder="ابحث باسم منطقتك أو سيارتك (مثال: التجمع، مرسيدس، الدائري، أكتوبر...)" class="flex-1 px-4 py-3 rounded-xl bg-white border border-slate-300 text-slate-900 text-sm font-bold focus:outline-none focus:border-sky-600 shadow-sm">
        <span id="blog-search-count" class="px-4 py-3 rounded-xl bg-sky-700 text-white text-sm font-black shrink-0 text-center">{len(items)} دليل متاح</span>
      </div>
      <div class="flex flex-wrap gap-2">
        {"".join(cat_pills)}
      </div>
    </div>

    {"".join(sections_html)}

    <section class="glass-pearl bg-gradient-to-br from-sky-50 to-white text-slate-950 rounded-3xl p-6 sm:p-8 text-center mt-8 border border-sky-200">
      <h2 class="text-xl sm:text-2xl font-black mb-2">هل تحتاج ونش إنقاذ فوري في أي من هذه المناطق؟</h2>
      <p class="text-sm text-slate-700 mb-5">اتصل بغرفة طوارئ {BRAND_NAME} لتحريك أقرب سطحة إليك خلال 15 دقيقة.</p>
      <div class="flex flex-wrap justify-center gap-3">
        <a href="tel:{PHONE}" class="btn-shimmer inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-amber-400 text-slate-950 font-black text-sm">{SVG_PHONE} اتصل الآن: <span dir="ltr">{PHONE}</span></a>
        <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-emerald-700 text-white font-black text-sm">{SVG_WA} لوكيشن واتساب</a>
      </div>
    </section>
  </main>

{get_footer(is_subfolder=True)}"""

    with open(os.path.join(BLOG_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(hub_html)

    print(f"Successfully generated {len(items)} unique articles + /blog/index.html!")


if __name__ == "__main__":
    build_articles_and_blog_index()
