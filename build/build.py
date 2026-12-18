#!/usr/bin/env python3
"""Builds the static BMTT site into the repo root. Shared header and footer live here.
Run: python3 build/build.py"""
import os, re, json

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DOMAIN = 'https://biomedicalthinktank.com'
EMAIL = 'parker@biomedicalthinktank.com'
BOOK = 'https://calendar.app.google/CxUqJc6fE9YNX5oQA'
V = '31'  # cache-busting version for style.css and site.js

NAV = [('how-it-works.html', 'How it works'), ('universities.html', 'For universities'), ('partners.html', 'For partners'),
       ('students.html', 'For students'), ('team.html', 'Team')]

def header(active):
    items = ''.join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    cta_cur = ' aria-current="page"' if active == 'contact.html' else ''
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Biomedical Think-Tank home">
      <img src="bmtt-logo-240.png" alt="" width="40" height="40">
      <span class="brand-name">Biomedical Think-Tank</span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <ul class="nav" id="site-nav">
      {items}
      <li><a class="nav-cta" href="contact.html"{cta_cur}>Contact</a></li>
    </ul>
  </div>
</header>'''

FOOTER = f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <div class="foot-brand"><img src="bmtt-logo-240.png" alt="" width="40" height="40"><span>Biomedical Think-Tank</span></div>
        <p>A venture studio that works with universities to turn their IP and their students into healthcare companies.</p>
      </div>
      <div>
        <h2>Studio</h2>
        <ul>
          <li><a href="how-it-works.html">How it works</a></li>
          <li><a href="how-it-works.html#faq">FAQ</a></li>
          <li><a href="team.html">Team</a></li>
          <li><a href="join.html">Join the team</a></li>
        </ul>
      </div>
      <div>
        <h2>Work with us</h2>
        <ul>
          <li><a href="universities.html">Partner universities</a></li>
          <li><a href="partners.html#departments">Departments and faculty</a></li>
          <li><a href="partners.html#clinical">Clinical partners</a></li>
          <li><a href="partners.html#studios">Venture studios</a></li>
          <li><a href="students.html">Students</a></li>
        </ul>
      </div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li><a href="mailto:{EMAIL}">Email</a></li>
          <li><a href="{BOOK}" target="_blank" rel="noopener">Book 30 minutes</a></li>
          <li><a href="https://www.linkedin.com/company/biomedical-think-tank/" target="_blank" rel="noopener">LinkedIn</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-base">
      <span>&copy; <span data-year>2026</span> Biomedical Think-Tank, Inc.</span>
      <span>biomedicalthinktank.com</span>
    </div>
  </div>
</footer>
<script src="site.js?v={V}" defer></script>'''

def page(fname, title, desc, body, extra_head=''):
    full_title = title if fname == 'index.html' else f'{title} | Biomedical Think-Tank'
    url = DOMAIN + '/' + ('' if fname == 'index.html' else fname[:-5])
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Biomedical Think-Tank">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/share-card.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Biomedical Think-Tank: turning university IP into healthcare companies">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B2A33">{'<meta name="robots" content="noindex">' if fname in ('thanks.html','404.html') else ''}
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="icon" type="image/png" sizes="64x64" href="favicon-64.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@400;500;600;700;800&amp;family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&amp;display=swap">
<script>document.documentElement.className+=" js"</script>
<link rel="stylesheet" href="style.css?v={V}">{extra_head}
</head>
<body>
{header(fname)}
<main id="main">
{body}
</main>
{FOOTER}
</body>
</html>
'''
    # clean URLs: GitHub Pages serves /page for page.html, so link without the extension
    html = re.sub(r'(href|data-next)="(?:https://biomedicalthinktank\.com/)?([a-z0-9-]+)\.html',
                  lambda m: f'{m.group(1)}="/' + ('' if m.group(2) == 'index' else m.group(2)), html)
    # assets load from the site root so pages at any path (like the 404 page) find them
    html = re.sub(r'(href|src|srcset)="(?!https?:|mailto:|/|#)([^"]+\.(?:css|js|png|webp)[^"]*)"', r'\1="/\2"', html)
    # house style: no em dashes anywhere
    assert '\u2014' not in html and '&mdash;' not in html and '&#8212;' not in html, f'em dash in {fname}'
    with open(os.path.join(OUT, fname), 'w') as f:
        f.write(html)

def head(h1, lead, extra='', cls=''):
    return f'''<section class="page-head{cls}">
  <div class="wrap">
    <div class="split">
      <h1>{h1}</h1>
      <div><p class="lead">{lead}</p>{extra}</div>
    </div>
  </div>
</section>'''

def sec_head(h2, lead=''):
    if not lead:
        return f'<div class="sec-head solo"><h2>{h2}</h2></div>'
    return f'<div class="sec-head"><h2>{h2}</h2><p class="lead">{lead}</p></div>'

CTA = f'''<section class="dark cta">
  <div class="wrap grid">
    <div>
      <h2>Start with one conversation.</h2>
      <p>Tech-transfer offices, departments, clinical partners, and studios usually begin with one small, concrete step. Thirty minutes is enough to find yours.</p>
    </div>
    <div class="btns">
      <a class="btn btn-white" href="{BOOK}" target="_blank" rel="noopener">Book 30 minutes with Parker</a>
      <a class="btn btn-line-white" href="contact.html">Other ways to reach us</a>
    </div>
  </div>
</section>'''

ARROW = '<svg width="18" height="18" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.6"/></svg>'

# ---------------------------------------------------------------- hero shelf
TECH = ['Surface-eroding implant', 'Drug-eluting coating', 'Wearable ECG patch', 'Microfluidic assay',
        'Catheter tip sensor', 'Wound-healing hydrogel', 'Neonatal vitals monitor', 'Resorbable bone scaffold',
        'Point-of-care sepsis test', 'Ophthalmic drug insert', 'Smart inhaler module', 'Portable ultrasound array',
        'Glucose-sensing ink', 'Surgical retractor redesign', 'Targeted nanoparticle', 'Fall-risk algorithm',
        'Dialysis access graft', 'Bioabsorbable bone screw', 'Stroke rehab orthosis', 'Antimicrobial suture',
        'Imaging contrast agent', 'Tremor-damping glove', 'Biopsy needle guide', 'Sleep apnea sensor']
SHORT = [2, 5, 8, 13, 16]
PICK = 8
tiles = ''.join(f'<div class="tile"><b>T-{i+1:02d}</b><span>{t}</span></div>' for i, t in enumerate(TECH))
SHELF = f'''<figure class="shelf" data-shelf data-short="{','.join(map(str, SHORT))}" data-pick="{PICK}" aria-label="Illustration: one student team screens 24 university technologies, writes a market read on each, shortlists five, and builds around its best fit. Many teams screen in parallel.">
      <div class="shelf-top">
        <span class="shelf-title">One team&#8217;s slate</span>
        <span class="shelf-count">24 technologies</span>
      </div>
      <div class="shelf-grid" aria-hidden="true">{tiles}</div>
      <figcaption class="shelf-cap" data-step="0">
        <div class="cap-top">
          <ol class="cap-steps" aria-hidden="true"><li></li><li></li><li></li></ol>
          <span class="cap-n">Step 1 of 3</span>
          <button type="button" data-replay>Replay</button>
        </div>
        <p class="cap-text" aria-live="polite">A one-page market memo on every technology</p>
        <p class="cap-sub">Many teams can screen a portfolio in parallel.</p>
      </figcaption>
    </figure>'''


# ---------------------------------------------------------------- HOME
ROUTER = [
    ('universities.html', 'I work in tech transfer', 'Partner university selection for 2027 to 2030', 'var(--blue)'),
    ('partners.html#departments', 'I teach or run a program', 'A venture course your department can run', 'var(--mid)'),
    ('partners.html#clinical', 'I work in a hospital or clinic', 'Your unmet needs, worked by trained teams', 'var(--teal)'),
    ('partners.html#studios', 'I run a studio or invest', 'De-risked foundations built to your criteria', 'var(--ink)'),
    ('students.html', 'I am a student', 'Free, for any year or major', 'var(--teal-band)'),
]
router = ''.join(f'<li><a href="{h}" style="--c:{c}"><span><b>{t}</b><small>{d}</small></span><span class="go">{ARROW}</span></a></li>' for h, t, d, c in ROUTER)

WAYS = [
 ('var(--teal)', 'var(--teal-text)', '', 'Starts in the clinic', 'New ventures from unmet needs',
  'Students shadow clinicians and document unmet needs. The strongest become new ventures, or get matched to university technology that already fits.',
  'Ventures built on demand that already exists'),
 ('var(--mid)', '#1E7FA0', ' w2', 'Connects the two', 'A needs pipeline for faculty',
  'Students hand faculty well-defined clinical gaps. Instead of science created for its own sake and then searching for a use, faculty innovate around needs we already know exist.',
  'Research with a market waiting for it'),
 ('var(--blue)', 'var(--blue-text)', '', 'Starts in the portfolio', 'Student teams around university IP',
  'The portfolio sweep finds two kinds of stranded IP: technology built for a clear need that never had a team, and strong science aimed at the wrong problem. Teams carry each one to market.',
  'Stranded IP licensed and launched'),
]
ways = ''.join(f'<article class="way{w}" style="--c:{c};--kc:{kc}"><div class="way-bar"></div><p class="k">{k}</p><h3>{t}</h3><p>{d}</p><p class="out">{o}</p></article>' for c, kc, w, k, t, d, o in WAYS)

STEPS = [
    ('Find', 'Students document unmet needs in clinical settings, or take on technologies from a university portfolio.'),
    ('Scope', 'The strongest ideas become problem statements, backed by market analysis and interviews with clinicians and buyers.'),
    ('Build lean', 'Teams test cheap prototypes and MVPs, and clear a gate review before each step forward.'),
    ('Launch', 'Each validated venture is co-founded with students, built in-house, or handed to a partner studio.'),
]
steps = ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in STEPS)

home = f'''<section class="home-hero">
  <div class="wrap grid">
    <div>
      <h1>Turning university IP into healthcare companies.</h1>
      <p class="lead">BMTT is a venture studio that works with universities. We train students to find unmet clinical needs and vet university patents, then build the strongest ideas into companies.</p>
      <nav class="router" aria-label="Find your starting point">
        <p>Find your starting point</p>
        <ul>{router}</ul>
      </nav>
    </div>
    <div>{SHELF}</div>
  </div>
</section>

<section class="sec mist">
  <div class="wrap">
    <p class="statement">Universities are full of ideas that could become companies. Most stall in a patent portfolio or leave with a graduating class.</p>
    <div class="pair">
      <article>
        <svg class="pviz" viewBox="0 0 320 110" aria-hidden="true">
          {''.join(f'<rect x="{10+i*25}" y="{30 if i%3 else 24}" width="17" height="{56 if i%3 else 62}" class="{"lit" if i==7 else "doc"}"/>' for i in range(12))}
          <path d="M4 88 H316" class="shelfline"/>
          <text x="194" y="16" text-anchor="middle" class="hi">Licensed</text>
          <text x="10" y="106">Available technologies on the shelf</text>
        </svg>
        <h3>In the tech-transfer office</h3>
        <p>Research universities file hundreds of patents, and only a small share are ever licensed. The technology is rarely the problem. Moving it takes people, time, and a team willing to build.</p>
      </article>
      <article>
        <svg class="pviz" viewBox="0 0 320 110" aria-hidden="true">
          <path d="M20 58 H230" class="tl"/><path d="M230 58 H312" class="tl dash"/>
          <circle cx="20" cy="58" r="6" class="dot"/><circle cx="90" cy="58" r="6" class="dot"/><circle cx="160" cy="58" r="6" class="dot"/><circle cx="230" cy="58" r="8" class="end"/>
          <text x="20" y="88" text-anchor="middle">Need</text><text x="90" y="88" text-anchor="middle">Prototype</text><text x="160" y="88" text-anchor="middle">Pitch</text>
          <text x="230" y="32" text-anchor="middle" class="hi">Semester ends</text>
          <text x="290" y="88" text-anchor="middle">?</text>
        </svg>
        <h3>In classrooms, labs, and clinics</h3>
        <p>Students spot real problems and build credible early prototypes every year. When the semester ends or the student graduates, the work usually stops.</p>
      </article>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {sec_head('Three ways we put a university&#8217;s talent to work', 'Ventures start beside clinicians or inside the patent portfolio. Where the two meet, clinical needs point faculty research and existing IP at problems worth solving.')}
    <div class="ways">{ways}</div>
    <p class="more"><a class="textlink" href="how-it-works.html#map">See the full map of how it works</a></p>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {sec_head('How a venture moves through BMTT', 'Whichever way a team starts, it moves through the same four steps.')}
    <ol class="seq">{steps}</ol>
  </div>
</section>

<section class="sec mist">
  <div class="wrap founder">
    <div class="founder-side">
      <picture class="headshot"><source srcset="parker-brewster.webp" type="image/webp"><img src="parker-brewster.png" alt="Parker Brewster" width="480" height="480" loading="lazy" decoding="async"></picture>
      <p class="sig">Parker Brewster, PhD<span>Founder and CEO</span></p>
      <ul class="creds"><li>PhD, Biomedical Engineering</li><li>Former NIH NCATS fellow</li><li>Seven-plus years in venture</li><li>Author, <em>From Shelf to Startup</em></li></ul>
    </div>
    <div>
      <h2 style="margin-bottom:24px">Why I started BMTT</h2>
      <div class="prose">
        <p>In high school I was aggressively pre-med, shadowing physicians every chance I got. One day a surgeon complained about angioplasty, and I went home and sketched twenty different ways to do it better. That became my first startup, and it taught me I loved translational science more than the practice of medicine. I pushed it through accelerators in college, ended up in venture capital, and stayed in venture through a master&#8217;s and a PhD, working with six different firms.</p>
        <p>When the venture studio model took off, I called studio founders around the world to learn what to build and what to avoid. They kept telling me the same thing: finding good ventures was their bottleneck. They were paying entrepreneurs-in-residence real salaries to source a handful of ideas, while senior design classes were producing potentially life-saving projects every year that went nowhere.</p>
      </div>
      <blockquote class="pull">Students are always asked whether they want industry or academia. Almost no one asks them about startups.</blockquote>
      <div class="prose">
        <p>Only a small share of students ever see themselves as founders. BMTT is built around that. We push students to found, and we co-found with the ones who do. When others head to medical school, a PhD, or industry, the experience goes with them and their ideas keep moving instead of collecting dust.</p>
      </div>
      <div class="facts">
        <div class="fact"><b>100+</b><span>conversations with venture studios before launch</span></div>
        <div class="fact"><b>200+</b><span>students joined the pilot in its first few months</span></div>
      </div>
      <p class="more"><a class="textlink" href="team.html">Meet the team</a></p>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="callout">
      <p><b>We are selecting partner universities for 2027 to 2030.</b>A three-year cycle begins in June 2027, with six universities per cycle.</p>
      <a class="btn btn-white" href="universities.html">See how selection works</a>
    </div>
  </div>
</section>

{CTA}'''

ORG_LD = '''
<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Biomedical Think-Tank, Inc.","alternateName":"BMTT","url":"https://biomedicalthinktank.com/","logo":"https://biomedicalthinktank.com/BmttLogo.png","email":"parker@biomedicalthinktank.com","founder":{"@type":"Person","name":"Parker Brewster"},"sameAs":["https://www.linkedin.com/company/biomedical-think-tank/"],"description":"A venture studio that partners with universities to turn university IP and student talent into healthcare companies."}</script>'''

page('index.html', 'Biomedical Think-Tank | University venture studio for healthcare',
     'BMTT is a venture studio that works with universities to turn their IP and their students into healthcare companies.',
     home, ORG_LD)

# ---------------------------------------------------------------- THE MAP
def mk(k, t):  # arrowhead marker
    c = {'t': '#029BAB', 'b': '#2A8AC6', 'k': '#0B2A33', 'g': '#8FA3A7'}[k]
    return f'<marker id="ah-{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>'

OPPS = [
 ('', 0, 'A need with no answer yet', 'Students design a solution around the problem and build a venture from it.', 'From the clinic'),
 ('', 288, 'A gap that calls for new research', 'Well-defined clinical gaps go to faculty, so new research starts from a problem worth solving.', 'From the clinic, to faculty'),
 (' both', 576, 'Strong science, wrong problem', 'IP built for the sake of the science is matched to a documented need or an overlooked market.', 'Where the clinic meets the portfolio'),
 (' port', 864, 'Right problem, no team', 'IP built for a clear need that never had people to carry it. Students pick up where the inventors stopped.', 'From the portfolio'),
]
EXITS = [
 ('', 'Co-found with students', 'BMTT joins the student team as institutional co-founder.'),
 ('', 'Build in-house', 'BMTT carries it forward, with students as advisors.'),
 ('', 'Feed a partner studio', 'A de-risked foundation goes to a studio that builds it out.'),
 (' solo', 'Students build it', 'When BMTT passes, we help students take it forward on their own.'),
]
BUILD = '<li><span class="n" style="color:var(--teal)">1</span><span class="t">Customer discovery and market analysis</span></li><li><span class="n" style="color:var(--mid)">2</span><span class="t">Lean prototypes and MVPs</span></li><li><span class="n" style="color:var(--blue)">3</span><span class="t">Gate review: go, change course, or stop</span></li>'
TEAMS_P = 'Undergraduate and graduate students from across campus form a team around each opportunity and carry it forward.'
exits = ''.join(f'<div class="{c.strip()}"><h4>{t}</h4><p>{d}</p></div>' for c, t, d in EXITS)

MAP = f'''<figure class="map" aria-labelledby="map-cap">
  <figcaption id="map-cap" class="visually-hidden">How BMTT works. Students start in the clinic and in the university portfolio. What they find sorts into four kinds of opportunity: a need with no answer yet, a gap that calls for new research, strong science aimed at the wrong problem, and the right problem with no team. Student teams carry each opportunity through discovery, prototypes, and gate reviews to one of four exits.</figcaption>
  <div class="map-scale" data-map>
    <div class="map-desk" aria-hidden="true">
      <svg class="lines" width="1120" height="1060" viewBox="0 0 1120 1060" fill="none">
        <defs>{mk('t','')}{mk('b','')}{mk('k','')}{mk('g','')}</defs>
        <g stroke="#029BAB" stroke-width="2.5"><path d="M272 118V150"/><path d="M128 150H680"/><path d="M128 150V222" marker-end="url(#ah-t)"/><path d="M416 150V222" marker-end="url(#ah-t)"/><path d="M680 150V222" marker-end="url(#ah-t)"/></g>
        <g stroke="#2A8AC6" stroke-width="2.5"><path d="M848 118V150"/><path d="M728 150H992"/><path d="M728 150V222" marker-end="url(#ah-b)"/><path d="M992 150V222" marker-end="url(#ah-b)"/></g>
        <g stroke="#2A8AC6" stroke-width="1.5" stroke-opacity=".7"><path d="M545 330C566 330 560 250 560 200V150C560 136 566 128 584 124" marker-end="url(#ah-b)"/></g>
        <g stroke="#0B2A33" stroke-width="2.5">
          <path d="M128 452V540"/><path d="M704 452V540"/><path d="M992 452V540"/><path d="M128 540H992"/><path d="M560 540V582" marker-end="url(#ah-k)"/>
          <path d="M560 690V730" marker-end="url(#ah-k)"/>
          <path d="M560 842V874"/><path d="M140 874H980"/>
          <path d="M140 874V906" marker-end="url(#ah-k)"/><path d="M420 874V906" marker-end="url(#ah-k)"/><path d="M700 874V906" marker-end="url(#ah-k)"/>
        </g>
        <g stroke="#8FA3A7" stroke-width="2" stroke-dasharray="5 5"><path d="M980 874V906" marker-end="url(#ah-g)"/></g>
      </svg>
      <div class="mapbox lane clinic" style="left:0;top:0;width:544px"><h3>In the clinic</h3><p>Students shadow clinicians and document the unmet needs they see.</p></div>
      <div class="mapbox lane portfolio" style="left:576px;top:0;width:544px"><h3>In the portfolio</h3><p>Students work through available technologies, a portfolio that need-informed research keeps growing.</p></div>
      <p class="mapbox mlabel" style="left:140px;top:160px;width:260px;color:var(--teal-text)">Every need is checked against the portfolio</p>
      <p class="mapbox mlabel" style="left:744px;top:160px;width:232px;color:var(--blue-text);text-align:center">The sweep finds two kinds of stranded IP</p>
      {''.join(f'<div class="mapbox opp{c}" style="left:{x}px;top:228px"><h4>{t}</h4><p>{d}</p></div>' for c, x, t, d, s in OPPS)}
      <div class="mapbox teams" style="left:0;top:588px"><h3>Student venture teams</h3><p>{TEAMS_P}</p></div>
      <ol class="mapbox build" style="left:0;top:736px">{BUILD}</ol>
      <p class="mapbox mlabel" style="left:0;top:862px;background:#fff;padding-right:12px;color:var(--ink-3)">Four ways out</p>
      <div class="mapbox exits" style="left:0;top:912px">{exits}</div>
    </div>
  </div>
  <div class="map-mob">
    <div class="lanes">
      <div class="lane clinic"><h3>In the clinic</h3><p>Students document unmet needs.</p></div>
      <div class="lane portfolio"><h3>In the portfolio</h3><p>Students work through available IP.</p></div>
    </div>
    <p class="sub">What they find</p>
    {''.join(f'<div class="mcard{c}"><p class="src">{s}</p><h4>{t}</h4><p>{d}</p></div>' for c, x, t, d, s in OPPS)}
    <div class="vline"></div>
    <div class="teams"><h3>Student venture teams</h3><p>{TEAMS_P}</p></div>
    <ol class="build">{BUILD}</ol>
    <p class="sub">Four ways out</p>
    <div class="exits">{exits}</div>
  </div>
</figure>'''

FAQ = [
 ('What is a venture studio?',
  ['A venture studio is an institutional co-founder. It creates or co-creates companies, supplying both the operational know-how and the early resources needed to take an idea from concept to company. Accelerators invest in founders who arrive with ideas already formed. Studios originate ventures themselves, take an active role in the build, and hold meaningful equity throughout.']),
 ('Why a studio instead of an accelerator or a program?',
  ['Studios offer proactive deal creation rather than passive deal selection, operational support that improves survival rates, and more disciplined company structures that follow-on investors prefer. Industry benchmarks show studio-built companies reaching seed roughly three times faster with materially higher returns. For deeper reading on studio design, we recommend <a href="https://www.linkedin.com/in/maxpog/" target="_blank" rel="noopener">Max Pog</a> and <a href="https://www.linkedin.com/in/mrburris/" target="_blank" rel="noopener">Matthew Burris</a>.']),
 ('What is a feeding studio?',
  ['A feeding studio works at the earliest stage of the pipeline. It identifies the problem, runs the analyses and customer discovery, builds the early prototype, and maps the regulatory path where needed. It then feeds that de-risked foundation to a studio or founder who specializes in scale, while holding an equity stake.',
   'BMTT is both a standard studio and a feeding studio. Because trained student teams carry the early work, we can explore dozens of opportunities a year, far more than a conventional studio building two to five companies internally.']),
 ('Who owns the IP?',
  ['University IP stays university IP, governed by each university&#8217;s own policies and licensing process. We run programming around that IP long before any agreement is negotiated: teams learn to vet patents, screen a portfolio, and test demand first, so by the time a licensing conversation starts, both sides know far more about what they are committing to.',
   'Where BMTT determines that student work warrants a patent, BMTT may file and fund it, subject to applicable university policies, and would own the resulting IP. Students who contribute are named as inventors or authors where their contributions qualify, and may be invited to co-found the company that results.']),
 ('What does it cost a university?',
  ['There is no fee to start working with BMTT. We ask for a non-confidential list of available technologies and a point of contact. Licensing terms are worked out case by case under each university&#8217;s own framework.']),
 ('How does BMTT make money?',
  ['BMTT earns equity in the ventures it co-founds, builds, or feeds out. Every route out leaves BMTT holding a position, which is what keeps the model free for universities and students. Where it fits, we also pursue non-dilutive funding such as SBIR and STTR to support specific technologies.']),
 ('Why focus on students?',
  ['Campuses are full of capstone projects, thesis work, clinical observations, and prototypes with no route to market, and traditional tech transfer rarely touches early student work. Students bring fresh eyes and real motivation, and they are already in the labs and clinical settings where needs surface. Trained in translation and markets before an idea is locked in, they start the pipeline earlier than any single course or competition can.']),
 ('When should students get involved?',
  ['Any time. We recruit undergraduate and graduate students across all years and majors. Earlier students get more time with the process, and later students bring deeper technical and clinical experience. Either way, they leave with translational experience they can point to in applications and interviews.']),
 ('Do students have to co-found a company with BMTT?',
  ['Founding is encouraged, and contributors have a place. When BMTT co-develops a venture and invests in its IP, BMTT holds first rights to it. Students who helped build it may be invited to stay on as co-founders or advisors, and their contributions are credited. Roles are agreed case by case.',
   'For opportunities BMTT decides not to pursue in-house, we can help students take them forward on their own, including guidance through the translational process.']),
 ('Will investors back a student-founded medtech company?',
  ['Many investors hesitate, and for understandable reasons: first-time, part-time founders carry execution risk. An institutional co-founder addresses that directly. With BMTT alongside the team, an investor is backing seasoned operators, a structured process, and built-in continuity. We structure our stake with future rounds in mind.']),
 ('How does BMTT de-risk a venture before it leaves?',
  ['Through process and through routing. Teams screen a wide slate of technologies or needs, validate the problem with real customer evidence, clarify the IP path, and clear gate reviews written to the criteria of the studios and investors who receive the work. Then each validated foundation is matched to the route that best fits its risk profile, capital needs, and team.']),
]
faq = ''.join(f'<details><summary>{q}</summary><div class="a">{"".join(f"<p>{p}</p>" for p in a)}</div></details>' for q, a in FAQ)
FAQ_LD = '<script type="application/ld+json">' + __import__('json').dumps({
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', ' '.join(a)).replace('&#8217;', "'")}} for q, a in FAQ]
}) + '</script>'


# ---------------------------------------------------------------- HOW IT WORKS
STAGES = [
    ('Recruit and form', 'Bring in undergraduate and graduate students across all years, along with first-time founders and interested faculty, and form teams from across campus.', 'A committed team', 'BMTT recruiting and the program'),
    ('Learn the fundamentals', 'Early modules teach every team to find and scope a clinical need, and to read and pressure-test a patent on its own.', 'A shared vocabulary and scoring rubric', 'The program'),
    ('Source the opportunity', 'Some teams take on a slate of technologies from a partner tech-transfer office and write a one-page market read on each. Others source clinical needs through shadowing and outreach and scope each into a problem statement.', 'Market one-pagers or problem statements', 'The team, reviewed by BMTT'),
    ('Build from the problem', 'Teams learn market analysis and segmentation, shape the technology or the need into a solution, and test it with a lean prototype or MVP.', 'A problem brief and a first prototype', 'The team, coached by BMTT'),
    ('Converge', 'Each team commits to the venture it is best positioned to build, weighed against market demand first, then its own skills, goals, timeline, and resources.', 'A go decision with its reasoning', 'The team, confirmed at a gate'),
    ('De-risk to fundable', 'The venture moves from patent or problem statement to a fundable foundation: IP path, customer evidence, regulatory read, and a build plan.', 'The foundation package', 'The team, with BMTT as institutional co-founder'),
    ('Route to an exit', 'The validated foundation takes one of four routes out, chosen at a gate on its own evidence.', 'A company co-founded with students, an in-house build, a foundation handed to a partner, or a student-led company', 'BMTT and the team'),
]
stages = ''.join(f'<li class="stage"><div><h3>{t}</h3><p class="meta"><b>Produces:</b> {a}<br><b>Owner:</b> {o}</p></div><p>{d}</p></li>' for t, d, a, o in STAGES)

ROUTES = [
 ('When the team is committed to carrying it', 'Co-found with students', 'Students stay on as founders. BMTT joins as institutional co-founder with an equity stake, bringing structured process, continuity, and credibility with investors who hesitate to back student-only teams.'),
 ('When the opportunity is large and the team moves on', 'Build it in-house', 'BMTT takes the venture on directly and develops it with operators from our network. In select cases we build it toward a strategic acquirer from the first day.'),
 ('When it is heavily regulated or needs deeper capital', 'Feed a partner studio', 'We hand the validated foundation to a partner studio or a capable founder, built to that partner&#8217;s own criteria, in exchange for an equity position.'),
 ('When BMTT passes', 'Students build it', 'For opportunities BMTT decides not to pursue, we can help students take them forward on their own, including guidance through the translational process.'),
]
routes = ''.join(f'<div class="route"><p class="when">{w}</p><h3>{t}</h3><p>{d}</p></div>' for w, t, d in ROUTES)

model = f'''{head('How BMTT works', 'Students start in two places: beside clinicians, where they document unmet needs, and inside a university&#8217;s portfolio, where they work through technologies already on the shelf. What they find sorts into four kinds of opportunity, and each one has a way out.')}

<section class="sec" id="map">
  <div class="wrap">
    <div style="border-top:2px solid var(--ink);padding-top:40px">{MAP}</div>
  </div>
</section>

<section class="sec mist" id="layers">
  <div class="wrap">
    {sec_head('A program that scales and a studio that stays close', 'The program lets a small team support many student teams at almost no added cost. The studio is where BMTT works directly with each venture and earns its equity.')}
    <div class="layers">
      <div class="layer">
        <h3>The self-paced program</h3>
        <p>A curriculum and workflow that moves a team from recruitment to investment readiness without BMTT in the room.</p>
        <ul class="ticks">
          <li><strong>Teaches by doing</strong><span>Each module ends in a piece of work the team produces on its own technology or need.</span></li>
          <li><strong>Paced by the team</strong><span>Written and recorded content, released on a cadence teams set, with a weekly checkpoint.</span></li>
          <li><strong>A workflow with the course</strong><span>It records the work at each step and shows where a team is stuck, so one operator can support many teams.</span></li>
          <li><strong>Repeatable</strong><span>Every new campus and cohort runs on the same structure with little added overhead.</span></li>
        </ul>
      </div>
      <div class="layer">
        <h3>The hands-on studio</h3>
        <p>BMTT engages at kickoff, after the first screen, at every gate, and at the hand-off.</p>
        <ul class="ticks">
          <li><strong>Institutional co-founder</strong><span>BMTT joins validated ventures as an experienced co-founder, which lowers the risk investors see in a student team.</span></li>
          <li><strong>Office hours and reviews</strong><span>Working sessions with direct feedback. Required at gates, available in between.</span></li>
          <li><strong>Mentors and experts</strong><span>Mentors and subject-matter experts matched to teams at the right stage.</span></li>
          <li><strong>Introductions and capital</strong><span>Licensing officers, clinicians, partner studios, and investors a student could not reach alone.</span></li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="stages">
  <div class="wrap">
    {sec_head('The venture workflow, start to finish', 'Every team moves through the same seven stages. Each stage produces something concrete and has a named owner.')}
    <ol class="stages">{stages}</ol>
  </div>
</section>

<section class="sec mist" id="screening">
  <div class="wrap">
    {sec_head('Screen wide, then commit', 'Starting wide makes teams compare technologies before they fall for one, and it finds the technology with a market faster than starting from a single patent.')}
    <div class="two">
      <div class="prose">
        <p>The unit of work is a one-page market read on each technology, written to the same template every time. Teams and BMTT review the slate together and narrow it to a shortlist, then to one, against the rubric receiving studios use. Across a cohort, many teams screen in parallel, and a technology one team passes on can become another team&#8217;s venture.</p>
        <p>The funnel also runs the other way. Teams start from problems they see in clinical settings, check those needs against available university IP, and de-risk a solution through analysis and customer discovery.</p>
      </div>
      <div class="memo">
        <h3>Inside a market one-pager</h3>
        <dl>
          <dt>Problem</dt><dd>The clinical or commercial pain the technology could address</dd>
          <dt>Who pays</dt><dd>Buyer, user, and reimbursement path</dd>
          <dt>Market size</dt><dd>Addressable market and the first segment</dd>
          <dt>Landscape</dt><dd>Competitors, alternatives, and the IP position</dd>
          <dt>Build path</dt><dd>What it takes to reach a first product</dd>
          <dt>Red flags</dt><dd>Regulatory, technical, or market risks</dd>
        </dl>
        <div class="verdicts" role="list" aria-label="Each one-pager ends in one of three calls"><span role="listitem" class="go">Go</span><span role="listitem">Park</span><span role="listitem">Revisit</span></div>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="gates">
  <div class="wrap">
    {sec_head('Gate reviews', 'A team moves forward only by clearing a short, scheduled review against a written checklist. Training comes before each gate, so teams know what the review will ask.')}
    <div class="two">
      <ul class="ticks" style="margin-top:0">
        <li><strong>Problem validated</strong><span>Backed by customer and clinical evidence.</span></li>
        <li><strong>IP path clear</strong><span>A defined path to license university IP or file new IP, under each university&#8217;s policy.</span></li>
      </ul>
      <ul class="ticks" style="margin-top:0">
        <li><strong>A buyer identified</strong><span>Someone who pays, and a route to reach them.</span></li>
        <li><strong>Partner criteria met</strong><span>Checklists mirror what receiving studios and investors require, so a pass reflects what the next party expects to see.</span></li>
      </ul>
    </div>
    <p class="note">A team that misses a gate reworks the specific gap the review names before moving on.</p>
  </div>
</section>

<section class="sec mist" id="routes">
  <div class="wrap">
    {sec_head('Where each venture goes', 'Every student is encouraged to found. For ventures BMTT co-develops and invests in, contributors may stay on as co-founders or advisors, with their contributions credited.')}
    <div class="routes" style="--n:4">{routes}</div>
    <p class="note">Early on, we hand heavily regulated ventures to better-capitalized studios and build less-regulated ventures in-house. That keeps our costs low and our equity in each.</p>
  </div>
</section>

<section class="sec" id="studio-model">
  <div class="wrap">
    {sec_head('Why a venture studio', 'Studio-built companies have outperformed the traditional path on returns, multiples, and speed, which lets a studio earn meaningful equity while founders and investors still come out ahead.')}
    <dl class="bench">
      <div><dt>Average IRR</dt><dd class="big">60%</dd><dd class="vs">vs. 21% on the traditional path</dd></div>
      <div><dt>Value to paid-in capital</dt><dd class="big">5.8x</dd><dd class="vs">vs. 1.6x on the traditional path</dd></div>
      <div><dt>Months from founding to seed</dt><dd class="big">10.7</dd><dd class="vs">vs. 36 on the traditional path</dd></div>
    </dl>
    <p class="small bench-src">Industry benchmarks from the Startup Studio Manifesto (F.A. Mohammadi). They describe the studio model and are not projections for BMTT.</p>
  </div>
</section>

<section class="sec mist" id="feeding">
  <div class="wrap">
    {sec_head('A pipeline for the studio industry', 'Venture studios are one of the fastest-growing models in venture, and the supply of validated early-stage foundations has not kept up. BMTT builds companies in-house and also supplies foundations to other studios.')}
    <div class="two">
      <ul class="ticks" style="margin-top:0">
        <li><strong>The gap</strong><span>Studios are multiplying, while the supply of validated early-stage foundations has stayed thin.</span></li>
        <li><strong>The cost</strong><span>Studios pay entrepreneurs-in-residence large salaries to source a handful of startups.</span></li>
      </ul>
      <ul class="ticks" style="margin-top:0">
        <li><strong>Our approach</strong><span>Trained student teams source and de-risk many opportunities at low cost, to each studio&#8217;s stated criteria.</span></li>
        <li><strong>Where it came from</strong><span>More than one hundred conversations with venture studios about how they source and what they need to see.</span></li>
      </ul>
    </div>
  </div>
</section>

<section class="sec" id="faq">
  <div class="wrap">
    {sec_head('Frequently asked questions')}
    <div class="faq">{faq}</div>
  </div>
</section>

{CTA}'''

page('how-it-works.html', 'How it works',
     'How BMTT works: students start in the clinic and in the university portfolio, and what they find becomes ventures through a self-paced program, a hands-on studio, gate reviews, and four ways out.',
     model, '\n' + FAQ_LD)

# ---------------------------------------------------------------- UNIVERSITIES
YEARS = [
 ('y1', 'Year one', ['A kickoff with your tech-transfer office to set scope and priorities',
   'Workshops for students on venture building, IP, and clinical needs finding',
   'First IP diligence cohort works through your available technologies, with a market read on each',
   'Students placed with clinicians to identify and document unmet needs']),
 ('y2', 'Year two', ['First IP cohort completes strategic plans for moving its technologies forward as a second cohort begins',
   'Clinical teams from year one move into discovery, prototypes, and gate reviews',
   'Year-one clinical findings shared with faculty to spark need-informed research',
   'Acceleration capital for teams that clear their gates']),
 ('y3', 'Year three', ['Second IP cohort completes its strategic plans',
   'Clinical ventures that clear their gates raise, co-found, or hand off to a partner studio',
   'Potential investment in the strongest ventures at the end of each cohort',
   'An outcomes review with your leadership, and the option to renew']),
]
years = ''.join(f'<div><h3 class="{c}">{t}</h3><ul class="bul">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul></div>' for c, t, xs in YEARS)
CRIT = [
 ('A portfolio worth working', 'Available technologies in health, medical devices, or life sciences, and a tech-transfer office with time to engage.', 'You might be surprised by what IP can be reconfigured for healthcare. Let us take a look.'),
 ('A champion on campus', 'A dean, chair, or faculty lead who will open doors to students and departments.', ''),
 ('Students who want to build', 'Engineering, business, health, and design students, undergraduate and graduate.', ''),
 ('Clinical access', 'A health system or clinics where students can shadow. A strong plus, not a requirement.', ''),
 ('Openness to the model', 'Willingness to let student teams work on university IP under your existing policies.', ''),
]
crit = ''.join(f'<div><h3>{t}</h3><p>{d}</p>' + (f'<p class="aside">{a}</p>' if a else '') + '</div>' for t, d, a in CRIT)
PROC = [
 ('Expression of interest', 'A short form: your office, your champion, your clinical partners.'),
 ('Intro call', 'Thirty minutes with Parker on your portfolio and programs.'),
 ('Portfolio review', 'We review a sample of your available technologies and share what we find. No cost.'),
 ('Letter of intent', 'Non-binding. It names a point person and the scope, and keeps IP under your policies.'),
]
proc = ''.join(f'<li{" class=\"end\"" if i == 3 else ""}><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(PROC))
EOI = 'partner-interest.html?type=university'

universities = f'''<section class="dark uni-hero">
  <div class="wrap">
    <div class="split">
      <h1>We are selecting partner universities for 2027 to 2030.</h1>
      <div>
        <p class="lead">A three-year cycle begins in June 2027. We take on six universities per cycle, so each campus gets a program built around its own portfolio, students, and clinical partners.</p>
        <div class="btns">
          <a class="btn btn-white" href="{EOI}">Submit an expression of interest</a>
          <a class="btn btn-line-white" href="{BOOK}" target="_blank" rel="noopener">Book 30 minutes with Parker</a>
        </div>
      </div>
    </div>
    <div class="tlw">
      <div class="rail" aria-hidden="true"></div>
      <ol class="tl" aria-label="Selection timeline">
        <li class="now"><p class="when">Open now</p><p class="what">Expressions of interest</p></li>
        <li><p class="when">January to March 2027</p><p class="what">Portfolio reviews and campus conversations</p></li>
        <li><p class="when">April 2027</p><p class="what">Partners selected</p></li>
        <li><p class="when">June 2027</p><p class="what">Cycle begins on campus</p></li>
      </ol>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {sec_head('What a partnership includes')}
    <div class="yrs">{years}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><h2>What we look for</h2><p class="crit-note">We don&#8217;t expect a partner to meet every criterion. These are what make a campus more competitive.</p></div>
    <div class="crit">{crit}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    {sec_head('How selection works')}
    <ol class="seq">{proc}</ol>
    <div class="btns" style="margin-top:28px">
      <a class="btn btn-ink" href="{EOI}">Submit an expression of interest</a>
      <a class="btn btn-line" href="{BOOK}" target="_blank" rel="noopener">Book 30 minutes with Parker</a>
    </div>
  </div>
</section>

<section class="sec mist">
  <div class="wrap">
    {sec_head('For your tech-transfer office', 'Student teams carry your technologies toward their original goal or into markets no one has looked at, and the clinical needs our students surface get checked against your portfolio. The companies and the credit stay with your community.')}
    {{EXCHANGE_TTO}}
  </div>
</section>'''

# ---------------------------------------------------------------- PARTNERS
def exchange(give, get):
    g = ''.join(f'<li>{x}</li>' for x in give)
    r = ''.join(f'<li>{x}</li>' for x in get)
    return f'<div class="exchange"><div><h3>You provide</h3><ul>{g}</ul></div><div><h3>You receive</h3><ul>{r}</ul></div></div>'

universities = universities.replace('{EXCHANGE_TTO}', exchange(
    ['A non-confidential list of available technologies', 'A point of contact in your office', 'Openness to student-led licensing conversations'],
    ['A sweep of your portfolio, with a market read on the technologies that show promise', 'Trained student teams working your portfolio', 'IP programming for students long before any agreement is negotiated', 'Spinouts and outcomes you can report']))

page('universities.html', 'Partner universities, 2027 to 2030',
     'BMTT is selecting partner universities for a three-year cycle beginning June 2027. What a partnership includes, what we look for, and how selection works.',
     universities)

PARTNERS = [
 ('departments', 'Departments and faculty', 'A venture curriculum that fits how your department already teaches, with BMTT carrying the delivery. Faculty keep their role, and student ideas, including capstone and senior design work, keep moving past graduation.',
  'Book a free workshop', 'department',
  ['A faculty champion', 'Access to interested students', 'A semester window for a cohort or course'],
  ['Well-defined clinical gaps, documented by students, to inform your faculty&#8217;s research', 'A free mission-plan workshop or virtual guest lecture', 'An extracurricular cohort, a full course, or modules for an existing syllabus', 'Participation, milestone, and outcome data for your reporting', 'Ventures, patents, publications, and awards your department can point to', 'A route for capstone and senior design projects to continue as ventures']),
 ('clinical', 'Clinical partners', 'Your clinicians know the problems that cost time, money, and outcomes. Trained student teams turn the ones you prioritize into scoped problems, analyses, and early prototypes, and you see the results as the work develops.',
  'Propose a needs pilot', 'clinical',
  ['A named champion (students follow your shadowing, privacy, and confidentiality requirements)', 'A short list of unmet needs each cycle', 'A set number of shadowing slots per semester'],
  ['Needs assessments written up for your innovation or quality office', 'Market, competitor, and IP landscape reports on the needs you prioritize', 'Lean prototypes and proofs of concept on selected needs', 'Opportunities to pilot solutions to your own problems', 'Advisory roles for clinicians who contribute, and inventorship where contributions qualify']),
 ('studios', 'Venture studios and investors', 'Validated, de-risked foundations built to your own criteria, in exchange for an equity position. You see vetted deal flow without paying to source and de-risk it.',
  'Share your criteria', 'studio',
  ['The criteria a foundation must meet for you to take a serious look', 'A point of contact for reviewing foundations', 'Indicative equity terms for handed-off ventures'],
  ['A foundation package: validated problem and evidence, IP position, team, de-risking completed, and proposed equity', 'Gate reviews written to mirror your checklist', 'Heavily regulated opportunities de-risked before they reach you', 'Co-investment opportunities alongside BMTT-built companies']),
]
partner_secs = ''.join(f'''<section class="partner" id="{a}">
    <div class="side"><h2>{t}</h2><p>{d}</p><a class="btn btn-ink" href="partner-interest.html?type={ty}">{b}</a></div>
    {exchange(g, r)}
  </section>''' for a, t, d, b, ty, g, r in PARTNERS)

partners = f'''{head('Partner with BMTT.', 'Most partnerships start with one concrete, low-lift step and grow from there. Universities and tech-transfer offices apply through our partner selection.', f'<nav class="jump" aria-label="Partner types" style="margin-top:28px"><a href="universities.html">For universities</a><a href="#departments">Departments and faculty</a><a href="#clinical">Clinical partners</a><a href="#studios">Venture studios</a><a href="students.html">Students</a></nav>')}

<section class="sec">
  <div class="wrap">
    <div class="callout" style="margin-bottom:56px">
      <p><b>Universities and tech-transfer offices</b>We are selecting partner universities for a three-year cycle beginning June 2027.</p>
      <a class="btn btn-white" href="universities.html">See partner selection</a>
    </div>
    {partner_secs}
  </div>
</section>

{CTA}'''

page('partners.html', 'Partners',
     'How departments, clinical partners, venture studios, and universities work with BMTT, and what each receives.',
     partners)

# ---------------------------------------------------------------- STUDENTS
STUD_FAQ_Q = ['When should students get involved?', 'Do students have to co-found a company with BMTT?', 'Who owns the IP?', 'Why focus on students?']
stud_faq = ''.join(f'<details><summary>{q}</summary><div class="a">{"".join(f"<p>{p}</p>" for p in a)}</div></details>' for q, a in FAQ if q in STUD_FAQ_Q)

GAINS = [
 ('Inventorship and authorship', 'On patents and publications where your contributions qualify. BMTT may fund patent filings it decides to pursue.'),
 ('Clinical exposure', 'Shadowing and a pipeline into medical settings.'),
 ('Customer discovery', 'Interviews with clinicians, patients, and buyers, and early product-market fit work.'),
 ('Market strategy', 'Market analysis and entry planning on a live venture.'),
 ('Venture fundamentals', 'How studios, investors, and startups operate, with connections to each.'),
 ('A portfolio of work', 'Evidence that strengthens medical school, graduate school, and industry applications.'),
 ('Co-founder potential', 'Contributors to a venture BMTT pursues may be invited to join as co-founders.'),
 ('Internship credit', 'Where your program allows it.'),
]
gains = ''.join(f'<li><strong>{t}</strong><span>{d}</span></li>' for t, d in GAINS)
TRACK = [
 ('Source clinical needs', 'Shadowing and outreach with clinicians surface problems that rarely reach a lab.'),
 ('Scope the problem', 'Who is affected, how often, what it costs, and what success looks like.'),
 ('Analyze the market', 'Market sizing, competitors, reimbursement path, and a check against available university IP.'),
 ('Run customer discovery', 'Interviews with clinicians, patients, and buyers confirm the problem and test early concepts.'),
 ('Build a lean prototype', 'The smallest prototype or MVP that tests the riskiest assumption, put in front of users fast.'),
 ('Validate for scale', 'Growth potential, risk, and engineering viability, leading to a partner, a studio, or a company.'),
]
track = ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in TRACK)
SROUTES = [
 ('If you want to keep building', 'Co-found with us', 'If invited, join the company as a founder, with BMTT as institutional co-founder.'),
 ('If your time is limited', 'Stay on as an advisor', 'Keep a hand in the venture you helped shape while you focus on school, training, or a new role.'),
 ('If you are moving on', 'Hand it forward', 'BMTT builds the venture in-house or with a partner. Your contributions stay credited.'),
 ('If BMTT passes', 'Build it yourself', 'We can guide you through the translational process so you can develop the company on your own.'),
]
sroutes = ''.join(f'<div class="route"><p class="when">{w}</p><h3>{t}</h3><p>{d}</p></div>' for w, t, d in SROUTES)
BG = [
 ('Engineering', ['CAD and prototyping', 'Patents and regulatory', 'Startup and business development', 'Employment opportunities']),
 ('Business and finance', ['Due diligence and financial modeling', 'Fundraising and pitching', 'Founder opportunities', 'Venture capital connections']),
 ('Pre-health', ['Shadowing and clinical access', 'Medical and translational science', 'Patent and publication opportunities']),
 ('Marketing and design', ['Market analysis', 'Customer discovery', 'Market entry strategy', 'Employment opportunities']),
]
bg = ''.join(f'<div><h3>{t}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul></div>' for t, xs in BG)

students = f'''{head('Learn translation by building a company.', 'BMTT teaches students to spot unmet clinical needs, shape one into a well-scoped problem, test a lean prototype, and build a company around it, with university technology and a venture studio behind you. Free and open to undergraduate and graduate students in every year and major.', '<div class="btns"><a class="btn btn-ink" href="get-involved.html">Get engaged</a><a class="textlink" href="#pipeline">See the pipeline</a></div>')}

<section class="sec" id="early">
  <div class="wrap">
    {sec_head('We start before the idea', 'Most students meet entrepreneurship late, once a project is already tied to a course and a grade. We give students translational experience before an idea is locked in.')}
    <ol class="trio">
      <li><h3>Identify</h3><p>Learn to spot unmet needs in clinical settings and in university portfolios, and to tell a real problem from an interesting one.</p></li>
      <li><h3>Scope</h3><p>Turn a need into a problem statement that a team, a clinician, and an investor can all evaluate.</p></li>
      <li><h3>Build</h3><p>Build a company around it with customer interviews, university IP, and reviews from people who fund and build companies.</p></li>
    </ol>
  </div>
</section>

<section class="sec mist" id="pipeline">
  <div class="wrap">
    {sec_head('From bedside observation to a company plan', 'Six steps, each taught and then practiced on a live need. Teams prototype early and cheaply, and check their needs against available university IP.')}
    <ol class="seq g3" style="--n:3">{track}</ol>
    <div class="examples">
      <p>Needs our student teams have pursued include</p>
      <ul><li>Therapeutic glove for stroke recovery</li><li>Redesigned NICU beds</li><li>At-home allergy reduction kit</li><li>Comfortable POTS screening device</li><li>Hyper-localized drug delivery catheter</li></ul>
    </div>
  </div>
</section>

<section class="sec" id="gains">
  <div class="wrap">
    {sec_head('What you take with you')}
    <ul class="gains">{gains}</ul>
  </div>
</section>

<section class="sec" id="by-background">
  <div class="wrap">
    {sec_head('What you gain, by background', 'Open to every major. Each discipline brings something a venture needs and takes away skills its own career will use.')}
    <div class="bg-grid">{bg}</div>
  </div>
</section>

<section class="sec mist" id="curriculum">
  <div class="wrap">
    {sec_head('What the curriculum covers', 'Every module is practical and ends in work the team applies to its own need or technology.')}
    <ul class="curr"><li>Clinical needs finding and problem scoping</li><li>Reading and vetting a patent</li><li>Customer discovery</li><li>Market research essentials</li><li>Lean prototyping and MVPs</li><li>Intro to CAD and 3D printing</li><li>Intro to web development</li><li>Intellectual property</li><li>Biomedical business models and exits</li><li>Venture firms, studios, incubators, and accelerators</li><li>Financials and key metrics</li><li>Building a pitch</li><li>Professional development</li><li>Guest experts as topics come up</li></ul>
  </div>
</section>

<section class="sec" id="involvement">
  <div class="wrap">
    {sec_head('Where you go from here', 'When BMTT co-develops a venture and invests in its IP, BMTT holds first rights to it, and roles for the students who built it are agreed case by case. When BMTT passes, we can help you take it forward yourself.')}
    <div class="routes" style="--n:4">{sroutes}</div>
  </div>
</section>

<section class="sec mist" id="join">
  <div class="wrap">
    {sec_head('How to join', 'Cohorts are free and open to undergraduate and graduate students in every year and major. Come with a team or on your own, and we will help you find teammates. If your university is not a partner yet, reach out anyway.')}
    <ul class="trio">
      <li><h3>A team, or a wish to join one</h3><p>Bring teammates, or come alone and we will help you find a team.</p></li>
      <li><h3>Steady weekly time</h3><p>Consistent hours through the cohort. The program is self-paced, with reviews at each gate.</p></li>
      <li><h3>Curiosity about a real problem</h3><p>You do not need an idea to start. Finding one is part of the program.</p></li>
    </ul>
    <div class="btns" style="margin-top:32px"><a class="btn btn-ink" href="get-involved.html">Get engaged</a></div>
  </div>
</section>

<section class="sec" id="student-faq">
  <div class="wrap">
    {sec_head('Student questions')}
    <div class="faq">{stud_faq}</div>
  </div>
</section>

<section class="dark cta">
  <div class="wrap grid">
    <div>
      <h2>Ready to build something?</h2>
      <p>Tell us a little about yourself and your university, and we will point you to the next opportunity.</p>
    </div>
    <div class="btns">
      <a class="btn btn-white" href="get-involved.html">Get engaged</a>
      <a class="btn btn-line-white" href="how-it-works.html">How BMTT works</a>
    </div>
  </div>
</section>'''

page('students.html', 'Students',
     'Learn translation by doing: find clinical needs, scope a problem, test a lean prototype, and build a company around it with BMTT. Free for undergraduate and graduate students.',
     students)

PEOPLE = [
 ('JC', 'i', 'Jake Crandall', 'Director of Beating Down Doors',
  'U.S. Army veteran with eight years of service and a career defined by showing up for others. Jake is founder and CEO of Blackhawk Services, a Service-Disabled Veteran-Owned small business providing heavy equipment hauling across the contiguous 48 states, and the former owner and COO of TF Property Solutions, a nationwide staffing firm for distribution and manufacturing. He backed BMTT because of what he saw firsthand, and he brings the relentless, mission-first energy that opens doors others do not know exist.',
  'https://www.linkedin.com/in/thejakecrandall/'),
]
people = ''.join(f'''<article class="person"><div class="av" aria-hidden="true">{ini}</div><div><h3>{n}</h3><p class="role">{r}</p><p>{b}</p><div class="links"><a href="{li}" target="_blank" rel="noopener">LinkedIn</a></div></div></article>''' for ini, c, n, r, b, li in PEOPLE)


# ---------------------------------------------------------------- TEAM
team = f'''{head('Built by people with rich translational history.', 'BMTT is led by a biomedical engineer and venture investor who has licensed university technology, built companies around it, and trained students to do the same.', cls=' compact')}

<section class="sec">
  <div class="wrap">
    <article class="lead-card" style="border-top:2px solid var(--ink);padding-top:40px">
      <picture class="headshot"><source srcset="parker-brewster.webp" type="image/webp"><img src="parker-brewster.png" alt="Parker Brewster" width="480" height="480" loading="eager" decoding="async"></picture>
      <div>
        <h2>Parker Brewster, PhD</h2>
        <p class="role">Founder and CEO</p>
        <div class="prose">
          <p>Parker Brewster is a biomedical engineer and entrepreneur who has spent his career moving technology out of labs and into companies. His first venture, built in high school around a patented alternative to angioplasty, carried him through accelerators in college and into venture capital. He holds three engineering degrees, including a PhD in Biomedical Engineering, with research in drug delivery and surface-eroding implants.</p>
          <p>He has personally licensed university technology and built startups around it, raised more than $6 million in non-dilutive capital including an NIH STTR, and helped founders raise over $20 million. Across more than seven years in venture he has worked with six-plus venture capital firms, led technical due diligence for one of the world&#8217;s largest angel networks, and completed VC University&#8217;s Life Sciences cohort on full scholarship. He is a former NIH fellow at the National Center for Advancing Translational Sciences, where he led research on AI in healthcare.</p>
          <p>He serves as Head of Programs at <a href="https://xfoundry.org" target="_blank" rel="noopener">xFoundry</a> and as faculty at the University of Maryland&#8217;s Clark School of Engineering. He has designed and taught undergraduate and MBA courses on technology commercialization, mentored more than 20 startups, and sits on the boards of four companies.</p>
        </div>
        <ul class="creds">
          <li>PhD, Biomedical Engineering</li><li>Former NIH NCATS fellow</li><li>Founder, Interval Therapeutics</li><li>Founder, Innovative Heart Technologies</li><li>20+ startups mentored</li>
        </ul>
        <div class="links"><a href="https://www.linkedin.com/in/parker-brewster/" target="_blank" rel="noopener">LinkedIn</a><a href="mailto:{EMAIL}">Email</a><a href="{BOOK}" target="_blank" rel="noopener">Book 30 minutes</a></div>
      </div>
    </article>
    <div class="people">{people}</div>
    <aside class="book">
      <div>
        <h3>From Shelf to Startup</h3>
        <p>Parker&#8217;s playbook for building ideas that don&#8217;t collect dust, adopted at several universities.</p>
      </div>
      <a class="btn btn-line" href="https://www.amazon.com/Shelf-Startup-playbook-transforming-thriving/dp/B0FVNTYSDN" target="_blank" rel="noopener">See it on Amazon</a>
    </aside>
  </div>
</section>

<section class="dark cta">
  <div class="wrap grid">
    <div>
      <h2>Help build BMTT.</h2>
      <p>We have a rotating advisory board and are adding advisors, venture partners, and program and operations managers.</p>
    </div>
    <div class="btns">
      <a class="btn btn-white" href="join.html">Express interest</a>
      <a class="btn btn-line-white" href="contact.html">Contact us</a>
    </div>
  </div>
</section>'''

page('team.html', 'Team',
     'Meet the people behind Biomedical Think-Tank, and how to join the team.', team)

# ---------------------------------------------------------------- CONTACT
CONTACTS = [
 ('University or tech-transfer office', 'Apply for partner selection for the 2027 to 2030 cycle, or ask about a portfolio review.', 'Expression of interest', 'partner-interest.html?type=university'),
 ('Department or faculty member', 'Bring a workshop, a cohort, or course modules to your students.', 'Partner interest form', 'partner-interest.html?type=department'),
 ('Clinical or healthcare organization', 'Share the needs you want worked and the support you can offer.', 'Partner interest form', 'partner-interest.html?type=clinical'),
 ('Venture studio or investor', 'Tell us what a foundation needs to show for you to take a serious look.', 'Partner interest form', 'partner-interest.html?type=studio'),
 ('Student', 'Undergraduate or graduate, any year or major. Tell us about yourself and your university.', 'Student interest form', 'get-involved.html'),
 ('Joining the team', 'Advisors, venture partners, and program and operations roles.', 'Team interest form', 'join.html'),
]
cards = ''.join(f'<li><h3>{h}</h3><p>{p}</p><a class="btn btn-line" href="{u}">{b}</a></li>' for h, p, b, u in CONTACTS)

contact = f'''{head('Start with a conversation.', 'Pick the option closest to you. Each opens a short form, and we follow up by email. You can also book 30 minutes with Parker directly.', f'<div class="btns"><a class="btn btn-ink" href="{BOOK}" target="_blank" rel="noopener">Book 30 minutes with Parker</a></div>')}
<section class="sec">
  <div class="wrap">
    <ul class="contact-list">{cards}</ul>
  </div>
</section>
<section class="sec mist">
  <div class="wrap">
    {sec_head('Reach us directly')}
    <div class="direct">
      <div><p class="k">Email</p><a href="mailto:{EMAIL}">{EMAIL}</a></div>
      <div><p class="k">Calendar</p><a href="{BOOK}" target="_blank" rel="noopener">Book 30 minutes with Parker</a></div>
      <div><p class="k">Parker on LinkedIn</p><a href="https://www.linkedin.com/in/parker-brewster/" target="_blank" rel="noopener">Parker Brewster</a></div>
      <div><p class="k">Company on LinkedIn</p><a href="https://www.linkedin.com/company/biomedical-think-tank/" target="_blank" rel="noopener">Biomedical Think-Tank</a></div>
    </div>
  </div>
</section>'''

page('contact.html', 'Contact',
     'Contact Biomedical Think-Tank about partner university selection, student cohorts, clinical needs pilots, or studio partnerships.', contact)

# ---------------------------------------------------------------- FORMS (Forminit: one backend form, tagged by fi-text-form)
FORMINIT_ID = '3xdmg07hley'
def hidden(form_label):
    return f'''<input type="hidden" name="fi-text-form" value="{form_label}">
      <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">'''

def field(label, name, kind='text', req=False, hint='', full=False, **kw):
    star = ' <span class="req" aria-hidden="true">*</span>' if req else ''
    r = ' required' if req else ''
    fid = 'f-' + re.sub(r'^fi-[a-z]+-|\[\]$', '', name).lower().replace('_', '-')
    cls = ' full' if full else ''
    h = f'<span class="hint" id="{fid}-hint">{hint}</span>' if hint else ''
    desc = f' aria-describedby="{fid}-hint"' if hint else ''
    if kind == 'textarea':
        ctl = f'<textarea id="{fid}" name="{name}" rows="5"{r}{desc}></textarea>'
    elif kind == 'select':
        opts = ''.join(f'<option>{o}</option>' for o in kw['options'])
        ctl = f'<select id="{fid}" name="{name}"{r}{desc}><option value="" selected disabled>Choose one</option>{opts}</select>'
    elif kind == 'file':
        ctl = f'<input id="{fid}" type="file" name="{name}" accept=".pdf,.doc,.docx"{r}{desc} data-maxmb="5">'
    else:
        ac = f' autocomplete="{kw["auto"]}"' if 'auto' in kw else ''
        ctl = f'<input id="{fid}" type="{kind}" name="{name}"{ac}{r}{desc}>'
    return f'<div class="fld{cls}"><label for="{fid}">{label}{star}</label>{ctl}{h}</div>'

def checks(legend, name, options, kind='checkbox', req=False, full=True, extra=''):
    star = ' <span class="req" aria-hidden="true">*</span>' if req else ''
    items = ''.join(f'<label class="opt"><input type="{kind}" name="{name}" value="{o}"{" required" if (req and kind=="radio") else ""}><span>{o}</span></label>' for o in options)
    return f'<fieldset class="fld{" full" if full else ""}"{extra}><legend>{legend}{star}</legend><div class="opts">{items}</div></fieldset>'

def form_page(fname, title, desc, h1, lead, side, form_body, form_label, multipart=False):
    enc = ' enctype="multipart/form-data"' if multipart else ''
    body = head(h1, lead) + f'''
<section class="sec">
  <div class="wrap form-grid">
    <form class="bmtt-form" action="https://forminit.com/f/{FORMINIT_ID}" method="POST"{enc} data-form data-forminit="{FORMINIT_ID}" data-next="{DOMAIN}/thanks.html" data-email="{EMAIL}">
      {hidden(form_label)}
      <div class="fields">{form_body}</div>
      <p class="form-note">Fields marked <span class="req">*</span> are required. We use what you send to follow up with you.</p>
      <div class="btns"><button class="btn btn-ink" type="submit">Send</button></div>
      <p class="form-error" role="alert" hidden></p>
    </form>
    <aside class="form-side">{side}</aside>
  </div>
</section>
<script src="https://forminit.com/sdk/v1/forminit.js" defer></script>'''
    page(fname, title, desc, body)

STUDENT_LEVELS = ['Undergraduate', 'Master&#8217;s student', 'PhD student', 'Professional school (MD, DO, PharmD, or similar)', 'Postdoc', 'Other']
student_body = ''.join([
  field('Full name', 'fi-sender-fullName', req=True, auto='name'),
  field('Email', 'fi-sender-email', 'email', req=True, auto='email'),
  field('University', 'fi-text-university', req=True, auto='organization'),
  field('Level', 'fi-select-level', 'select', req=True, options=STUDENT_LEVELS),
  field('Major or program', 'fi-text-program', req=True),
  field('Expected graduation', 'fi-text-graduation', hint='Month and year is fine.'),
  checks('What interests you?', 'fi-checkbox-interests[]', ['Finding clinical needs', 'Working with university IP', 'Prototyping and engineering', 'Market and business work', 'Clinical shadowing', 'Founding a company', 'Not sure yet']),
  checks('Do you have a team?', 'fi-radio-team', ['Yes, I have a team', 'I am looking for one', 'Not sure yet'], kind='radio'),
  field('Anything you are already working on?', 'fi-text-project', 'textarea', hint='An idea, a need you have seen, a capstone project. Optional.', full=True),
  field('How did you hear about BMTT?', 'fi-text-source', full=True),
  field('Resume (optional)', 'fi-file-resume', 'file', hint='PDF or Word, up to 5 MB.', full=True),
])
form_page('get-involved.html', 'Get engaged',
  'Student interest form for Biomedical Think-Tank. Undergraduate and graduate students in every year and major.',
  'Get engaged.',
  'Tell us a little about yourself. We will follow up about upcoming cohorts and other ways to take part. Open to undergraduate and graduate students in every year and major.',
  '<h3>What happens next</h3><ul class="ticks"><li><strong>We review every submission</strong><span>and follow up by email.</span></li><li><strong>We look for a fit</strong><span>a cohort, a team, or a way to start at your university.</span></li><li><strong>No partner school yet?</strong><span>Send it anyway. It helps us decide where to go next.</span></li></ul><p class="small" style="margin-top:20px">Want the full picture first? <a href="students.html">See the student experience</a>.</p>',
  student_body, 'Student interest', multipart=True)

PARTNER_TYPES = [('university', 'University or tech-transfer office'), ('department', 'Department or faculty'), ('clinical', 'Clinical or healthcare organization'), ('studio', 'Venture studio or investor'), ('industry', 'Industry or corporate'), ('other', 'Other')]
PARTNER_INTERESTS = {
  'university': ['Partner university selection, 2027 to 2030', 'A portfolio review', 'A student cohort on campus', 'IP programming for students', 'Spinout support', 'Something else'],
  'department': ['A mission-plan workshop or guest lecture', 'An extracurricular cohort', 'A full course', 'Modules for an existing syllabus', 'Continuing capstone and senior design projects'],
  'clinical': ['Needs assessments', 'Market and IP landscape reports', 'Prototypes on selected needs', 'Hosting student shadowing', 'Pilot-site opportunities'],
  'studio': ['Foundation deal flow', 'Sharing our criteria', 'Co-building a venture', 'Mentoring or advising teams'],
  'industry': ['Sponsoring needs or a challenge', 'Mentoring teams', 'Hiring students', 'A broader partnership'],
}
type_opts = ''.join(f'<label class="opt"><input type="radio" name="fi-radio-partner_type" value="{lbl}" data-type="{k}" required><span>{lbl}</span></label>' for k, lbl in PARTNER_TYPES)
interest_sets = ''.join(checks('What interests you?', f'fi-checkbox-interests_{k}[]', v, extra=f' data-for="{k}" hidden') for k, v in PARTNER_INTERESTS.items())
partner_body = (f'<fieldset class="fld full"><legend>I am reaching out as <span class="req" aria-hidden="true">*</span></legend><div class="opts">{type_opts}</div></fieldset>' +
  ''.join([
    field('Full name', 'fi-sender-fullName', req=True, auto='name'),
    field('Title', 'fi-text-title', auto='organization-title'),
    field('Organization', 'fi-text-organization', req=True, auto='organization'),
    field('Email', 'fi-sender-email', 'email', req=True, auto='email'),
    field('Phone (optional)', 'fi-text-phone', 'tel', auto='tel'),
  ]) + interest_sets +
  field('What would you like to explore?', 'fi-text-message', 'textarea', req=True, full=True))
form_page('partner-interest.html', 'Partner interest',
  'Partner interest form for universities, departments, clinical organizations, venture studios, and industry.',
  'Partner with BMTT.',
  'Tell us who you are and what you would like to explore. We will follow up by email.',
  '<h3>Good to know</h3><ul class="ticks"><li><strong>No cost to get started</strong><span>BMTT&#8217;s return comes mainly from equity in the companies it helps build.</span></li><li><strong>Start small</strong><span>Most partnerships begin with one concrete, low-lift step.</span></li><li><strong>Non-confidential first</strong><span>Please do not send confidential information through this form.</span></li></ul><p class="small" style="margin-top:20px">Details by partner type are on the <a href="partners.html">Partners page</a>, and university selection is on the <a href="universities.html">For universities page</a>.</p>',
  partner_body, 'Partner interest')

join_body = ''.join([
  field('Full name', 'fi-sender-fullName', req=True, auto='name'),
  field('Email', 'fi-sender-email', 'email', req=True, auto='email'),
  field('LinkedIn or website', 'fi-text-linkedin', auto='url'),
  field('Location', 'fi-text-based_in', auto='address-level2'),
  checks('Which roles interest you?', 'fi-checkbox-roles[]', ['Advisory board', 'Venture partner', 'Program or operations manager', 'Mentor or subject-matter expert', 'Something else']),
  field('Availability', 'fi-select-availability', 'select', options=['A few hours a month', 'A few hours a week', 'Part time', 'Full time']),
  field('Background and what you would bring', 'fi-text-background', 'textarea', req=True, full=True),
  field('Resume or CV', 'fi-file-resume', 'file', hint='PDF or Word, up to 5 MB.', full=True),
])
form_page('join.html', 'Join the team',
  'Express interest in advisory, venture partner, and program roles at Biomedical Think-Tank.',
  'Help build BMTT.',
  'We have a rotating advisory board and are adding advisors, venture partners, and program and operations managers. Tell us about yourself and attach a resume if you have one handy.',
  '<h3>What we look for</h3><ul class="ticks"><li><strong>Healthcare and life sciences depth</strong><span>clinical, regulatory, engineering, or commercial.</span></li><li><strong>Venture experience</strong><span>building, investing in, or advising early companies.</span></li><li><strong>A teaching instinct</strong><span>Much of the work is helping students do it themselves.</span></li></ul>',
  join_body, 'Join the team', multipart=True)


page('thanks.html', 'Thank you', 'Your submission was received.', head('Thanks. We have it.', 'Your submission came through, and Parker reads every one. You will hear back by email from parker@biomedicalthinktank.com, so check your inbox and spam folder. If anything is time-sensitive, write to that address directly.', '<div class="btns"><a class="btn btn-ink" href="index.html">Back to the home page</a><a class="btn btn-line" href="how-it-works.html">How BMTT works</a></div>') + '<div style="height:96px"></div>')

page('404.html', 'Page not found', 'The page you requested could not be found.', head('This page isn&#8217;t on the shelf.', 'The link may be out of date. Start from the home page or see how the studio works.', '<div class="btns"><a class="btn btn-ink" href="index.html">Go to the home page</a><a class="btn btn-line" href="how-it-works.html">See how it works</a></div>') + '<div style="height:96px"></div>')

# ---------------------------------------------------------------- sitemap and robots
pages = ['', 'how-it-works', 'universities', 'partners', 'students', 'team', 'contact', 'get-involved', 'partner-interest', 'join']
with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            ''.join(f'  <url><loc>{DOMAIN}/{p}</loc></url>\n' for p in pages) + '</urlset>\n')
with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
    f.write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
# the old How it works address forwards to the new one
with open(os.path.join(OUT, 'model.html'), 'w') as f:
    f.write('<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><title>How it works | Biomedical Think-Tank</title>'
            f'<link rel="canonical" href="{DOMAIN}/how-it-works"><meta name="robots" content="noindex">'
            '<meta http-equiv="refresh" content="0; url=/how-it-works">'
            '<script>location.replace("/how-it-works"+location.hash)</script></head>'
            '<body><p><a href="/how-it-works">How it works has moved here.</a></p></body></html>\n')
print('built')
