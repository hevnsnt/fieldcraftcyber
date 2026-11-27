"""Builds the static pages of fieldcraftcyber.com. Run: python3 build.py"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
GITHUB = "https://github.com/hevnsnt/CVEngine"
LIVE = "https://cvengine.live"

MARK = """<svg viewBox="0 0 220 220" role="img" aria-label="FieldCraft Cyber insignia">
  <circle cx="110" cy="110" r="100" fill="none" stroke="#6e6e6e" stroke-width="3"/>
  <circle cx="110" cy="110" r="91" fill="none" stroke="#3a3a3a" stroke-width="1"/>
  <path d="M110,38 L112,43.3 L117.6,43.5 L113.2,47.1 L114.7,52.5 L110,49.4 L105.3,52.5 L106.8,47.1 L102.4,43.5 L108,43.3 Z" fill="#8c8c8c"/>
  <text x="110" y="76" text-anchor="middle" fill="#a3a3a3" font-family="'Arial Narrow','Helvetica Neue',Arial,sans-serif" font-size="16.5" font-weight="700" letter-spacing="5.5">FIELDCRAFT</text>
  <g fill="none" stroke="#8c8c8c" stroke-width="7" stroke-linecap="square">
    <path d="M 78,116 L 110,96 L 142,116"/><path d="M 78,133 L 110,113 L 142,133"/><path d="M 78,150 L 110,130 L 142,150"/>
  </g>
  <text x="110" y="174" text-anchor="middle" fill="#a3a3a3" font-family="'Arial Narrow','Helvetica Neue',Arial,sans-serif" font-size="16.5" font-weight="700" letter-spacing="10">CYBER</text>
</svg>"""

SMALL = """<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="29" fill="none" stroke="#6e6e6e" stroke-width="3"/>
<g fill="none" stroke="#8c8c8c" stroke-width="4" stroke-linecap="square"><path d="M20,30 L32,22 L44,30"/><path d="M20,37 L32,29 L44,37"/><path d="M20,44 L32,36 L44,44"/></g></svg>"""

NAV = [("/incident-response/", "Incident response"),
       ("/security-engineering/", "Security engineering"),
       ("/tooling/", "Tooling"),
       ("/founder/", "Founder")]

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='30' "
           "fill='%23000' stroke='%23777' stroke-width='3'/%3E%3Ccircle cx='32' cy='32' r='8' fill='%23999'/%3E%3C/svg%3E")


SITE = "https://fieldcraftcyber.com"
UPDATED = "2026-11-27"
ORG_ID = SITE + "/#organization"

ORG = {
    "@type": ["Organization", "ProfessionalService"],
    "@id": ORG_ID,
    "name": "FieldCraft Cyber",
    "legalName": "FieldCraft Cyber LLC",
    "url": SITE + "/",
    "logo": {"@type": "ImageObject", "url": SITE + "/logo.png", "width": 512, "height": 512},
    "image": SITE + "/og.png",
    "slogan": "Expert cyber tradecraft, forward deployed in the field.",
    "description": ("FieldCraft Cyber is an elite cybersecurity firm that protects ultra high net worth (UHNW) "
                    "individuals, their families and family offices. It is not available for hire."),
    "address": {"@type": "PostalAddress", "addressLocality": "Kansas City", "addressRegion": "MO", "addressCountry": "US"},
    "areaServed": "US",
    "knowsAbout": ["Incident response", "Security engineering", "Family office cybersecurity",
                   "Account takeover", "Business email compromise", "SIM swap fraud",
                   "Attack surface management", "Vulnerability management"],
    "owns": {"@id": SITE + "/tooling/#cvengine"},
    "founder": {"@id": SITE + "/founder/#bill"},
}

BILL = {
    "@type": "Person",
    "@id": SITE + "/founder/#bill",
    "name": "Bill Swearingen",
    "alternateName": "hevnsnt",
    "jobTitle": "Founder",
    "worksFor": {"@id": ORG_ID},
    "url": SITE + "/founder/",
    "address": {"@type": "PostalAddress", "addressLocality": "Kansas City", "addressRegion": "MO", "addressCountry": "US"},
    "alumniOf": {"@type": "CollegeOrUniversity", "name": "Kansas State University"},
    "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": "CISSP"},
                      {"@type": "EducationalOccupationalCredential", "name": "CISM"}],
    "knowsAbout": ["Incident response", "Cyber defense", "Red teaming", "Adversarial machine learning",
                   "Attack surface management", "Vulnerability management"],
    "sameAs": ["https://www.linkedin.com/in/billswearingen", "https://github.com/hevnsnt", "https://x.com/hevnsnt",
               "https://www.seckc.org/billswearingen", "https://trifident.com/", "https://norecognition.org/"],
}

CVENGINE = {
    "@type": "SoftwareApplication",
    "@id": SITE + "/tooling/#cvengine",
    "name": "cvENGINE",
    "applicationCategory": "SecurityApplication",
    "operatingSystem": "Linux (Docker Compose)",
    "description": ("Free and open source attack surface and CVE platform. It finds an organization's hosts from its domains, "
                    "works out what software each one runs, and checks every new CVE against them as it lands."),
    "url": GITHUB,
    "downloadUrl": GITHUB,
    "license": "https://www.gnu.org/licenses/gpl-3.0.html",
    "isAccessibleForFree": True,
    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
    "softwareVersion": "1.5.0",
    "author": {"@id": ORG_ID},
    "sameAs": [GITHUB, LIVE],
}


def ld_json(path, title, desc, extra):
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}]
    if path != "/":
        crumbs.append({"@type": "ListItem", "position": 2, "name": title, "item": SITE + path})
    graph = [ORG,
             {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "FieldCraft Cyber",
              "publisher": {"@id": ORG_ID}, "inLanguage": "en-US"},
             {"@type": "WebPage", "@id": SITE + path + "#webpage", "url": SITE + path, "name": title,
              "description": desc, "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": ORG_ID},
              "dateModified": UPDATED, "inLanguage": "en-US",
              "breadcrumb": {"@type": "BreadcrumbList", "itemListElement": crumbs}}] + extra
    import json
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False)


TEXT = {}   # path -> (title, desc, body) for llms-full.txt


def page(path, title, desc, body, seo_title, extra=(), index=True):
    nav = "\n    ".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{t}</a>' for h, t in NAV)
    robots = "index, follow, max-image-preview:large" if index else "noindex"
    ld = f'<script type="application/ld+json">\n{ld_json(path, title, desc, list(extra))}\n</script>\n' if index else ""
    if index:
        TEXT[path] = (seo_title, desc, body)
    html = f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#000000">
<title>{seo_title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:site_name" content="FieldCraft Cyber">
<meta property="og:title" content="{seo_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_US">
<meta property="og:image" content="{SITE}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="FieldCraft Cyber insignia on black">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{seo_title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/og.png">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="text/plain" title="llms.txt" href="/llms.txt">
<link rel="stylesheet" href="/site.css">
{ld}</head>
<body>
<header class="top"><div class="in">
  <a class="brand" href="/" aria-label="FieldCraft Cyber home">{SMALL}<span>FieldCraft Cyber</span></a>
  <nav aria-label="Main">
    {nav}
  </nav>
</div></header>
<main>
{body}
</main>
<footer><div class="in">
  <span>&copy; 2026 FieldCraft Cyber LLC, Kansas City, Missouri</span>
  <nav aria-label="Tools">
    <a href="{GITHUB}">cvENGINE on GitHub</a>
    <a href="{LIVE}">cvengine.live</a>
  </nav>
</div></footer>
</body>
</html>
"""
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(html)
    return out


NOT_FOR_HIRE = """<div class="reticle"><i></i><i></i><i></i><i></i>
  <h2>Not available for hire</h2>
  <p>Our time is committed to the clients we already protect. We are not taking new engagements, and we do not answer requests for proposals, partnership offers or sales&nbsp;calls.</p>
</div>"""

HOME = f"""<section class="hero">
  {MARK}
  <p class="motto">Expert cyber tradecraft, forward deployed in the field.</p>
</section>

<h1>Security for the people with the most to lose.</h1>
<p class="lead">FieldCraft Cyber is an elite cybersecurity firm that protects ultra high net worth (UHNW) individuals, their families and the offices that run their affairs.</p>
<p>Wealth draws attackers who do their homework. They target the family office's wire approvals, the principal's phone number, the children's accounts, the home network and the staff who hold the keys. We work inside that whole picture, for a small number of families, and we stay with them.</p>

{NOT_FOR_HIRE}

<h2>What we do</h2>
<div class="paths">
  <a href="/incident-response/"><strong>Incident response</strong>When an account, a device or a payment is compromised, we contain it, find out what happened and close the way in.</a>
  <a href="/security-engineering/"><strong>Security engineering</strong>We design and build the security around a principal's life: identity, the family office, the homes, the devices and travel.</a>
  <a href="/founder/"><strong>Founder</strong>Bill Swearingen: former CISO of CenturyLink, co-founder of SecKC and TRIFIDENT, creator of cvENGINE and noRecognition.</a>
  <a href="/tooling/"><strong>Tooling</strong>We build our own tools. cvENGINE, our attack surface and CVE platform, is free and open source.</a>
</div>
"""

IR = f"""<h1>Incident response</h1>
<p class="lead">When something goes wrong for one of our families, they reach us directly and we start work at once: no ticket queue, no account manager, no first meeting to schedule.</p>

<h2>What we handle</h2>
<ul class="plain">
  <li><b>Account takeover.</b> Email, cloud storage, social media and financial logins taken over, and the recovery paths an attacker changed behind them.</li>
  <li><b>Payment fraud.</b> Business email compromise and invoice fraud aimed at the family office, while a wire can still be recalled.</li>
  <li><b>Phone number theft.</b> SIM swaps and carrier port-outs that hand an attacker the codes for every other account.</li>
  <li><b>Compromised devices.</b> Phones, laptops and home networks with spyware, stalkerware or an intruder on them.</li>
  <li><b>Ransomware and extortion.</b> Encrypted systems, stolen files and threats to publish them.</li>
  <li><b>Exposure and impersonation.</b> Leaked personal data, home addresses and travel plans, and accounts posing as a family member.</li>
</ul>

<h2>How we work</h2>
<ol class="steps">
  <li><b>Contain.</b> Stop the damage first: lock accounts, cut the attacker's access, freeze payments with the bank.</li>
  <li><b>Investigate.</b> Preserve the evidence and build a timeline of what the attacker reached and when.</li>
  <li><b>Recover.</b> Return every account, device and system to a known good state the family controls.</li>
  <li><b>Close the way in.</b> Fix the gap that let it happen, so the same attack does not work twice.</li>
  <li><b>Report.</b> A plain account for the principal, and the evidence counsel, insurers and law enforcement need.</li>
</ol>

<h2>Discretion</h2>
<p>An incident stays private. We work under counsel when the matter calls for it, keep evidence fit for law enforcement and insurers, and never say who we work for.</p>

{NOT_FOR_HIRE}
"""

ENG = f"""<h1>Security engineering</h1>
<p class="lead">Most of our work happens before anything goes wrong. We design, build and run the security around a principal's life, and keep it working as that life changes.</p>

<h2>Where we work</h2>
<ul class="plain">
  <li><b>Identity.</b> Hardware security keys, a family password manager, account recovery that cannot be talked past, and carrier locks on every phone number.</li>
  <li><b>The family office.</b> Microsoft 365 and Google Workspace hardened, email authentication enforced, two-person approval and call-back rules for payments, and vendor access kept to what each vendor needs.</li>
  <li><b>The homes.</b> Networks built in segments so cameras, home automation, guests and staff never share a network with the family's own devices, with remote access we can see and control.</li>
  <li><b>Devices.</b> Phones, laptops and tablets for the family and staff, set up and kept up to date, with clean devices for travel.</li>
  <li><b>Exposure.</b> What the internet knows about the family: domains, internet-facing hosts and the CVEs that reach them, leaked credentials and personal data. We watch it continuously with cvENGINE.</li>
  <li><b>People.</b> Short, specific briefings for principals, family members and staff on the attacks aimed at them, including the phone call that sounds like the bank.</li>
</ul>

<h2>How we build</h2>
<p>We start with how the family actually lives and works, then build controls that fit it, because security people route around does not protect anyone. Every change is written down, tested, and handed over so the family is never dependent on one person's memory.</p>

{NOT_FOR_HIRE}
"""

TOOLS = f"""<h1>Tooling</h1>
<p class="lead">We build the tools we use in the field. Some we keep; cvENGINE we give away.</p>

<section class="tool" id="cvengine">
  <h2>cvENGINE</h2>
  <p>A new CVE drops. Which of your internet-facing hosts does it hit? cvENGINE finds your hosts from your domains, works out what software each one runs, and checks every new CVE against them as it lands. It shows which matches it proved on the host with a read-only check, and which rest only on a version number.</p>
  <p>It is free and open source under the GPL-3.0, runs on your own server with Docker Compose, and sends nothing back to us.</p>
  <div class="links"><a href="{GITHUB}">cvENGINE on GitHub</a></div>
</section>

<section class="tool">
  <h2>cvengine.live</h2>
  <p>cvENGINE, run for you by FieldCraft Cyber on a server of your own, for teams that want the results without running the platform.</p>
  <div class="links"><a href="{LIVE}">cvengine.live</a></div>
</section>
"""

FOUNDER = f"""<h1>Bill Swearingen</h1>
<p class="lead">Bill Swearingen founded FieldCraft Cyber. He has spent more than two decades in cybersecurity, from running the cyber defense of a Fortune 500 telecom to building the Kansas City security community, and he still does the work himself.</p>

<h2>Career</h2>
<ul class="plain">
  <li><b>Chief Information Security Officer, CenturyLink (now Lumen).</b> Built the cyber defense organization from the ground up, including incident response and threat intelligence, and led a 217 person global security team through major cyber events with direct FBI coordination.</li>
  <li><b>Senior Cyber Strategist and Red Team Lead, IronNet Cybersecurity.</b> At the firm founded by former NSA Director General Keith Alexander, led red team operations and contributed to national cybersecurity strategy for an allied nation.</li>
  <li><b>Founding Partner, <a href="https://trifident.com/">TRIFIDENT</a>.</b> Co-founded the cybersecurity advisory firm serving private equity, family offices, law firms and leadership teams.</li>
  <li><b>Founder, FieldCraft Cyber.</b> Incident response and security engineering for ultra high net worth families and family offices.</li>
</ul>

<h2>Built</h2>
<ul class="plain">
  <li><b><a href="https://www.seckc.org/">SecKC</a>.</b> Co-founded in 2009, now the world's largest monthly cybersecurity meetup, drawing hundreds of practitioners to Kansas City every month.</li>
  <li><b><a href="{GITHUB}">cvENGINE</a>.</b> Created the free and open source attack surface and CVE platform that checks every new CVE against an organization's hosts, and <a href="{LIVE}">cvengine.live</a>, its hosted service.</li>
  <li><b><a href="https://norecognition.org/">noRecognition</a>.</b> Research into AI generated adversarial patterns that stop surveillance cameras from detecting the person or vehicle they cover. After some 31 million tests, the pattern defeated a Flock camera in a live demonstration at DEF CON 34, and the work was presented at Black Hat USA 2026 and covered by TechCrunch.</li>
  <li><b>Cowtown Computer Congress.</b> Co-founded Kansas City's hackerspace.</li>
  <li><b><a href="https://github.com/hevnsnt/Awesome_Incident_Response">Awesome Incident Response</a>.</b> A curated list of incident response tools and resources used by security teams worldwide.</li>
</ul>

<h2>Community and credentials</h2>
<ul class="plain">
  <li>Former President of InfraGard Kansas City, the FBI partnership for protecting critical infrastructure.</li>
  <li>DEF CON and Black Hat speaker.</li>
  <li>CISSP and CISM. Former TS/SCI clearance. Dual bachelor's degrees in Management Information Systems and Business Administration, Kansas State University.</li>
</ul>

<p>Find Bill on <a href="https://www.linkedin.com/in/billswearingen">LinkedIn</a> and on GitHub as <a href="https://github.com/hevnsnt">hevnsnt</a>.</p>

{NOT_FOR_HIRE}
"""

NOTFOUND = """<h1>Not found</h1>
<p class="lead">There is nothing at this address.</p>
<p><a href="/">Go to the FieldCraft Cyber home page</a></p>
"""

SERVICES = {
 "/incident-response/": ("Incident response", "Incident response for ultra high net worth families and family offices: account takeover, payment fraud, SIM swaps, compromised devices and extortion."),
 "/security-engineering/": ("Security engineering", "Security engineering for ultra high net worth families: identity, family office systems, home networks, devices, travel and exposure monitoring."),
}


def service(path):
    name, d = SERVICES[path]
    return {"@type": "Service", "@id": SITE + path + "#service", "name": name, "serviceType": name,
            "description": d, "provider": {"@id": ORG_ID}, "areaServed": "US",
            "audience": {"@type": "Audience", "audienceType": "Ultra high net worth individuals, families and family offices"}}


def write_llms():
    import html as H, re
    def text(body):
        t = re.sub(r"<svg.*?</svg>", "", body, flags=re.S)
        t = re.sub(r"<i></i>", "", t)
        t = re.sub(r"<h[12][^>]*>(.*?)</h[12]>", lambda m: "\n## " + m.group(1) + "\n", t, flags=re.S)
        t = re.sub(r"<h3[^>]*>(.*?)</h3>", lambda m: "\n### " + m.group(1) + "\n", t, flags=re.S)
        t = re.sub(r'<a [^>]*href="([^"]+)"[^>]*><strong>(.*?)</strong>(.*?)</a>', lambda m: f"- [{m.group(2)}]({SITE + m.group(1) if m.group(1).startswith('/') else m.group(1)}): {m.group(3)}", t, flags=re.S)
        t = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', lambda m: f"[{m.group(2)}]({SITE + m.group(1) if m.group(1).startswith('/') else m.group(1)})", t, flags=re.S)
        t = re.sub(r"<li>", "- ", t)
        t = re.sub(r"<b>(.*?)</b>", r"**\1**", t)
        t = re.sub(r"<[^>]+>", "", t)
        t = H.unescape(t).replace("\u00a0", " ")
        t = "\n".join(l.strip() for l in t.splitlines())
        return re.sub(r"\n{3,}", "\n\n", t).strip()
    summary = f"""# FieldCraft Cyber

> FieldCraft Cyber LLC (Kansas City, Missouri) is an elite cybersecurity firm that protects ultra high net worth (UHNW) individuals, their families and family offices. It does incident response and security engineering for a small number of families. It is not available for hire: it takes no new engagements and answers no requests for proposals, partnership offers or sales calls. FieldCraft Cyber builds cvENGINE, a free and open source attack surface and CVE platform, and runs the hosted service cvengine.live.

Facts:
- Name: FieldCraft Cyber (legal name FieldCraft Cyber LLC), Kansas City, Missouri, United States.
- Founder: Bill Swearingen (hevnsnt), former CISO of CenturyLink (now Lumen), co-founder of SecKC and TRIFIDENT, creator of cvENGINE and noRecognition.
- Clients: ultra high net worth individuals, their families and family offices. Client names are never disclosed.
- Availability: not available for hire, no new engagements.
- Services for existing clients: incident response and security engineering.
- Tools: cvENGINE (free, open source, GPL-3.0, self-hosted with Docker Compose, sends no data back to FieldCraft Cyber; current release 1.5.0) and cvengine.live (cvENGINE hosted by FieldCraft Cyber).
- Last updated: {UPDATED}.

## Pages
- [Home]({SITE}/): who FieldCraft Cyber is and who it protects
- [Incident response]({SITE}/incident-response/): {SERVICES["/incident-response/"][1]}
- [Security engineering]({SITE}/security-engineering/): {SERVICES["/security-engineering/"][1]}
- [Tooling]({SITE}/tooling/): cvENGINE and cvengine.live
- [Founder]({SITE}/founder/): Bill Swearingen's career and the projects he built

## Tools
- [cvENGINE on GitHub]({GITHUB}): source code, install guide and release notes
- [cvengine.live]({LIVE}): cvENGINE hosted by FieldCraft Cyber

## Optional
- [Full text of this site]({SITE}/llms-full.txt)
"""
    open(os.path.join(ROOT, "llms.txt"), "w").write(summary)
    full = [summary.split("## Pages")[0].strip()]
    for p, (t, d, body) in TEXT.items():
        full.append(f"---\n\n# {t}\nURL: {SITE}{p}\n\n{text(body)}")
    open(os.path.join(ROOT, "llms-full.txt"), "w").write("\n\n".join(full) + "\n")
    urls = list(TEXT)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


if __name__ == "__main__":
    page("/", "FieldCraft Cyber",
         "FieldCraft Cyber is an elite cybersecurity firm protecting ultra high net worth individuals, their families and family offices. Not available for hire.",
         HOME, "FieldCraft Cyber: Ultra High Net Worth Cybersecurity")
    page("/incident-response/", "Incident response", SERVICES["/incident-response/"][1], IR,
         "Incident Response for UHNW Families | FieldCraft Cyber", [service("/incident-response/")])
    page("/security-engineering/", "Security engineering", SERVICES["/security-engineering/"][1], ENG,
         "Security Engineering for UHNW Families | FieldCraft Cyber", [service("/security-engineering/")])
    page("/tooling/", "Tooling",
         "cvENGINE, FieldCraft Cyber's free and open source attack surface and CVE platform, on GitHub, and cvengine.live, the hosted service.",
         TOOLS, "cvENGINE and cvengine.live: Tooling | FieldCraft Cyber", [CVENGINE])
    page("/founder/", "Bill Swearingen, founder",
         "Bill Swearingen, founder of FieldCraft Cyber: former CISO of CenturyLink, co-founder of SecKC and TRIFIDENT, creator of cvENGINE and noRecognition.",
         FOUNDER, "Bill Swearingen, Founder | FieldCraft Cyber", [BILL])
    p = page("/404/", "Not found", "Page not found.", NOTFOUND, "Not found | FieldCraft Cyber", index=False)
    os.replace(p, os.path.join(ROOT, "404.html")); os.rmdir(os.path.dirname(p))
    write_llms()
    print("built", list(TEXT))
