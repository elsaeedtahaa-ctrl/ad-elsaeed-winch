# -*- coding: utf-8 -*-
import os
import re
import glob
import sys
import json
import datetime
from xml.sax.saxutils import escape as xml_esc

sys.path.insert(0, os.path.dirname(__file__))
from build_elsaeed_helpers import BASE_DIR, BLOG_DIR, VIDEOS_DIR, DOMAIN, PHONE, EMAIL, BRAND_NAME

INDEXNOW_KEY = "elsaeed2026winch77a4f1b9c8e3d201"


def build_all_crawl_files():
    today = datetime.date.today().isoformat()
    urls = []

    core_specs = [
        ("index.html", f"{DOMAIN}/", "1.0", "daily"),
        ("services.html", f"{DOMAIN}/services.html", "0.9", "weekly"),
        ("coverage.html", f"{DOMAIN}/coverage.html", "0.9", "weekly"),
        ("pricing.html", f"{DOMAIN}/pricing.html", "0.9", "weekly"),
        ("about.html", f"{DOMAIN}/about.html", "0.7", "monthly"),
        ("contact.html", f"{DOMAIN}/contact.html", "0.8", "monthly"),
        ("privacy-policy.html", f"{DOMAIN}/privacy-policy.html", "0.4", "yearly"),
        ("terms.html", f"{DOMAIN}/terms.html", "0.4", "yearly"),
        ("blog/index.html", f"{DOMAIN}/blog/", "0.9", "daily"),
    ]

    for rel, url, prio, freq in core_specs:
        if os.path.exists(os.path.join(BASE_DIR, rel)):
            urls.append((url, today, freq, prio))

    if os.path.exists(VIDEOS_DIR):
        for fn in sorted(os.listdir(VIDEOS_DIR)):
            if fn.endswith(".html"):
                urls.append((f"{DOMAIN}/videos/{fn}", today, "monthly", "0.8"))

    if os.path.exists(BLOG_DIR):
        for fn in sorted(os.listdir(BLOG_DIR)):
            if fn.endswith(".html") and fn != "index.html":
                urls.append((f"{DOMAIN}/blog/{fn}", today, "weekly", "0.85"))

    # 1. sitemap.xml
    xml_lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, lm, cf, pr in urls:
        xml_lines.append("  <url>")
        xml_lines.append(f"    <loc>{u}</loc>")
        xml_lines.append(f"    <lastmod>{lm}</lastmod>")
        xml_lines.append(f"    <changefreq>{cf}</changefreq>")
        xml_lines.append(f"    <priority>{pr}</priority>")
        xml_lines.append("  </url>")
    xml_lines.append("</urlset>\n")
    with open(os.path.join(BASE_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(xml_lines))

    # 2. robots.txt
    robots_txt = f"""User-agent: *
Allow: /
Disallow: /thank-you.html

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

Sitemap: {DOMAIN}/sitemap.xml
Sitemap: {DOMAIN}/video-sitemap.xml
# LLM Context: {DOMAIN}/llms.txt
"""
    with open(os.path.join(BASE_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots_txt)

    # 2b. video-sitemap.xml (from VideoObject schemas inside /videos/*.html)
    def _iso_to_sec(iso_d: str) -> int:
        m = re.match(r"PT(?:(\d+)M)?(?:(\d+)S)?", iso_d or "")
        if not m:
            return 30
        return int(m.group(1) or 0) * 60 + int(m.group(2) or 0)

    vid_entries = []
    if os.path.exists(VIDEOS_DIR):
        for fn in sorted(os.listdir(VIDEOS_DIR)):
            if not fn.endswith(".html"):
                continue
            txt = open(os.path.join(VIDEOS_DIR, fn), encoding="utf-8").read()
            for blk in re.findall(r"<script[^>]+ld\+json[^>]*>(.*?)</script>", txt, flags=re.S):
                try:
                    node = json.loads(blk)
                except Exception:
                    continue
                if isinstance(node, dict) and node.get("@type") == "VideoObject":
                    loc = node.get("embedUrl") or f"{DOMAIN}/videos/{fn}"
                    thumb = node.get("thumbnailUrl")
                    if isinstance(thumb, list):
                        thumb = thumb[0]
                    content = node.get("contentUrl", "")
                    title = (node.get("name") or "")[:100]
                    desc = (node.get("description") or "")[:2000]
                    dur = _iso_to_sec(node.get("duration", "PT30S"))
                    pub = node.get("uploadDate", f"{today}T12:00:00+02:00")
                    vid_entries.append(
                        f"""  <url>
    <loc>{xml_esc(loc)}</loc>
    <video:video>
      <video:thumbnail_loc>{xml_esc(thumb)}</video:thumbnail_loc>
      <video:title>{xml_esc(title)}</video:title>
      <video:description>{xml_esc(desc)}</video:description>
      <video:content_loc>{xml_esc(content)}</video:content_loc>
      <video:duration>{dur}</video:duration>
      <video:publication_date>{xml_esc(pub)}</video:publication_date>
    </video:video>
  </url>"""
                    )

    vid_sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n'
        + "\n".join(vid_entries)
        + "\n</urlset>\n"
    )
    with open(os.path.join(BASE_DIR, "video-sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(vid_sitemap)

    # 3. llms.txt & llms-full.txt (Starts cleanly with Markdown # H1 header)
    blog_urls = [u for u, _, _, _ in urls if "/blog/" in u and not u.endswith("/blog/")]
    vid_urls = [u for u, _, _, _ in urls if "/videos/" in u]

    llms_short = f"""# {BRAND_NAME} — ونش إنقاذ سيارات في مصر ({PHONE})

> أسرع خدمة ونش إنقاذ وسحب سيارات هيدروليك وسطحة في القاهرة الكبرى والجيزة والطرق السريعة والمحافظات طوال 24 ساعة بأسعار واضحة دون إكراميات ووصول خلال 15 إلى 20 دقيقة.

- الهاتف المباشر والخط الساخن: {PHONE} (`tel:+201041316499`)
- واتساب فوري: https://wa.me/201041316499
- البريد الإلكتروني: {EMAIL}
- نطاق الموقع الرسمي: {DOMAIN}/

## الصفحات الأساسية
- [الصفحة الرئيسية وحاسبة التكلفة والوصول]({DOMAIN}/): تقديم الخدمة وحاسبة التكلفة السريعة وطلب الونش.
- [خدمات ونش الإنقاذ والسطحة الهيدروليك]({DOMAIN}/services.html): سحب الملاكي، السيارات الفارهة والكهربائية EV، انتشال الحوادث ونقل المحافظات.
- [خريطة ومناطق التغطية بالقاهرة والجيزة]({DOMAIN}/coverage.html): نقاط الارتكاز الفورية على الدائري والتجمع وأكتوبر وزايد.
- [دليل الأسعار والتسعير الواضح]({DOMAIN}/pricing.html): معادلة السعر العادل حسب الكيلومتر ونوع المركبة بدون إكراميات.
- [أرشيف أدلة المناطق ({len(blog_urls)} دليل متخصص)]({DOMAIN}/blog/): تغطية تفصيلية لكل حي ومحور وطريق سريع.
- [عن شركة ونش السعيد]({DOMAIN}/about.html)
- [اتصل بنا]({DOMAIN}/contact.html)
- [الملف التفصيلي الكامل للذكاء الاصطناعي]({DOMAIN}/llms-full.txt)
"""
    with open(os.path.join(BASE_DIR, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(llms_short)

    llms_full = llms_short + "\n## توثيقات الفيديو الميدانية\n" + "\n".join(f"- {vu}" for vu in vid_urls) + f"\n\n## جميع الأدلة الجغرافية والفنية ({len(blog_urls)} رابط)\n" + "\n".join(f"- {bu}" for bu in blog_urls) + "\n"
    with open(os.path.join(BASE_DIR, "llms-full.txt"), "w", encoding="utf-8") as f:
        f.write(llms_full)

    # 4. IndexNow Key File + JSON Payload
    with open(os.path.join(BASE_DIR, f"{INDEXNOW_KEY}.txt"), "w", encoding="utf-8") as f:
        f.write(INDEXNOW_KEY)

    seo_dir = os.path.join(BASE_DIR, "seo")
    os.makedirs(seo_dir, exist_ok=True)
    payload = {
        "host": "elsaeedwinch.com",
        "key": INDEXNOW_KEY,
        "keyLocation": f"{DOMAIN}/{INDEXNOW_KEY}.txt",
        "urlList": [u for u, _, _, _ in urls],
    }
    with open(os.path.join(seo_dir, "indexnow_payload.json"), "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    print(f"Updated sitemap.xml ({len(urls)} URLs), robots.txt, llms.txt, llms-full.txt, and IndexNow payload!")


if __name__ == "__main__":
    build_all_crawl_files()
