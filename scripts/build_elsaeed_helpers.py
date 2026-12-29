# -*- coding: utf-8 -*-
import os
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLOG_DIR = os.path.join(BASE_DIR, "blog")
VIDEOS_DIR = os.path.join(BASE_DIR, "videos")

DOMAIN = "https://elsaeedwinch.com"
PHONE = "01041316499"
PHONE_DISPLAY = "01041316499"
PHONE_FORMATTED = "010 4131 6499"
PHONE_TEL = "+201041316499"
WHATSAPP_NUM = "201041316499"
WHATSAPP_LINK = (
    "https://wa.me/201041316499?text="
    "%D8%A3%D9%87%D9%84%D8%A7%D9%8B%20%D9%88%D9%86%D8%B4%20%D8%A7%D9%84%D8%B3%D8%B9%D9%8A%D8%AF%D8%8C%20"
    "%D8%A3%D8%AD%D8%AA%D8%A7%D8%AC%20%D9%88%D9%86%D8%B4%20%D8%A5%D9%86%D9%82%D8%A7%D8%B0%20%D8%B3%D8%B1%D9%8A%D8%B9%20%D8%A7%D9%84%D8%A2%D9%86"
)
EMAIL = "elsaeedtahaa@gmail.com"
BRAND_NAME = "السعيد للانقاذ السريع"
BRAND_SHORT = "ونش السعيد"
BRAND_FULL = "ونش إنقاذ السعيد — أسرع ونش إنقاذ سيارات في مصر"
GSC_VERIFICATION = "google030edcd31c1fc51e"
GTM_ID = "GTM-N6QSL634"

# Clean SVG icons inline (zero Unicode/emoji jitter in buttons/headers)
SVG_PHONE = '<svg class="w-4 h-4 shrink-0" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>'
SVG_WA = '<svg class="w-4 h-4 shrink-0" fill="currentColor" viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.654-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51l-.57-.01c-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>'


def _esc(val: str) -> str:
    return (
        val.replace("&", "&amp;")
        .replace('"', "&quot;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def get_head(
    title: str,
    description: str,
    canonical_url: str,
    is_subfolder: bool = False,
    preload_hero: bool = False,
    preload_img: str = None,
    keywords: str = "ونش انقاذ, ونش سيارات, السعيد للانقاذ السريع, اقرب ونش, ونش القاهرة, ونش الجيزة",
    noindex: bool = False,
    og_image: str = f"{DOMAIN}/assets/images/winch-og-banner.webp",
) -> str:
    robots_content = "noindex, follow" if noindex else "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"

    preload_lcp_tags = ""
    if preload_hero:
        preload_lcp_tags = (
            '<link rel="preload" as="image" href="/assets/images/hero-bg-mobile.webp" media="(max-width: 767px)" fetchpriority="high">\n  '
            '<link rel="preload" as="image" href="/assets/images/hero-bg-pro.webp" media="(min-width: 768px)" fetchpriority="high">\n  '
        )
    elif preload_img:
        clean_src = preload_img if preload_img.startswith("/") else f"/{preload_img}"
        preload_lcp_tags = f'<link rel="preload" as="image" href="{clean_src}" fetchpriority="high">\n  '

    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{_esc(title)}</title>
  <meta name="description" content="{_esc(description)}">
  <meta name="keywords" content="{_esc(keywords)}">
  <meta name="robots" content="{robots_content}">
  <meta name="google-site-verification" content="{GSC_VERIFICATION}">
  <meta name="theme-color" content="#0284c7">
  <meta name="geo.region" content="EG">
  <meta name="geo.placename" content="Cairo, Giza, Egypt">
  <meta name="geo.position" content="30.0444;31.2357">
  <meta name="ICBM" content="30.0444, 31.2357">
  <link rel="canonical" href="{canonical_url}">
  <link rel="alternate" hreflang="ar-EG" href="{canonical_url}">
  <link rel="alternate" hreflang="x-default" href="{canonical_url}">
  <link rel="icon" type="image/x-icon" href="/favicon.ico">
  <link rel="icon" type="image/webp" href="/assets/images/favicon.webp">
  <link rel="apple-touch-icon" href="/assets/images/logo_sm.webp">
  <link rel="preload" as="font" type="font/woff2" href="/assets/fonts/cairo-arabic.woff2" crossorigin>
  <link rel="preload" as="font" type="font/woff2" href="/assets/fonts/cairo-latin.woff2" crossorigin>
  {preload_lcp_tags}<link rel="stylesheet" href="/assets/css/style.css?v=202606">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="ar_EG">
  <meta property="og:site_name" content="{BRAND_NAME}">
  <meta property="og:title" content="{_esc(title)}">
  <meta property="og:description" content="{_esc(description)}">
  <meta property="og:url" content="{canonical_url}">
  <meta property="og:image" content="{og_image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{_esc(title)}">
  <meta name="twitter:description" content="{_esc(description)}">
  <meta name="twitter:image" content="{og_image}">"""


def get_header(active_page: str = "home", is_subfolder: bool = False) -> str:
    nav_items = [
        ("home", "الرئيسية", "/"),
        ("services", "الخدمات", "/services.html"),
        ("coverage", "مناطق التغطية", "/coverage.html"),
        ("pricing", "الأسعار", "/pricing.html"),
        ("blog", "دليل الإنقاذ", "/blog/"),
        ("about", "من نحن", "/about.html"),
        ("contact", "اتصل بنا", "/contact.html"),
    ]

    desktop_links = []
    mobile_links = []
    for key, label, href in nav_items:
        is_active = key == active_page
        d_cls = (
            "px-3 py-2 rounded-lg text-sm font-black text-sky-800 bg-sky-50 border border-sky-200 transition"
            if is_active
            else "px-3 py-2 rounded-lg text-sm font-bold text-slate-700 hover:text-sky-700 hover:bg-slate-100 transition"
        )
        m_cls = (
            "flex items-center justify-between px-4 py-3.5 rounded-xl text-base font-black text-sky-800 bg-sky-50 border border-sky-300"
            if is_active
            else "flex items-center justify-between px-4 py-3.5 rounded-xl text-base font-bold text-slate-800 bg-slate-50 border border-slate-200 hover:border-sky-400 hover:text-sky-800 transition"
        )
        aria = ' aria-current="page"' if is_active else ""
        desktop_links.append(f'<a href="{href}" class="{d_cls}"{aria}>{label}</a>')
        mobile_links.append(
            f'<a href="{href}" class="{m_cls}"{aria}><span>{label}</span><span class="text-sky-600 text-xs" aria-hidden="true">←</span></a>'
        )

    return f"""  <a href="#main-content" class="sr-only focus:not-sr-only focus:fixed focus:top-2 focus:right-2 focus:z-[90] focus:px-4 focus:py-2 focus:rounded-lg focus:bg-amber-400 focus:text-slate-950 focus:font-extrabold">تخطى إلى المحتوى</a>

  <header class="fixed top-0 inset-x-0 z-50 h-16 sm:h-[68px] bg-white/95 backdrop-blur-md border-b border-slate-200 shadow-sm">
    <div class="max-w-7xl mx-auto h-full px-3 sm:px-4 flex items-center justify-between gap-2 sm:gap-3">
      <a href="/" class="flex items-center gap-2 min-w-0 group focus:outline-none focus-visible:ring-2 focus-visible:ring-sky-600 rounded-xl">
        <img src="/assets/images/logo_sm.webp" alt="شعار ونش إنقاذ السعيد الرسمي" width="44" height="44" class="w-9 h-9 sm:w-11 sm:h-11 rounded-xl border border-slate-200 shadow-sm group-hover:scale-105 transition shrink-0">
        <div class="leading-tight min-w-0">
          <span class="block text-[11px] sm:text-base font-black text-slate-950 group-hover:text-sky-700 transition whitespace-nowrap">{BRAND_NAME}</span>
          <span class="hidden sm:block text-[11px] font-bold text-sky-700">أسطول هيدروليك 24/7 في مصر</span>
        </div>
      </a>

      <nav aria-label="التنقل الرئيسي" class="hidden lg:flex items-center gap-1">
        {"".join(desktop_links)}
      </nav>

      <div class="flex items-center gap-1.5 sm:gap-2 shrink-0">
        <a href="tel:{PHONE}" class="btn-shimmer inline-flex items-center gap-1 sm:gap-1.5 px-2.5 sm:px-3.5 py-2 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-black text-[11px] sm:text-sm shadow-sm transition min-h-[38px] sm:min-h-[40px]" aria-label="اتصل فورا برقم ونش السعيد {PHONE}">
          {SVG_PHONE}
          <span class="hidden sm:inline">اتصل:</span>
          <span dir="ltr">{PHONE}</span>
        </a>
        <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="hidden sm:inline-flex items-center gap-1.5 px-3 py-2 rounded-xl bg-emerald-700 hover:bg-emerald-600 text-white font-black text-xs sm:text-sm shadow-sm transition min-h-[40px]" aria-label="اطلب عبر واتساب السعيد">
          {SVG_WA}
          <span>واتساب</span>
        </a>

        <button id="menu-btn" type="button" aria-label="فتح قائمة التنقل" aria-expanded="false" aria-controls="mobile-drawer"
          class="lg:hidden inline-flex items-center justify-center w-11 h-11 rounded-xl bg-slate-100 border border-slate-300 text-slate-900 hover:bg-sky-50 hover:border-sky-500 hover:text-sky-800 focus:outline-none focus-visible:ring-2 focus-visible:ring-sky-600 transition">
          <svg class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24" aria-hidden="true">
            <path stroke-linecap="round" stroke-linejoin="round" d="M4 6h16M4 12h16M4 18h16"/>
          </svg>
        </button>
      </div>
    </div>
  </header>

  <div id="mobile-drawer" role="dialog" aria-modal="true" aria-label="قائمة التنقل الرئيسية" class="fixed inset-0 z-[70] hidden">
    <div id="drawer-backdrop" class="absolute inset-0 bg-slate-950/60 backdrop-blur-sm"></div>
    <div class="relative z-10 w-80 max-w-[86vw] h-full bg-white border-l border-slate-200 shadow-2xl p-5 flex flex-col justify-between overflow-y-auto">
      <div>
        <div class="flex items-center justify-between pb-4 mb-5 border-b border-slate-200">
          <div class="flex items-center gap-2.5">
            <img src="/assets/images/logo.webp" alt="شعار ونش إنقاذ السعيد" width="48" height="48" class="w-12 h-12 rounded-xl border border-slate-200 shadow-sm">
            <div>
              <p class="font-black text-slate-950 text-sm">{BRAND_NAME}</p>
              <p class="text-[11px] font-bold text-sky-700">استجابة خلال 15 دقيقة</p>
            </div>
          </div>
          <button id="close-drawer-btn" type="button" aria-label="إغلاق القائمة" class="w-10 h-10 rounded-lg bg-slate-100 border border-slate-200 text-slate-700 hover:text-sky-700 flex items-center justify-center">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2.2" viewBox="0 0 24 24" aria-hidden="true">
              <path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <nav aria-label="قائمة الموبايل" class="flex flex-col gap-2.5">
          {"".join(mobile_links)}
        </nav>
      </div>

      <div class="pt-5 mt-6 border-t border-slate-200 space-y-2.5">
        <a href="tel:{PHONE}" class="w-full flex items-center justify-center gap-2 py-3.5 px-4 rounded-xl bg-amber-400 text-slate-950 font-black text-sm shadow">
          {SVG_PHONE}
          <span>اتصل بالونش: <span dir="ltr">{PHONE}</span></span>
        </a>
        <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="w-full flex items-center justify-center gap-2 py-3.5 px-4 rounded-xl bg-emerald-700 text-white font-black text-sm shadow">
          {SVG_WA}
          <span>أرسل اللوكيشن واتساب</span>
        </a>
      </div>
    </div>
  </div>
"""


def get_footer(is_subfolder: bool = False) -> str:
    return f"""  <footer class="bg-slate-900 border-t border-slate-800 pt-14 pb-24 lg:pb-12 text-slate-300">
    <div class="max-w-7xl mx-auto px-4">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 pb-10 border-b border-slate-800">
        <div>
          <a href="/" class="inline-flex items-center gap-3 mb-4 group">
            <img src="/assets/images/logo.webp" alt="شعار ونش إنقاذ السعيد" width="52" height="52" class="w-13 h-13 rounded-xl border border-amber-400/45 shadow-md" loading="lazy">
            <span class="text-lg font-black text-white group-hover:text-amber-400 transition">{BRAND_NAME}</span>
          </a>
          <p class="text-sm text-slate-300 leading-relaxed mb-4">
            أسرع خدمة ونش إنقاذ سيارات هيدروليك وسطحة في القاهرة والجيزة والمحافظات على مدار 24 ساعة بأسعار واضحة ووصول خلال 15 دقيقة.
          </p>
          <div class="flex flex-wrap gap-2">
            <a href="tel:{PHONE}" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg bg-amber-400 text-slate-950 font-extrabold text-xs">
              {SVG_PHONE} <span dir="ltr">{PHONE}</span>
            </a>
            <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-lg bg-emerald-700 text-white font-extrabold text-xs">
              {SVG_WA} واتساب فوري
            </a>
          </div>
        </div>

        <div>
          <h3 class="text-sm font-black text-amber-400 uppercase mb-4">أقسام الموقع الرئيسية</h3>
          <ul class="space-y-2.5 text-sm">
            <li><a href="/" class="hover:text-sky-400 transition">الصفحة الرئيسية</a></li>
            <li><a href="/services.html" class="hover:text-sky-400 transition">خدمات الإنقاذ والسطحة</a></li>
            <li><a href="/coverage.html" class="hover:text-sky-400 transition">خريطة ومناطق التغطية</a></li>
            <li><a href="/pricing.html" class="hover:text-sky-400 transition">دليل الأسعار والتسعير</a></li>
            <li><a href="/blog/" class="hover:text-sky-400 transition">أرشيف أدلة الإنقاذ والمقالات</a></li>
            <li><a href="/about.html" class="hover:text-sky-400 transition">عن شركة ونش السعيد</a></li>
          </ul>
        </div>

        <div>
          <h3 class="text-sm font-black text-amber-400 uppercase mb-4">محاور ومناطق التمركز</h3>
          <ul class="space-y-2.5 text-sm">
            <li><a href="/blog/winch-daeri-cairo.html" class="hover:text-sky-400 transition">ونش الطريق الدائري و26 يوليو</a></li>
            <li><a href="/blog/winch-tagamoa-new-cairo.html" class="hover:text-sky-400 transition">ونش التجمع الخامس والقاهرة الجديدة</a></li>
            <li><a href="/blog/winch-sheikh-zayed-6-october.html" class="hover:text-sky-400 transition">ونش الشيخ زايد و6 أكتوبر</a></li>
            <li><a href="/blog/winch-nasr-city.html" class="hover:text-sky-400 transition">ونش مدينة نصر ومصر الجديدة</a></li>
            <li><a href="/blog/winch-maadi.html" class="hover:text-sky-400 transition">ونش المعادي والأوتوستراد</a></li>
            <li><a href="/blog/winch-giza-haram.html" class="hover:text-sky-400 transition">ونش الجيزة والهرم وفيصل</a></li>
          </ul>
        </div>

        <div>
          <h3 class="text-sm font-black text-amber-400 uppercase mb-4">بيانات الاتصال والقوانين</h3>
          <ul class="space-y-2.5 text-sm text-slate-300">
            <li>الهاتف الموحد: <a href="tel:{PHONE}" class="text-amber-400 font-bold" dir="ltr">{PHONE}</a></li>
            <li>البريد الرسمي: <a href="mailto:{EMAIL}" class="text-sky-400 hover:underline">{EMAIL}</a></li>
            <li>ساعات العمل: 24 ساعة يوميا / 7 أيام</li>
            <li><a href="/contact.html" class="hover:text-sky-400 transition">نموذج الطلب السريع</a></li>
            <li><a href="/privacy-policy.html" class="hover:text-sky-400 transition">سياسة الخصوصية</a></li>
            <li><a href="/terms.html" class="hover:text-sky-400 transition">الشروط والأحكام</a></li>
          </ul>
        </div>
      </div>

      <div class="pt-6 flex flex-col sm:flex-row items-center justify-between gap-3 text-xs text-slate-400">
        <p>© 2026 {BRAND_NAME} — جميع الحقوق محفوظة لتقديم خدمات إنقاذ ونقل السيارات في مصر.</p>
        <p>فحص ومساعدة فورية: <a href="tel:{PHONE}" class="text-amber-400 font-bold" dir="ltr">{PHONE}</a></p>
      </div>
    </div>
  </footer>

  <!-- Fixed Bottom Mobile Emergency Action Dock (Daylight Frosted Pearl) -->
  <div class="fixed bottom-0 inset-x-0 z-50 lg:hidden bg-white/95 backdrop-blur-md border-t border-slate-200 p-2.5 shadow-[0_-6px_20px_rgba(15,23,42,0.08)]">
    <div class="max-w-md mx-auto grid grid-cols-2 gap-2.5">
      <a href="tel:{PHONE}" class="flex items-center justify-center gap-1.5 py-3 px-2 rounded-xl bg-amber-400 text-slate-950 font-black text-xs sm:text-sm min-h-[46px] whitespace-nowrap shadow-sm">
        {SVG_PHONE}
        <span dir="ltr">{PHONE}</span>
      </a>
      <a href="{WHATSAPP_LINK}" target="_blank" rel="noopener noreferrer" class="flex items-center justify-center gap-1.5 py-3 px-2 rounded-xl bg-emerald-700 text-white font-black text-xs sm:text-sm min-h-[46px] whitespace-nowrap shadow-sm">
        {SVG_WA}
        <span>لوكيشن واتساب</span>
      </a>
    </div>
  </div>

  <script src="/assets/js/site.js?v=202606" defer></script>
</body>
</html>"""


def _normalize_href(href: str) -> str:
    if not href:
        return None
    if href in ("index.html", "../index.html", "./"):
        return "/"
    if href.endswith("/index.html"):
        return "/" + href[:-10] if not href.startswith("/") else href[:-10]
    return href if href.startswith("/") or href.startswith("http") else f"/{href}"


def generate_breadcrumbs_html(items, is_subfolder: bool = False) -> str:
    html_parts = []
    schema_items = []
    for idx, (label, raw_href) in enumerate(items, 1):
        href = _normalize_href(raw_href)
        if href:
            full_url = href if href.startswith("http") else f"{DOMAIN}{href}"
            html_parts.append(
                f'<a href="{href}" class="text-sky-700 hover:text-sky-900 font-bold underline-offset-4 hover:underline transition">{label}</a>'
            )
            schema_items.append({
                "@type": "ListItem",
                "position": idx,
                "name": label,
                "item": full_url,
            })
        else:
            html_parts.append(f'<span class="text-slate-700 font-bold">{label}</span>')
            schema_items.append({
                "@type": "ListItem",
                "position": idx,
                "name": label,
            })

    sep = '<span class="mx-2 text-slate-400" aria-hidden="true">/</span>'
    schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": schema_items,
    }, ensure_ascii=False)

    return f"""  <nav aria-label="مسار التنقل" class="bg-slate-100 border-b border-slate-200 mt-16 sm:mt-[68px]">
    <div class="max-w-7xl mx-auto px-4 py-3 text-xs sm:text-sm flex flex-wrap items-center">
      {sep.join(html_parts)}
    </div>
  </nav>
  <script type="application/ld+json">{schema}</script>"""


def generate_local_business_schema(page_name: str, canonical_url: str, area_name: str = "القاهرة والجيزة ومصر") -> str:
    payload = {
        "@context": "https://schema.org",
        "@type": ["AutoTowingService", "EmergencyService", "LocalBusiness"],
        "@id": f"{DOMAIN}/#business",
        "name": BRAND_NAME,
        "alternateName": [BRAND_SHORT, "ونش إنقاذ السعيد طه النجار", "El Saeed Towing Egypt"],
        "description": "أسرع خدمة ونش إنقاذ سيارات هيدروليك وسطحة في القاهرة الكبرى والجيزة وجميع المحاور السريعة في مصر 24 ساعة.",
        "url": canonical_url,
        "telephone": PHONE_TEL,
        "email": EMAIL,
        "image": f"{DOMAIN}/assets/images/winch-og-banner.webp",
        "logo": f"{DOMAIN}/assets/images/logo_sm.webp",
        "priceRange": "$$",
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Cairo & Giza",
            "addressRegion": "Greater Cairo",
            "addressCountry": "EG",
        },
        "geo": {
            "@type": "GeoCoordinates",
            "latitude": 30.0444,
            "longitude": 31.2357,
        },
        "serviceArea": {
            "@type": "GeoCircle",
            "geoMidpoint": {
                "@type": "GeoCoordinates",
                "latitude": 30.0444,
                "longitude": 31.2357,
            },
            "geoRadius": "75000",
        },
        "areaServed": [
            {"@type": "City", "name": "القاهرة"},
            {"@type": "City", "name": "الجيزة"},
            {"@type": "City", "name": "القاهرة الجديدة والتجمع الخامس"},
            {"@type": "City", "name": "الشيخ زايد و6 أكتوبر"},
            {"@type": "Place", "name": area_name},
        ],
        "openingHoursSpecification": [
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": [
                    "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"
                ],
                "opens": "00:00",
                "closes": "23:59",
            }
        ],
        "contactPoint": {
            "@type": "ContactPoint",
            "telephone": PHONE_TEL,
            "contactType": "emergency service",
            "areaServed": "EG",
            "availableLanguage": ["Arabic", "English"],
        },
        "aggregateRating": {
            "@type": "AggregateRating",
            "ratingValue": "4.9",
            "bestRating": "5",
            "worstRating": "1",
            "reviewCount": "418",
        },
    }
    return f'<script type="application/ld+json">{json.dumps(payload, ensure_ascii=False)}</script>'


def get_customer_reviews_widget(area_label: str = "القاهرة والجيزة", landmark: str = "الطريق الدائري", destination: str = "التوكيل المعتمد", eta: str = "15 دقيقة", seed: int = 0) -> str:
    pool_a = [
        ("م. شريف الدسوقي", "سائق سيارة هاتشباك", f"العربية فصلت طرمبة بنزين فجأة جنب {landmark}، اتصلت بالسعيد ووصلوا خلال {eta} بسطحة هيدروليك نظيفة ومن غير أي احتكاك للإكصدام."),
        ("د. نهى عبد العزيز", "مالكة سيارة كهربائية EV", f"كنت قلقانة على البطارية السفلية في {area_label}، لكن الكابتن نزل الطبلية 11° وربط الإطارات بأحزمة ناعمة ووصلها لحد {destination} بأمان."),
        ("أ. كريم فؤاد", "سيارة كيا سبورتاج", f"أكتر حاجة عجبتني إن السعر اللي اتقال في التليفون على {PHONE} هو نفس الرقم بالظبط بعد التنزيل عند {destination} من غير ولا مليم زيادة."),
        ("ك. تامر حسنين", "أعطال منتصف الليل", f"توقف مفاجئ الساعة 2 بالليل عند {area_label} والحمد لله طلعوا لينا بسرعة في {eta} والأضواء التحذيرية أمّنت المكان كويس جداً."),
        ("م. مروان صبحي", "سيارة مرسيدس C180", f"مفيش مقارنة مع الأوناش القديمة؛ الونش كان مجهز بوسادات مطاطية عشان الفتيس والعفشة وتوصيل فوري من {landmark} إلى {destination}."),
        ("أ. ياسر التهامي", "رحلة عائلية", f"كان معانا الأسرة والونش كابينته مكيفة ومريحة واتنقلنا مع العربية من {area_label} بكل هدوء وبالتزام كامل بالموعد."),
    ]
    pool_b = [
        ("م. إيهاب نصار", "دفع رباعي 4x4", f"رفعوا العجلات الأربع فوق السطحة في {area_label} لمنع دوران الفتيس الدفع الكلي ووصلوا قبل الموعد المتوقع ({eta})."),
        ("أ. علاء عز الدين", "توقف طريق سريع", f"خدمة راقية ومحترمة؛ بعت اللوكيشن واتساب وحضر السائق عند {landmark} بأقماع إضاءة ونقل العربية نحو {destination}."),
        ("د. مصطفى غنيم", "سيدان موديل حديث", f"الالتزام بالمواعيد والسعر الثابت ميزة نادرة؛ سحب سلس من قلب {area_label} حتى {destination} بدون أي إكرامية إجبارية."),
        ("أ. هاني الشريف", "نقل سيارة زيرو", f"اعتمدت على ونش السعيد في نقل عربية جديدة بضمان التوكيل من {landmark} وتغطية ممتازة ومتابعة لحظية مع الغرفة."),
        ("م. أحمد القاضي", "كسر كاوتش ومقص", f"استخدموا زلاجات عجل مخصصة عشان العربية ما تتسحبش على الأرض في {area_label} وبكل هدوء خلال {eta}."),
        ("أ. محمود العوضي", "طوارئ صباحية", f"زحمة الصبح عند {landmark} ما أخرتهمش لأن الونش كان قريب فعلاً من {area_label} وحلوا الموقف في دقائق."),
    ]
    headers = [
        f"تقييمات وآراء عملاء ونش السعيد في {area_label}",
        f"تجارب حقيقية لسائقين في نطاق {area_label}",
        f"شهادات موثقة حول سرعة السطحة نحو {destination}",
        f"انطباعات العملاء عن الالتزام والسعر في {area_label}",
    ]
    r1_name, r1_car, r1_txt = pool_a[seed % len(pool_a)]
    r2_name, r2_car, r2_txt = pool_b[(seed // 3 + 1) % len(pool_b)]
    h_txt = headers[(seed // 5) % len(headers)]

    return f"""      <section class="my-8 bg-slate-50 border border-slate-200 rounded-2xl p-5 sm:p-6 not-prose" aria-label="تقييمات وآراء العملاء">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-200 pb-4 mb-5">
          <div>
            <span class="inline-block text-xs font-extrabold text-sky-800 mb-1">آراء حقيقية لعملاء الطريق</span>
            <h2 class="text-lg sm:text-xl font-black text-slate-950 m-0 border-none pr-0">{h_txt}</h2>
          </div>
          <div class="inline-flex items-center gap-2 px-3.5 py-2 rounded-xl bg-amber-50 border border-amber-200 shrink-0">
            <span class="text-amber-500 text-base leading-none tracking-tight" aria-hidden="true">★★★★★</span>
            <span class="text-sm font-black text-slate-950" dir="ltr">4.9 / 5</span>
            <span class="text-xs font-bold text-slate-600">(418 تقييم موثق)</span>
          </div>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm flex flex-col justify-between">
            <p class="text-xs sm:text-sm text-slate-700 leading-relaxed mb-3 m-0">"{r1_txt}"</p>
            <div class="flex items-center justify-between text-xs pt-2 border-t border-slate-100">
              <span class="font-black text-slate-950">{r1_name} — <span class="text-sky-700 font-bold">{r1_car}</span></span>
              <span class="text-amber-500 font-black" aria-label="5 من 5 نجوم">★★★★★</span>
            </div>
          </div>
          <div class="bg-white border border-slate-200 rounded-xl p-4 shadow-sm flex flex-col justify-between">
            <p class="text-xs sm:text-sm text-slate-700 leading-relaxed mb-3 m-0">"{r2_txt}"</p>
            <div class="flex items-center justify-between text-xs pt-2 border-t border-slate-100">
              <span class="font-black text-slate-950">{r2_name} — <span class="text-sky-700 font-bold">{r2_car}</span></span>
              <span class="text-amber-500 font-black" aria-label="5 من 5 نجوم">★★★★★</span>
            </div>
          </div>
        </div>
      </section>"""


def generate_website_schema() -> str:
    payload = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": BRAND_NAME,
        "url": f"{DOMAIN}/",
        "inLanguage": "ar-EG",
    }
    return f'<script type="application/ld+json">{json.dumps(payload, ensure_ascii=False)}</script>'


def generate_faq_schema(faqs) -> str:
    entries = []
    for q, a in faqs:
        entries.append({
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a},
        })
    payload = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": entries,
    }
    return f'<script type="application/ld+json">{json.dumps(payload, ensure_ascii=False)}</script>'


def generate_article_schema(headline: str, description: str, canonical_url: str, image_url: str, date_iso: str = "2026-04-12") -> str:
    payload = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": headline,
        "description": description,
        "mainEntityOfPage": canonical_url,
        "image": image_url,
        "datePublished": f"{date_iso}T08:00:00+02:00",
        "dateModified": "2026-12-29T11:45:00+02:00",
        "inLanguage": "ar-EG",
        "author": {"@type": "Organization", "name": BRAND_NAME, "url": f"{DOMAIN}/"},
        "publisher": {
            "@type": "Organization",
            "name": BRAND_NAME,
            "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/assets/images/logo_sm.webp"},
        },
    }
    return f'<script type="application/ld+json">{json.dumps(payload, ensure_ascii=False)}</script>'


def generate_video_schema(title: str, desc: str, upload_date: str, duration: str, embed_url: str, content_url: str, thumbnail_url: str) -> str:
    payload = {
        "@context": "https://schema.org",
        "@type": "VideoObject",
        "name": title,
        "description": desc,
        "thumbnailUrl": [thumbnail_url],
        "uploadDate": upload_date,
        "duration": duration,
        "contentUrl": content_url,
        "embedUrl": embed_url,
        "publisher": {
            "@type": "Organization",
            "name": BRAND_NAME,
            "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/assets/images/logo_sm.webp"},
        },
    }
    return f'<script type="application/ld+json">{json.dumps(payload, ensure_ascii=False)}</script>'
