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
       ("/tooling/", "Tooling")]

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='30' "
           "fill='%23000' stroke='%23777' stroke-width='3'/%3E%3Ccircle cx='32' cy='32' r='8' fill='%23999'/%3E%3C/svg%3E")


def page(path, title, desc, body):
    nav = "\n    ".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{t}</a>' for h, t in NAV)
    full_title = "FieldCraft Cyber" if path == "/" else f"{title} | FieldCraft Cyber"
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://fieldcraftcyber.com{path}">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://fieldcraftcyber.com{path}">
<meta property="og:type" content="website">
<link rel="icon" href="{FAVICON}">
<link rel="stylesheet" href="/site.css">
</head>
<body>
<header class="top"><div class="in">
  <a class="brand" href="/">{SMALL}<span>FieldCraft Cyber</span></a>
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
<p class="lead">FieldCraft Cyber is an elite cybersecurity firm that protects ultra high net worth individuals, their families and the offices that run their affairs.</p>
<p>Wealth draws attackers who do their homework. They target the family office's wire approvals, the principal's phone number, the children's accounts, the home network and the staff who hold the keys. We work inside that whole picture, for a small number of families, and we stay with them.</p>

{NOT_FOR_HIRE}

<h2>What we do</h2>
<div class="paths">
  <a href="/incident-response/"><strong>Incident response</strong>When an account, a device or a payment is compromised, we contain it, find out what happened and close the way in.</a>
  <a href="/security-engineering/"><strong>Security engineering</strong>We design and build the security around a principal's life: identity, the family office, the homes, the devices and travel.</a>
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

<section class="tool">
  <h3>cvENGINE</h3>
  <p>A new CVE drops. Which of your internet-facing hosts does it hit? cvENGINE finds your hosts from your domains, works out what software each one runs, and checks every new CVE against them as it lands. It shows which matches it proved on the host with a read-only check, and which rest only on a version number.</p>
  <p>It is free and open source under the GPL-3.0, runs on your own server with Docker Compose, and sends nothing back to us.</p>
  <div class="links"><a href="{GITHUB}">cvENGINE on GitHub</a></div>
</section>

<section class="tool">
  <h3>cvengine.live</h3>
  <p>cvENGINE, run for you by FieldCraft Cyber on a server of your own, for teams that want the results without running the platform.</p>
  <div class="links"><a href="{LIVE}">cvengine.live</a></div>
</section>
"""

NOTFOUND = """<h1>Not found</h1>
<p class="lead">There is nothing at this address.</p>
<p><a href="/">Go to the FieldCraft Cyber home page</a></p>
"""

if __name__ == "__main__":
    for args in [
        ("/", "FieldCraft Cyber", "FieldCraft Cyber is an elite cybersecurity firm protecting ultra high net worth individuals, their families and family offices. Not available for hire.", HOME),
        ("/incident-response/", "Incident response", "How FieldCraft Cyber responds when a client family's accounts, devices or payments are compromised.", IR),
        ("/security-engineering/", "Security engineering", "How FieldCraft Cyber designs and builds security around a principal's identity, family office, homes, devices and travel.", ENG),
        ("/tooling/", "Tooling", "cvENGINE, FieldCraft Cyber's free and open source CVE and attack surface platform, and cvengine.live, the hosted service.", TOOLS),
    ]:
        print(page(*args))
    p = page("/404/", "Not found", "Page not found.", NOTFOUND)
    os.replace(p, os.path.join(ROOT, "404.html")); os.rmdir(os.path.dirname(p))
