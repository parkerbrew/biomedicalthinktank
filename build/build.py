#!/usr/bin/env python3
"""Builds the static BMTT site into ../site. Shared header/footer live here."""
import os, re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DOMAIN = 'https://biomedicalthinktank.com'
EMAIL = 'parker@biomedicalthinktank.com'

def mailto(subject):
    return f"mailto:{EMAIL}?subject={subject.replace(' ', '%20')}"

NAV = [('model.html', 'How it works'), ('students.html', 'Students'), ('partners.html', 'Partners'), ('team.html', 'Team')]

def header(active):
    items = ''.join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    cta_cur = ' aria-current="page"' if active == 'contact.html' else ''
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Biomedical Think-Tank home">
      <img src="bmtt-logo-240.png" alt="" width="120" height="121">
      <span class="brand-name">Biomedical Think-Tank</span>
    </a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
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
        <h4>Studio</h4>
        <ul>
          <li><a href="model.html">How it works</a></li>
          <li><a href="model.html#faq">FAQ</a></li>
          <li><a href="team.html">Team</a></li>
          <li><a href="join.html">Join the team</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Partners</h4>
        <ul>
          <li><a href="partners.html#tech-transfer">Tech-transfer offices</a></li>
          <li><a href="partners.html#departments">Departments and faculty</a></li>
          <li><a href="partners.html#clinical">Clinical partners</a></li>
          <li><a href="partners.html#studios">Venture studios</a></li>
          <li><a href="students.html">Students</a></li>
        </ul>
      </div>
      <div>
        <h4>Connect</h4>
        <ul>
          <li><a href="mailto:{EMAIL}">Email</a></li>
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
<script src="site.js?v=22" defer></script>'''

def page(fname, title, desc, body, extra_head=''):
    full_title = title if fname == 'index.html' else f'{title} | Biomedical Think-Tank'
    url = DOMAIN + '/' + ('' if fname == 'index.html' else fname)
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
<meta name="theme-color" content="#0B2A31">{'<meta name="robots" content="noindex">' if fname in ('thanks.html','404.html') else ''}
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="icon" type="image/png" sizes="64x64" href="favicon-64.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600&display=swap">
<script>document.documentElement.className+=" js"</script>
<link rel="stylesheet" href="style.css?v=22">{extra_head}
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
    # house style: no em dashes anywhere
    assert '—' not in html and '&mdash;' not in html, f'em dash in {fname}'
    with open(os.path.join(OUT, fname), 'w') as f:
        f.write(html)

# ---------------------------------------------------------------- shared blocks
ROUTES = '''<div class="routes">
  <div class="route">
    <div class="label">When the team is committed to carrying it</div>
    <h3>Co-found with students</h3>
    <p>Students stay on as founders. BMTT joins as institutional co-founder with an equity stake, bringing structured process, continuity, and credibility with investors who hesitate to back student-only teams.</p>
  </div>
  <div class="route">
    <div class="label">When the opportunity is large and the team moves on</div>
    <h3>Build it in-house</h3>
    <p>BMTT takes the venture on directly and develops it with operators from our network. In select cases we build it toward a strategic acquirer from the first day.</p>
  </div>
  <div class="route">
    <div class="label">When it is heavily regulated or needs deeper capital</div>
    <h3>Feed it out</h3>
    <p>We hand the validated foundation to a partner studio or a capable founder, built to that partner&#8217;s own criteria, in exchange for an equity position.</p>
  </div>
</div>'''

CTA = f'''<section class="cta"><div class="cta-inner">
  <div class="wrap">
    <div>
      <h2>Have a portfolio, a program, or a pipeline problem?</h2>
      <p>Tech-transfer offices, departments, clinical partners, and studios can start with one concrete, low-lift step.</p>
    </div>
    <div class="btns">
      <a class="btn btn-light" href="partners.html">See partnership options</a>
      <a class="btn btn-line-light" href="contact.html">Contact us</a>
    </div>
  </div>
</div></section>'''


PATHS_DATA = [
 ('tech-transfer', 'Tech-transfer offices', 'Get more of your portfolio to market', 'Free portfolio sweeps and trained student teams that put your institution&#8217;s existing strengths to work on the technologies you want to move.', ['A free sweep of your portfolio', 'IP programming long before any agreement', 'No cost to get started']),
 ('departments', 'Departments and faculty', 'Research aimed at real needs', 'Students document clinical needs for your faculty to innovate around, and a venture curriculum runs as a cohort, a course, or modules inside your syllabus.', ['A pipeline of clinical needs for faculty', 'Course or syllabus modules', 'Outcome data for your reporting']),
 ('clinical', 'Clinical partners', 'Your priorities, worked by trained teams', 'Student teams that turn your unmet needs into scoped problems, market and IP analyses, and early prototypes, with early visibility into the results.', ['Needs assessments and landscape reports', 'Lean prototypes on selected needs', 'Pilot-site and advisory opportunities']),
 ('studios', 'Venture studios', 'Vetted deal flow', 'Validated, de-risked foundations built to your criteria, so you get deal flow without paying to source and de-risk it.', ['Foundations built to your checklist', 'Early access to matching foundations', 'Equity alignment with BMTT']),
 ('students', 'Students', 'Learn by building a company', 'Learn to find and scope clinical needs, test a lean prototype, and build a company around the strongest idea, with university technology and a venture studio behind you.', ['Free, for all years and majors', 'Undergraduate and graduate students', 'Inventorship and co-founder potential']),
]
ARROW = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PATHS = ('<div class="paths" data-paths><ul class="path-list">' +
  ''.join(f'<li><a href="{"students.html" if a == "students" else "partners.html#" + a}"><span class="t">{t}</span><span class="go">{ARROW}</span><span class="d">{d}</span></a></li>' for a, t, k, d, b in PATHS_DATA) +
  '</ul><div class="preview" aria-live="polite">' +
  ''.join(f'<div><div class="label">{k}</div><h3>{t}</h3><p>{d}</p><ul>' + ''.join(f'<li>{x}</li>' for x in b) + '</ul></div>' for a, t, k, d, b in PATHS_DATA) +
  '</div></div>')

# ---------------------------------------------------------------- HOME
# FIG. 1: the model drawn in the style of a patent figure. Lines draw on once at load.
def _d(n):  # stagger helper for the draw-on sequence
    return f' style="--d:{n:.2f}s"'

FIG1 = f'''<figure class="fig" aria-labelledby="fig1-cap">
  <svg viewBox="0 0 500 566" role="img" aria-labelledby="fig1-t fig1-d">
    <title id="fig1-t">How BMTT works, drawn as a patent figure</title>
    <desc id="fig1-d">An unmet clinical need and a university patent feed a trained student team. The team passes a gate review, and each validated venture goes one of three ways: co-founded with students, built in-house, or fed to a partner studio.</desc>
    <defs>
      <pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6" class="hatch"/></pattern>
      <marker id="arw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1 L9 5 L1 9" class="arw"/></marker>
    </defs>

    <!-- 102 clinical need: a monitor strip -->
    <g class="obj">
      <rect x="40" y="34" width="156" height="96" rx="6" pathLength="1"{_d(0)}/>
      <polyline points="54,92 84,92 94,70 104,112 114,58 124,92 182,92" pathLength="1"{_d(.25)}/>
      <line x1="54" y1="54" x2="96" y2="54" pathLength="1"{_d(.35)}/>
    </g>
    <!-- 104 university patent: a page with a folded corner and a small device figure -->
    <g class="obj">
      <path d="M288 26 H404 L432 54 V138 H288 Z" pathLength="1"{_d(.1)}/>
      <path d="M404 26 V54 H432" pathLength="1"{_d(.3)}/>
      <path d="M404 26 V54 H432 Z" fill="url(#hatch)" class="nostroke"/>
      <circle cx="330" cy="82" r="18" pathLength="1"{_d(.4)}/>
      <line x1="348" y1="82" x2="414" y2="82" pathLength="1"{_d(.5)}/>
      <line x1="304" y1="116" x2="414" y2="116" pathLength="1"{_d(.55)}/>
      <line x1="304" y1="126" x2="388" y2="126" pathLength="1"{_d(.6)}/>
    </g>

    <!-- flow into the team -->
    <path class="flow" d="M118 130 C118 176 200 170 226 206" marker-end="url(#arw)" pathLength="1"{_d(.75)}/>
    <path class="flow" d="M360 138 C360 180 282 172 256 206" marker-end="url(#arw)" pathLength="1"{_d(.8)}/>

    <!-- 110 student team -->
    <g class="obj">
      <rect x="140" y="210" width="200" height="88" rx="44" pathLength="1"{_d(1.0)}/>
      <circle cx="200" cy="242" r="10" pathLength="1"{_d(1.15)}/><path d="M184 278 C184 260 216 260 216 278" pathLength="1"{_d(1.2)}/>
      <circle cx="240" cy="240" r="10" pathLength="1"{_d(1.2)}/><path d="M224 276 C224 258 256 258 256 276" pathLength="1"{_d(1.25)}/>
      <circle cx="280" cy="242" r="10" pathLength="1"{_d(1.25)}/><path d="M264 278 C264 260 296 260 296 278" pathLength="1"{_d(1.3)}/>
    </g>

    <path class="flow" d="M240 298 V330" marker-end="url(#arw)" pathLength="1"{_d(1.4)}/>

    <!-- 120 gate review -->
    <g class="obj">
      <path d="M240 334 L274 368 L240 402 L206 368 Z" pathLength="1"{_d(1.5)}/>
      <path d="M240 334 L274 368 L240 402 L206 368 Z" fill="url(#hatch)" class="nostroke"/>
      <polyline points="226,368 236,378 256,356" class="tick" pathLength="1"{_d(1.7)}/>
    </g>

    <!-- three routes out -->
    <path class="flow" d="M240 402 V420 H96 V456" marker-end="url(#arw)" pathLength="1"{_d(1.85)}/>
    <path class="flow" d="M240 420 V456" marker-end="url(#arw)" pathLength="1"{_d(1.9)}/>
    <path class="flow" d="M240 420 H384 V456" marker-end="url(#arw)" pathLength="1"{_d(1.95)}/>

    <g class="obj">
      <!-- 130 co-founded: two figures side by side -->
      <rect x="40" y="460" width="112" height="70" rx="6" pathLength="1"{_d(2.05)}/>
      <circle cx="82" cy="486" r="8" pathLength="1"{_d(2.15)}/><path d="M70 514 C70 500 94 500 94 514" pathLength="1"{_d(2.2)}/>
      <circle cx="110" cy="486" r="8" pathLength="1"{_d(2.15)}/><path d="M98 514 C98 500 122 500 122 514" pathLength="1"{_d(2.2)}/>
      <!-- 132 built in-house: a small building -->
      <rect x="184" y="460" width="112" height="70" rx="6" pathLength="1"{_d(2.1)}/>
      <path d="M214 516 V490 L240 474 L266 490 V516 Z" pathLength="1"{_d(2.2)}/>
      <rect x="233" y="498" width="14" height="18" pathLength="1"{_d(2.25)}/>
      <!-- 134 fed to a partner studio: an arrow leaving a box -->
      <rect x="328" y="460" width="112" height="70" rx="6" pathLength="1"{_d(2.15)}/>
      <rect x="352" y="482" width="30" height="30" rx="3" pathLength="1"{_d(2.25)}/>
      <path d="M372 497 H416 M406 487 L416 497 L406 507" pathLength="1"{_d(2.3)}/>
    </g>

    <!-- labels sit beside what they name -->
    <g class="labels">
      <text x="40" y="22"><tspan class="n">102</tspan> Clinical need</text>
      <text x="288" y="16"><tspan class="n">104</tspan> University patent</text>
      <text x="352" y="259"><tspan class="n">110</tspan> Student team</text>
      <text x="286" y="373"><tspan class="n">120</tspan> Gate review</text>
      <text x="96" y="552" text-anchor="middle"><tspan class="n">130</tspan> Co-found</text>
      <text x="240" y="552" text-anchor="middle"><tspan class="n">132</tspan> Build in-house</text>
      <text x="384" y="552" text-anchor="middle"><tspan class="n">134</tspan> Partner studio</text>
    </g>
  </svg>
  <figcaption id="fig1-cap"><span class="fig-no">FIG. 1</span> A clinical need or a university patent becomes a student team&#8217;s venture. After a gate review, each venture takes one of three routes.</figcaption>
</figure>'''

TECH = ['Surface-eroding implant', 'Drug-eluting coating', 'Wearable ECG patch', 'Microfluidic assay',
        'Catheter tip sensor', 'Wound-healing hydrogel', 'Neonatal vitals monitor', 'Resorbable bone scaffold',
        'Point-of-care sepsis test', 'Ophthalmic drug insert', 'Smart inhaler module', 'Portable ultrasound array',
        'Glucose-sensing ink', 'Surgical retractor redesign', 'Targeted nanoparticle', 'Fall-risk algorithm',
        'Dialysis access graft', 'Bioabsorbable bone screw', 'Stroke rehab orthosis', 'Antimicrobial suture',
        'Imaging contrast agent', 'Tremor-damping glove', 'Biopsy needle guide', 'Sleep apnea sensor']
SHORT = [2, 5, 8, 13, 16]
PICK = 8
tiles = ''.join(f'<div class="tile"><b>T-{i+1:02d}</b><span>{t}</span></div>' for i, t in enumerate(TECH))
SHELF = f'''<figure class="shelf rise d3" data-shelf data-short="{','.join(map(str, SHORT))}" data-pick="{PICK}" aria-label="Illustration: one student team screens 24 university technologies, writes a market read on each, shortlists five, and builds around its best fit. Many teams screen in parallel.">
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

# audience icons (24px line icons, one per route)
ICON = {
 'tt': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4"/><circle cx="11" cy="12" r="2.5"/><path d="M13.5 12H17M9 17h8"/></svg>',
 'dept': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 9l9-5 9 5-9 5z"/><path d="M7 11.5V16c0 1.5 2.5 3 5 3s5-1.5 5-3v-4.5"/></svg>',
 'clin': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M6 13h3l1.5-3 2 6 1.5-3H18"/></svg>',
 'studio': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="8" width="9" height="9" rx="1.5"/><path d="M12 12.5h8M17 9.5l3 3-3 3"/></svg>',
 'stud': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="8" r="3"/><circle cx="16.5" cy="9" r="2.5"/><path d="M3.5 19c0-3 2.5-5 5.5-5s5.5 2 5.5 5M14.5 14.3c.6-.2 1.3-.3 2-.3 2.5 0 4 1.7 4 4.5"/></svg>',
}
ROUTER = [
    ('partners.html#tech-transfer', 'I work in tech transfer', 'Portfolio sweeps and student teams', 'tt', 'c1'),
    ('partners.html#departments', 'I teach or run a program', 'A venture course, ready to run', 'dept', 'c2'),
    ('partners.html#clinical', 'I work in a hospital or clinic', 'Unmet needs, worked by trained teams', 'clin', 'c3'),
    ('partners.html#studios', 'I run a studio or invest', 'Vetted, de-risked deal flow', 'studio', 'c4'),
    ('students.html', 'I am a student', 'Free, any year or major', 'stud', 'c5'),
]
router = ''.join(f'<li class="{c}"><a href="{h}"><span class="ic">{ICON[i]}</span><span class="tx"><b>{t}</b><small>{d}</small></span><span class="go" aria-hidden="true">{ARROW}</span></a></li>' for h, t, d, i, c in ROUTER)


WAYS_IC = {
 'need': ICON['clin'],
 'team': ICON['stud'],
 'venture': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20V10l8-5 8 5v10z"/><path d="M10 20v-6h4v6"/></svg>',
 'ip': ICON['tt'],
 'fac': ICON['dept'],
 'lab': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3"/><path d="M7.5 15h9"/></svg>',
 'mkt': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c2.5 2.2 3.7 5 3.7 8s-1.2 5.8-3.7 8M12 4C9.5 6.2 8.3 9 8.3 12s1.2 5.8 3.7 8"/></svg>',
}
def chip(k, label):
    return f'<span class="chip"><span class="ci">{WAYS_IC[k]}</span>{label}</span>'
ARR = '<span class="fa" aria-hidden="true">&#8595;</span>'
WAYS = [
 ('w1', 'Starts in the clinic', 'New ventures from unmet clinical needs',
  'Students shadow clinicians and learn to extract unmet clinical needs. The strongest become new ventures, or get checked against the university&#8217;s IP for a technology that already fits.',
  chip('need', 'Clinical need') + ARR + chip('team', 'Student team') + ARR + chip('venture', 'New venture'),
  'Ventures built on demand that already exists'),
 ('w2', 'Connects the two', 'A needs pipeline for your faculty',
  'Students document distinct clinical needs and hand your faculty a pipeline of problems worth solving. Instead of science created for its own sake, then searching for a use, faculty innovate around needs we already know exist.',
  chip('need', 'Clinical needs') + ARR + chip('fac', 'Your faculty') + ARR + chip('lab', 'Research aimed at a need'),
  'Faculty research with a market waiting for it'),
 ('w3', 'Starts in the portfolio', 'Student teams built around your IP',
  'We take university IP directly and mobilize student teams around it. Funneling refines each technology toward its original goal, or carries it into markets its inventors never considered.',
  chip('ip', 'University IP') + ARR + chip('team', 'Student team') + ARR + '<span class="fork">' + chip('venture', 'Original goal') + '<span class="or">or</span>' + chip('mkt', 'New market') + '</span>',
  'Dormant IP licensed and launched'),
]
ways_cards = ''.join(f'''<article class="way {c}">
      <div class="way-k">{k}</div>
      <h3>{t}</h3>
      <div class="flow" aria-hidden="true">{fl}</div>
      <p>{d}</p>
      <p class="way-out"><span>Result</span>{o}</p>
    </article>''' for c, k, t, d, fl, o in WAYS)
THREE_WAYS = f'''<section class="section ways-sec" id="three-ways">
  <div class="wrap">
    <div class="section-head">
      <h2>Three ways we put a university&#8217;s talent to work.</h2>
      <p class="lead">Some ventures start at the bedside. Some start in the patent portfolio. The most interesting connect the two. Every model runs on the students, faculty, and clinicians a university already has.</p>
    </div>
    <div class="spectrum" aria-hidden="true"><span>Clinical need</span><i></i><span>University IP</span></div>
    <div class="ways3">{ways_cards}</div>
  </div>
</section>'''

STEPS = [
    ('Find', 'Students extract unmet needs in clinical settings, or teams take on technologies from the university&#8217;s portfolio.'),
    ('Scope', 'The strongest ideas become problem statements, backed by market analysis and interviews with clinicians and buyers.'),
    ('Build lean', 'Teams test cheap prototypes and MVPs, and clear a gate review before each step forward.'),
    ('Launch', 'Each validated venture is co-founded with students, built in-house, or fed to a partner studio.'),
]
STEP_IC = [
 '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/></svg>',
 '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r="0.8"/></svg>',
 '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3"/><path d="M7.5 15h9"/></svg>',
 '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20V12M12 12L5 5M12 12l7-7M12 12V4"/><circle cx="12" cy="20" r="1.5"/></svg>',
]
steps = ''.join(f'<li><span class="sic">{STEP_IC[n]}</span><h3>{t}</h3><p>{d}</p></li>' for n, (t, d) in enumerate(STEPS))

home = f'''<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1 class="rise">Turning university IP into healthcare companies.</h1>
      <p class="lead rise d1">BMTT is a venture studio that works with universities. We train students to find unmet clinical needs and vet university patents, then build the strongest ideas into companies.</p>
    </div>
    <div class="hero-fig">{SHELF}</div>
    <div class="router rise d2">
      <p class="router-q">Find your starting point</p>
      <ul>{router}</ul>
    </div>
  </div>
</section>

<section class="section band statement-sec">
  <div class="wrap">
    <p class="statement">Universities are full of ideas that could become companies. Most stall in a patent portfolio or leave with a graduating class.</p>
    <div class="pcards">
      <article class="pcard pc-tt">
        <svg class="pviz" viewBox="0 0 320 110" aria-hidden="true">
          {''.join(f'<rect x="{10+i*25}" y="{30 if i%3 else 24}" width="17" height="{56 if i%3 else 62}" rx="2" class="{"lit" if i==7 else "doc"}"/>' for i in range(12))}
          <path d="M4 88 H316" class="shelfline"/>
          <text x="194" y="16" text-anchor="middle" class="hi">Licensed</text>
          <text x="10" y="106">Available technologies on the shelf</text>
        </svg>
        <h2 class="h3">In the tech-transfer office</h2>
        <p>Research universities file hundreds of patents, and only a small share are ever licensed. The technology is rarely the problem. Moving it takes people, time, and a team willing to build.</p>
      </article>
      <article class="pcard pc-st">
        <svg class="pviz" viewBox="0 0 320 110" aria-hidden="true">
          <path d="M20 58 H230" class="tl"/><path d="M230 58 H312" class="tl dash"/>
          <circle cx="20" cy="58" r="6" class="dot"/><circle cx="90" cy="58" r="6" class="dot"/><circle cx="160" cy="58" r="6" class="dot"/><circle cx="230" cy="58" r="8" class="end"/>
          <text x="20" y="88" text-anchor="middle">Need</text><text x="90" y="88" text-anchor="middle">Prototype</text><text x="160" y="88" text-anchor="middle">Pitch</text>
          <text x="230" y="32" text-anchor="middle" class="hi">Semester ends</text>
          <text x="290" y="88" text-anchor="middle">?</text>
        </svg>
        <h2 class="h3">In classrooms, labs, and clinics</h2>
        <p>Students spot real problems and build credible early prototypes every year. When the semester ends or the student graduates, the work usually stops.</p>
      </article>
    </div>
  </div>
</section>

{THREE_WAYS}

<section class="section band">
  <div class="wrap">
    <div class="section-head">
      <h2>How a venture moves through BMTT.</h2>
      <p class="lead">Whichever way a team starts, it moves through the same four steps.</p>
    </div>
    <ol class="steps4">{steps}</ol>
    <p class="more"><a class="textlink" href="model.html">See the full model, gates, and FAQ</a></p>
  </div>
</section>

<section class="section founder-sec">
  <div class="wrap founder">
    <div class="founder-side">
      <picture class="headshot"><source srcset="parker-brewster.webp" type="image/webp"><img src="parker-brewster.png" alt="Parker Brewster" width="480" height="480" loading="lazy" decoding="async"></picture>
      <p class="sig">Parker Brewster, PhD<span>Founder and CEO</span></p>
      <ul class="creds"><li>PhD, Biomedical Engineering</li><li>Former NIH NCATS fellow</li><li>Seven-plus years in venture</li><li>Author, <em>From Shelf to Startup</em></li></ul>
    </div>
    <div class="founder-note">
      <h2>Why I started BMTT.</h2>
      <p>In high school I was aggressively pre-med, shadowing physicians every chance I got. One day a surgeon complained about angioplasty, and I went home and sketched twenty different ways to do it better. That became my first startup, and it taught me I loved translational science more than the practice of medicine. I pushed it through accelerators in college, ended up in venture capital, and stayed in venture through a master&#8217;s and a PhD, working with six different firms.</p>
      <p>When the venture studio model took off, I called studio founders around the world to learn what to build and what to avoid. They kept telling me the same thing: finding good ventures was their bottleneck. They were paying entrepreneurs-in-residence real salaries to source a handful of ideas, while senior design classes were producing potentially life-saving projects every year that went nowhere.</p>
      <blockquote class="pull">Students are always asked whether they want industry or academia. Almost no one asks them about startups.</blockquote>
      <p>Only a small share of students ever see themselves as founders. BMTT is built around that. We push students to found, and we co-found with the ones who do. When others head to medical school, a PhD, or industry, the experience goes with them and their ideas keep moving instead of collecting dust.</p>
      <div class="facts">
        <div class="fact f1"><b>100+</b><span>conversations with venture studios before launch</span></div>
        <div class="fact f2"><b>200+</b><span>students joined the pilot in its first few months</span></div>
      </div>
      <p class="more"><a class="textlink" href="team.html">Meet the team</a></p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>Built to be the partner each side is looking for.</h2>
      <p class="lead">Each partnership starts with something useful at no cost. BMTT&#8217;s return comes mainly from equity in the companies that result.</p>
    </div>
    {PATHS}
  </div>
</section>

{CTA}'''

ORG_LD = '''
<script type="application/ld+json">{"@context":"https://schema.org","@type":"Organization","name":"Biomedical Think-Tank, Inc.","alternateName":"BMTT","url":"https://biomedicalthinktank.com/","logo":"https://biomedicalthinktank.com/BmttLogo.png","email":"parker@biomedicalthinktank.com","founder":{"@type":"Person","name":"Parker Brewster"},"sameAs":["https://www.linkedin.com/company/biomedical-think-tank/"],"description":"A venture studio that partners with universities to turn dormant IP and student talent into de-risked healthcare companies."}</script>'''

page('index.html', 'Biomedical Think-Tank | University venture studio for healthcare',
     'BMTT is a venture studio that works with universities to turn their IP and their students into healthcare companies.',
     home, ORG_LD)

# ---------------------------------------------------------------- MODEL
STAGES = [
    ('Recruit and form', 'Bring in undergraduate and graduate students across all years, along with first-time founders and interested faculty, and form teams of three to five across engineering, business, and health.', 'A committed team', 'BMTT recruiting and the program'),
    ('Learn the fundamentals', 'Early modules teach every team to find and scope a clinical need, and to read and pressure-test a patent on its own. Both are taught skills the team keeps.', 'A shared vocabulary and scoring rubric', 'The program'),
    ('Source the opportunity', 'Teams start from either end. Some take on a slate of technologies from a partner tech-transfer office and write a one-page market read on each. Others source clinical needs through shadowing and outreach and scope each into a problem statement.', 'Market one-pagers or problem statements', 'The team, reviewed by BMTT'),
    ('Build from the problem', 'Teams learn market analysis and segmentation, shape the technology or the need into a solution, and test it with a lean prototype or MVP.', 'A problem brief and a first prototype', 'The team, coached by BMTT'),
    ('Converge', 'Each team commits to the venture it is best positioned to build, weighed against market demand first, then its own skills, goals, timeline, and resources.', 'A go decision with rationale', 'The team, confirmed at a gate'),
    ('De-risk to fundable', 'The venture moves from patent or problem statement to a fundable foundation: IP path, customer evidence, regulatory read, and a build plan.', 'The foundation package', 'The team, with BMTT as institutional co-founder'),
    ('Route to an exit', 'The validated foundation takes one of three routes out, chosen at a gate on its own evidence.', 'A company co-founded with students, an in-house build, or a foundation fed to a partner', 'BMTT and the team'),
]
stages = ''.join(f'''<li class="stage"><div><h3>{t}</h3><div class="meta"><b>Artifact:</b> {a}<br><b>Owner:</b> {o}</div></div><p>{d}</p></li>''' for t, d, a, o in STAGES)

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
  ['Campuses are full of capstone projects, thesis work, clinical observations, and prototypes with no route to market, and traditional tech transfer rarely touches early student work. Students are motivated, cost-efficient, and present in the clinical settings where needs surface. Trained in translation and markets before an idea is locked in, they start the pipeline earlier than any single course or competition can.']),
 ('When should students get involved?',
  ['Any time. We recruit undergraduate and graduate students across all years and majors. Earlier students get more time with the process, and later students bring deeper technical and clinical experience. Either way, they leave with translational experience they can point to in applications and interviews.']),
 ('Do students have to co-found a company with BMTT?',
  ['Founding is encouraged, and contributors have a place. When BMTT co-develops a venture and invests in its IP, BMTT holds first rights to it. Students who helped build it may be invited to stay on as co-founders or advisors, and their contributions are credited. Roles are agreed case by case.',
   'For opportunities BMTT decides not to pursue in-house, we can help students take them forward on their own, including guidance through the translational process.']),
 ('Will investors back a student-founded medtech company?',
  ['Many investors hesitate, and for understandable reasons: first-time, part-time founders carry execution risk. An institutional co-founder addresses that directly. With BMTT alongside the team, an investor is backing seasoned operators, a structured process, and built-in continuity. We structure our stake with future rounds in mind.']),
 ('How does BMTT de-risk a venture before it leaves?',
  ['Through process and through routing. Teams screen a wide slate of technologies or needs, validates the problem with real customer evidence, clarifies the IP path, and clears gate reviews written to the criteria of the studios and investors who receive the work. Then each validated foundation is matched to the route that best fits its risk profile, capital needs, and team.']),
]
faq = ''.join(f'<details><summary>{q}</summary><div class="a">{"".join(f"<p>{p}</p>" for p in a)}</div></details>' for q, a in FAQ)
FAQ_LD = '<script type="application/ld+json">' + __import__('json').dumps({
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', ' '.join(a)).replace('&#8217;', "'")}} for q, a in FAQ]
}) + '</script>'

FIG2 = '''<figure class="fig fig2" aria-labelledby="fig2-cap">
  <svg viewBox="0 0 400 380" role="img" aria-labelledby="fig2-t">
    <title id="fig2-t">One team's screening funnel: twenty-plus options narrow to a shortlist, then to one venture, then a company.</title>
    <defs><marker id="arw2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1 L9 5 L1 9" class="arw"/></marker>
    <pattern id="hatch2" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="5" class="hatch"/></pattern></defs>
    <g class="obj"><rect x="30" y="34" width="22" height="22" rx="3" class="d"/><rect x="62" y="34" width="22" height="22" rx="3" class="d"/><rect x="94" y="34" width="22" height="22" rx="3" class="k"/><rect x="126" y="34" width="22" height="22" rx="3" class="d"/><rect x="158" y="34" width="22" height="22" rx="3" class="d"/><rect x="190" y="34" width="22" height="22" rx="3" class="d"/><rect x="222" y="34" width="22" height="22" rx="3" class="k"/><rect x="254" y="34" width="22" height="22" rx="3" class="d"/><rect x="286" y="34" width="22" height="22" rx="3" class="d"/><rect x="318" y="34" width="22" height="22" rx="3" class="k"/><rect x="30" y="66" width="22" height="22" rx="3" class="d"/><rect x="62" y="66" width="22" height="22" rx="3" class="d"/><rect x="94" y="66" width="22" height="22" rx="3" class="d"/><rect x="126" y="66" width="22" height="22" rx="3" class="k"/><rect x="158" y="66" width="22" height="22" rx="3" class="d"/><rect x="190" y="66" width="22" height="22" rx="3" class="d"/><rect x="222" y="66" width="22" height="22" rx="3" class="d"/><rect x="254" y="66" width="22" height="22" rx="3" class="k"/><rect x="286" y="66" width="22" height="22" rx="3" class="d"/><rect x="318" y="66" width="22" height="22" rx="3" class="d"/></g>
    <path class="flow" d="M30 100 L110 140 M340 100 L262 140"/>
    <g class="obj"><rect x="110" y="150" width="26" height="26" rx="3" class="k"/><rect x="144" y="150" width="26" height="26" rx="3" class="k"/><rect x="178" y="150" width="26" height="26" rx="3" class="pick"/><rect x="212" y="150" width="26" height="26" rx="3" class="k"/><rect x="246" y="150" width="26" height="26" rx="3" class="k"/></g>
    <path class="flow" d="M190 176 V214" marker-end="url(#arw2)"/>
    <g class="obj"><rect x="140" y="220" width="100" height="48" rx="24"/><circle cx="170" cy="240" r="6"/><path d="M160 260 C160 250 180 250 180 260"/><circle cx="190" cy="239" r="6"/><path d="M180 259 C180 249 200 249 200 259"/><circle cx="210" cy="240" r="6"/><path d="M200 260 C200 250 220 250 220 260"/></g>
    <path class="flow" d="M190 268 V298" marker-end="url(#arw2)"/>
    <g class="obj"><path d="M156 362 V324 L190 302 L224 324 V362 Z"/><path d="M156 362 V324 L190 302 L224 324 V362 Z" fill="url(#hatch2)" class="nostroke"/><rect x="181" y="338" width="18" height="24" class="solidbg"/></g>
    <g class="labels">
      <text x="30" y="20"><tspan class="n">200</tspan> 20+ options screened</text>
      <text x="282" y="168"><tspan class="n">210</tspan> Shortlist</text>
      <text x="250" y="249"><tspan class="n">220</tspan> Team commits</text>
      <text x="234" y="345"><tspan class="n">230</tspan> Company</text>
    </g>
  </svg>
  <figcaption id="fig2-cap"><span class="fig-no">FIG. 2</span> One team&#8217;s funnel: a wide slate narrows to a shortlist, then to the venture the team builds.</figcaption>
</figure>'''
model = f'''<section class="page-hero">
  <div class="wrap page-hero-grid">
   <div>
    <h1>From a patent or a clinical need to a fundable company.</h1>
    <p class="lead">BMTT pairs a self-paced program with a hands-on studio. The program teaches student teams, undergraduate and graduate, to find clinical needs and vet university IP. The studio works directly with each team at every gate and stays with the ventures that come out.</p>
    <nav class="jump" aria-label="On this page">
      <a href="#three-ways">Three ways in</a><a href="#layers">Program and studio</a><a href="#stages">The seven stages</a><a href="#screening">Screening</a><a href="#gates">Gate reviews</a><a href="#routes">Where ventures go</a><a href="#studio-model">Why a studio</a><a href="#faq">FAQ</a><a href="students.html">For students</a>
    </nav>
   </div>
   <div class="hero-fig">{FIG1}</div>
  </div>
</section>

{THREE_WAYS}

<section class="section band" id="layers">
  <div class="wrap">
    <div class="section-head">
      <h2>A program that scales, and a studio that stays close.</h2>
      <p class="lead">The program lets a small team reach many student teams at near-zero marginal cost. The studio layer is where BMTT works directly with each venture and earns its equity.</p>
    </div>
    <div class="layers">
      <div class="layer">
        <h3>The self-paced program</h3>
        <p>A self-paced curriculum and workflow that moves a team from recruitment to investment readiness without BMTT in the room.</p>
        <ul class="ticks">
          <li><strong>Teaches by doing</strong><span>Each module ends in a concrete artifact the team produces against its own technology.</span></li>
          <li><strong>Paced by the team</strong><span>Written and recorded content, released on a cadence teams set, with a weekly checkpoint.</span></li>
          <li><strong>A workflow as well as a course</strong><span>It captures the artifact at each step and shows where a team is stuck, so one operator can support many teams.</span></li>
          <li><strong>Renewable</strong><span>Every new campus and cohort runs on the same spine with almost no added overhead.</span></li>
        </ul>
      </div>
      <div class="layer alt">
        <h3>The hands-on studio</h3>
        <p>Proactive engagement at kickoff, after the wide screen, at every gate, and at the hand-off.</p>
        <ul class="ticks">
          <li><strong>The institutional co-founder</strong><span>BMTT joins validated ventures as an experienced co-founder, which lowers the risk investors see in a student team.</span></li>
          <li><strong>Office hours and reviews</strong><span>Working sessions with direct feedback on the team&#8217;s work. Mandatory at gates, available in between.</span></li>
          <li><strong>The expert bench</strong><span>Mentors and subject-matter experts routed to teams at the right stage, contributing under no-strings rules.</span></li>
          <li><strong>Doors and capital</strong><span>Licensing officers, clinicians, partner studios, and investors a student could not reach alone.</span></li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section" id="stages">
  <div class="wrap">
    <div class="section-head">
      <h2>The venture workflow, end to end.</h2>
      <p class="lead">Every team moves through the same seven stages. Each stage produces a clear artifact and has a clear owner.</p>
    </div>
    <ol class="stages">{stages}</ol>
  </div>
</section>

<section class="section band" id="screening">
  <div class="wrap">
    <div class="section-head">
      <h2>Screen wide, then commit.</h2>
      <p class="lead">Starting wide forces teams to compare technologies instead of falling in love with one, and it finds the technology with a market faster than starting from a single patent.</p>
    </div>
    <div class="split" style="grid-template-columns:6fr 6fr">
      <div class="stack">
        <p>The unit of work is a one-page market read on each technology, written to the same template every time. Teams and BMTT review the slate together, narrow it to a shortlist, then to one, against the same rubric the receiving studios use. Across a cohort, many teams screen in parallel, and a technology one team passes on can become another team&#8217;s venture.</p>
        
        {FIG2}
        <p>The funnel runs in both directions. Teams can also start from problems they see in clinical settings, check those needs against available university IP, and de-risk a solution through analysis and customer discovery.</p>
      </div>
      <div class="memo">
        <div class="label">Template</div><h4>Inside a market one-pager</h4>
        <dl>
          <dt>Problem</dt><dd>The clinical or commercial pain the technology could address</dd>
          <dt>Who pays</dt><dd>Buyer, user, and reimbursement path</dd>
          <dt>Market size</dt><dd>Addressable market and the first segment</dd>
          <dt>Landscape</dt><dd>Competitors, alternatives, and the IP position</dd>
          <dt>Build path</dt><dd>What it takes to reach a first product</dd>
          <dt>Red flags</dt><dd>Regulatory, technical, or market risks</dd>
        </dl>
        <div class="verdicts" aria-label="Each one-pager ends in one call"><span class="v-go">Go</span><span class="v-park">Park</span><span class="v-rev">Revisit</span></div>
      </div>
    </div>
  </div>
</section>

<section class="panel-wrap" id="gates"><div class="panel">
  <div class="wrap split">
    <h2>Gate reviews keep quality high by design.</h2>
    <div>
      <p class="lead" style="margin-bottom:32px">A team advances only by clearing a short, scheduled review against an explicit checklist. Structured training comes before each gate, so quality is built in from the start.</p>
      <ul class="ticks">
        <li><strong>Problem validated</strong><span>Backed by customer and clinical evidence.</span></li>
        <li><strong>IP path clear</strong><span>A defined path to license university IP or file new IP, under each university&#8217;s policy.</span></li>
        <li><strong>A buyer identified</strong><span>Someone who pays, with a route to reach them.</span></li>
        <li><strong>Partner criteria met</strong><span>Checklists mirror what receiving studios and investors require, so a pass reflects what the next party expects to see.</span></li>
      </ul>
      <p class="note">A team that misses a gate reworks the specific gap the review names before moving on.</p>
    </div>
  </div>
</div></section>

<section class="section band" id="routes">
  <div class="wrap">
    <div class="section-head">
      <h2>Where each venture goes.</h2>
      <p class="lead">Every student is encouraged to found. For ventures BMTT co-develops and invests in, contributors may stay on as co-founders or advisors, or hand the venture forward with their contributions credited. Each route leaves BMTT holding equity.</p>
    </div>
    {ROUTES}
    <p class="route-note">Early on, we feed heavily regulated ventures to better-capitalized studios and build less-regulated ventures in-house, which keeps our runway lean while preserving equity in each.</p>
  </div>
</section>

<section class="section" id="studio-model">
  <div class="wrap">
    <div class="section-head">
      <h2>Why a venture studio.</h2>
      <p class="lead">Studio-built companies outperform the traditional path on returns, multiples, and speed. That performance lets a studio earn meaningful equity in what it builds while founders and investors still come out ahead.</p>
    </div>
    <dl class="bench">
      <div><dt>Average IRR</dt><dd class="big">60%</dd><dd class="vs">vs. <b>21%</b> on the traditional path</dd></div>
      <div><dt>Value to paid-in capital</dt><dd class="big">5.8x</dd><dd class="vs">vs. <b>1.6x</b> on the traditional path</dd></div>
      <div><dt>Months from founding to seed</dt><dd class="big">10.7</dd><dd class="vs">vs. <b>36</b> on the traditional path</dd></div>
    </dl>
    <p class="small bench-src">Industry benchmarks from the Startup Studio Manifesto (F.A. Mohammadi). Illustrative of the studio model, not projections for BMTT.</p>
  </div>
</section>

<section class="section band" id="feeding">
  <div class="wrap split">
    <h2>The pipeline the studio industry is missing.</h2>
    <div>
      <p class="lead" style="margin-bottom:32px">Venture studios are one of the fastest-growing models in venture, and the pipeline that feeds them has not kept pace. BMTT builds companies in-house and also supplies validated foundations to other studios.</p>
      <ul class="ticks">
        <li><strong>The gap</strong><span>Studios are multiplying, while the supply of validated early-stage foundations has stayed thin.</span></li>
        <li><strong>The cost</strong><span>Studios pay entrepreneurs-in-residence large salaries to source a handful of startups, slowly and with little intimacy.</span></li>
        <li><strong>The answer</strong><span>Trained student teams source and de-risk many opportunities at low cost, to each studio&#8217;s stated criteria.</span></li>
      </ul>
      <p class="note">This model was shaped by more than one hundred discovery conversations with venture studios about how they source and what they need to see.</p>
    </div>
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap split">
    <h2>Frequently asked questions.</h2>
    <div class="faq">{faq}</div>
  </div>
</section>

{CTA}'''

page('model.html', 'How it works',
     'How BMTT turns university IP into companies: a self-paced program, a hands-on studio, screening, gate reviews, and three routes out.',
     model, '\n' + FAQ_LD)

# ---------------------------------------------------------------- PARTNERS
def exchange(give, get):
    g = ''.join(f'<li>{x}</li>' for x in give)
    r = ''.join(f'<li>{x}</li>' for x in get)
    return f'<div class="exchange"><div><h4>You provide</h4><ul>{g}</ul></div><div><h4>You receive</h4><ul>{r}</ul></div></div>'

partners = f'''<section class="page-hero">
  <div class="wrap">
    <h1>Partner with BMTT.</h1>
    <p class="lead">Most partnerships start with one concrete, low-lift step, and grow from there.</p>
    <nav class="jump" aria-label="Partner types">
      <a href="#tech-transfer">Tech-transfer offices</a><a href="#departments">Departments and faculty</a><a href="#clinical">Clinical partners</a><a href="#studios">Venture studios</a><a href="students.html">Students</a>
    </nav>
  </div>
</section>

<div class="wrap">
  <section class="partner" id="tech-transfer">
    <div class="partner-side">
      <h2>Tech-transfer offices</h2>
      <p>We help your office move more of its portfolio to market by putting your institution&#8217;s existing strengths to work: its students, faculty, clinical relationships, and alumni network. Student teams carry your technologies toward their original goal or into markets no one has looked at, and the clinical needs our students surface get checked against your portfolio. The companies and the credit stay with your community.</p>
      <a class="btn btn-primary" href="partner-interest.html?type=university">Request a portfolio sweep</a>
    </div>
    <div>
      {exchange(['A non-confidential list of available technologies', 'A point of contact in your office', 'Openness to student-led licensing conversations'],
                ['A free sweep of your portfolio, with a market read on the technologies that show promise', 'Trained student teams working your portfolio', 'IP programming for students long before any agreement is negotiated, so licensing conversations start better informed', 'Spinouts and outcomes you can report'])}</div>
  </section>

  <section class="partner" id="departments">
    <div class="partner-side">
      <h2>Departments and faculty</h2>
      <p>A venture curriculum that fits how your department already teaches, with BMTT carrying the delivery. Faculty keep their role, our wins become your wins, and student ideas, including capstone and senior design work, keep moving past graduation.</p>
      <a class="btn btn-primary" href="partner-interest.html?type=department">Book a free workshop</a>
    </div>
    <div>
      {exchange(['A faculty champion', 'Access to students in biomedical engineering, engineering, business, and pre-health', 'A semester window for a cohort or course'],
                ['A pipeline of distinct clinical needs, documented by students, for your faculty to innovate around', 'A free mission-plan workshop or virtual guest lecture', 'Plug-and-play options: an extracurricular cohort, a full course, or modules that slot into an existing syllabus', 'Aggregate data for your reporting: participation, milestones, and outcomes', 'Shared wins: ventures, patents, publications, and awards your department can point to', 'Student benefits you can use as recruiting assets for prospective students', 'A route for capstone and senior design projects to continue as ventures'])}
    </div>
  </section>

  <section class="partner" id="clinical">
    <div class="partner-side">
      <h2>Clinical partners</h2>
      <p>Your clinicians know the problems that cost time, money, and outcomes. Trained student teams turn the ones you prioritize into scoped problems, analyses, and early prototypes, and you see the results as the work develops.</p>
      <a class="btn btn-primary" href="partner-interest.html?type=clinical">Propose a needs pilot</a>
    </div>
    <div>
      {exchange(['A named champion (students follow your shadowing, privacy, and confidentiality requirements)', 'A short list of unmet needs each cycle', 'A set number of shadowing slots per semester for pre-health students'],
                ['Needs assessments written up for your innovation or quality office', 'Market, competitor, and IP landscape reports on the needs you prioritize', 'Lean prototypes and proofs of concept on selected needs', 'Opportunities to pilot solutions to your own problems', 'Recognition for clinicians who contribute, including advisory roles and inventorship where contributions qualify', 'Trained students available for innovation and quality-improvement projects'])}
    </div>
  </section>

  <section class="partner" id="studios">
    <div class="partner-side">
      <h2>Venture studios and investors</h2>
      <p>Validated, de-risked foundations built to your own criteria, in exchange for an equity position. You get vetted deal flow without paying to source and de-risk it.</p>
      <a class="btn btn-primary" href="partner-interest.html?type=studio">Share your criteria</a>
    </div>
    <div>
      {exchange(['The criteria a foundation must meet for you to take a serious look', 'A point of contact for reviewing foundations', 'Indicative equity terms for fed-out ventures'],
                ['A foundation package: validated problem and evidence, IP position, team, de-risking completed, and proposed equity', 'Gate reviews written to mirror your checklist', 'Heavily regulated opportunities de-risked before they reach you', 'Co-investment opportunities alongside BMTT-built companies'])}
    </div>
  </section>

</div>

{CTA.replace('<a class="btn btn-light" href="partners.html">See partnership options</a>', '<a class="btn btn-light" href="model.html">See how it works</a>')}'''

page('partners.html', 'Partners',
     'How tech-transfer offices, departments, clinical partners, venture studios, and students work with BMTT, and what each receives.',
     partners)


# ---------------------------------------------------------------- STUDENTS
STUD_FAQ_Q = ['When should students get involved?', 'Do students have to co-found a company with BMTT?', 'Who owns the IP?', 'Why focus on students?']
stud_faq = ''.join(f'<details><summary>{q}</summary><div class="a">{"".join(f"<p>{p}</p>" for p in a)}</div></details>' for q, a in FAQ if q in STUD_FAQ_Q)

students = f'''<section class="page-hero">
  <div class="wrap">
    <h1>Learn translation by building a company.</h1>
    <p class="lead">BMTT teaches students to spot unmet clinical needs, shape one into a well-scoped problem, test a lean prototype, and build a company around it, step by step, with university technology and a venture studio behind you. Open to undergraduate and graduate students in every year and major.</p>
    <div class="btns hero-actions">
      <a class="btn btn-primary" href="get-involved.html">Get engaged</a>
      <a class="textlink" href="#pipeline">See the pipeline<span aria-hidden="true"> &#8595;</span></a>
    </div>
    <nav class="jump" aria-label="On this page">
      <a href="#early">Our approach</a><a href="#pipeline">The pipeline</a><a href="#gains">What you gain</a><a href="#curriculum">Curriculum</a><a href="#involvement">Your involvement</a><a href="#join">How to join</a><a href="#student-faq">FAQ</a>
    </nav>
  </div>
</section>

<section class="section" id="early">
  <div class="wrap">
    <div class="section-head">
      <h2>We start before the idea and teach by doing.</h2>
      <p class="lead">Most students meet entrepreneurship late, if at all, once a project is already tied to a course and a grade. We recruit undergraduate and graduate students across all years and majors and give them translational experience before an idea is locked in.</p>
    </div>
    <ol class="trio">
      <li><h3>Identify</h3><p>Students learn to spot unmet needs in clinical settings and in university portfolios, and to tell a real problem from an interesting one.</p></li>
      <li><h3>Scope</h3><p>Each need becomes a well-scoped problem statement that a team, a clinician, and an investor can all evaluate.</p></li>
      <li><h3>Build</h3><p>Students then build a company around it step by step, with customer interviews, university IP, and reviews from people who fund and build companies.</p></li>
    </ol>
    <div class="gains" id="gains">
      <h3>What students take with them</h3>
      <ul class="ticks cols">
        <li><strong>Inventorship and authorship</strong><span>On patents and publications where their contributions qualify. BMTT may fund patent filings it decides to pursue.</span></li>
        <li><strong>Clinical exposure</strong><span>Shadowing and a pipeline into medical settings.</span></li>
        <li><strong>Customer discovery</strong><span>Interviews with clinicians, patients, and buyers, and early product-market fit work.</span></li>
        <li><strong>Market strategy</strong><span>Market analysis and entry planning on a live venture.</span></li>
        <li><strong>Venture fundamentals</strong><span>How studios, VCs, and startups operate, with connections to each.</span></li>
        <li><strong>A portfolio of work</strong><span>Evidence that strengthens medical school, graduate school, and industry applications.</span></li>
        <li><strong>Co-founder potential</strong><span>Contributors to a venture BMTT pursues may be invited to join as co-founders.</span></li>
        <li><strong>Internship credit</strong><span>Where a student&#8217;s program allows it.</span></li>
      </ul>
    </div>
  </div>
</section>

<section class="section band" id="pipeline">
  <div class="wrap">
    <div class="section-head">
      <h2>From bedside observation to a company plan.</h2>
      <p class="lead">Six steps, each taught and then practiced on a live need. Teams prototype early and cheaply, and check their needs against available university IP so a strong problem can meet an existing technology.</p>
    </div>
    <ol class="track-steps"><li><h3>Source clinical needs</h3><p>Shadowing and outreach with clinicians surface pain points, many of which never reach a lab.</p></li><li><h3>Scope the problem</h3><p>Each need becomes a problem statement: who is affected, how often, what it costs, and what success looks like.</p></li><li><h3>Analyze the market</h3><p>Market sizing, competitors, reimbursement path, and a check against available university IP.</p></li><li><h3>Run customer discovery</h3><p>Interviews with clinicians, patients, and buyers confirm the problem and test early solution concepts.</p></li><li><h3>Build a lean prototype</h3><p>The smallest prototype or MVP that tests the riskiest assumption, built cheaply and put in front of users fast.</p></li><li><h3>Validate for scale</h3><p>Growth potential, risk, and engineering viability, leading to a strategic partner, a studio, or a company.</p></li></ol>
    <div class="examples">
      <p class="label">Needs our student teams have pursued include</p>
      <ul><li>Therapeutic glove for stroke recovery</li><li>Redesigned NICU beds</li><li>At-home allergy reduction kit</li><li>Comfortable POTS screening device</li><li>Hyper-localized drug delivery catheter</li></ul>
    </div>
  </div>
</section>

<section class="section" id="by-background">
  <div class="wrap">
    <div class="by-bg"><div class="section-head"><h2>What you gain, by background.</h2><p class="lead">Open to every major. Each discipline brings something a venture needs, and each takes away skills its own career will use.</p></div><div class="bg-grid"><div><h4>Engineering</h4><ul><li>CAD and prototyping</li><li>Patents and regulatory</li><li>Startup and business development skills</li><li>Employment opportunities</li></ul></div><div><h4>Business and finance</h4><ul><li>Due diligence and financial modeling</li><li>Fundraising and pitching</li><li>Founder opportunities</li><li>Venture capital connections</li></ul></div><div><h4>Pre-health</h4><ul><li>Shadowing access and a clinical pipeline</li><li>Medical and translational science exposure</li><li>Patent and publication opportunities</li></ul></div><div><h4>Marketing and design</h4><ul><li>Market analysis</li><li>Customer discovery tools</li><li>Market entry strategy</li><li>Employment opportunities</li></ul></div></div><p class="small">Internship credit is available where your program allows it.</p></div>
  </div>
</section>

<section class="section band" id="curriculum">
  <div class="wrap">
    <div class="section-head">
      <h2>What the curriculum covers.</h2>
      <p class="lead">Every module is practical and ends in work the team applies to its own need or technology. Students leave with skills they keep whether they found a company, head to medical school, or join industry.</p>
    </div>
    <ul class="curr"><li>Clinical needs finding and problem scoping</li><li>Reading and vetting a patent</li><li>Customer discovery: the right questions to the right people</li><li>Essentials of market research</li><li>Lean prototyping and MVPs</li><li>Intro to CAD and 3D printing</li><li>Intro to web development</li><li>Intellectual property</li><li>Biomedical business models, liquidity events, and exits</li><li>Venture firms, studios, incubators, and accelerators</li><li>Financials and key metrics</li><li>Elements of a successful pitch</li><li>Professional development</li><li>Guest experts as topics arise</li></ul>
  </div>
</section>

<section class="section" id="involvement">
  <div class="wrap">
    <div class="section-head">
      <h2>Where you go from here.</h2>
      <p class="lead">Every student is encouraged to pursue entrepreneurship. When BMTT co-develops a venture and invests in its IP, BMTT holds first rights to it, and roles for the students who built it are agreed case by case. When BMTT passes on an opportunity, we can help you take it forward yourself.</p>
    </div>
    <div class="routes four">
      <div class="route"><div class="label">If you want to keep building</div><h3>Co-found with us</h3><p>If invited, join the company as a founder, with BMTT as institutional co-founder bringing process, continuity, and credibility with investors.</p></div>
      <div class="route"><div class="label">If your time is limited</div><h3>Stay on as an advisor</h3><p>Keep a hand in the venture you helped shape while you focus on school, training, or a new role.</p></div>
      <div class="route"><div class="label">If you are moving on</div><h3>Hand it forward</h3><p>BMTT builds the venture in-house or with a partner. Your contributions stay credited.</p></div>
      <div class="route"><div class="label">If BMTT passes</div><h3>Build it yourself</h3><p>We can guide you through the translational process so you can develop the company on your own.</p></div>
    </div>
  </div>
</section>

<section class="section band" id="join">
  <div class="wrap">
    <div class="section-head">
      <h2>How to join.</h2>
      <p class="lead">Cohorts are free and open to undergraduate and graduate students in every year and major. Join with a team of three to five or on your own, and we will help you find teammates. If your university is not a partner yet, reach out anyway.</p>
    </div>
    <ul class="join-asks">
      <li><h3>A team, or a wish to join one</h3><p>Come with three to five people, or come alone and we will help you find a team.</p></li>
      <li><h3>Steady weekly time</h3><p>Consistent hours through the cohort. The program is self-paced, with reviews at each gate.</p></li>
      <li><h3>Curiosity about a real problem</h3><p>Clinical or commercial. You do not need an idea to start; finding one is part of the program.</p></li>
    </ul>
    <div class="btns"><a class="btn btn-primary" href="get-involved.html">Get engaged</a></div>
  </div>
</section>

<section class="section" id="student-faq">
  <div class="wrap split">
    <h2>Student questions.</h2>
    <div class="faq">{stud_faq}</div>
  </div>
</section>

<section class="cta"><div class="cta-inner">
  <div class="wrap">
    <div>
      <h2>Ready to build something?</h2>
      <p>Tell us a little about yourself and your university. We will point you to the next opportunity.</p>
    </div>
    <div class="btns">
      <a class="btn btn-light" href="get-involved.html">Get engaged</a>
      <a class="btn btn-line-light" href="model.html">How the studio works</a>
    </div>
  </div>
</div></section>'''

page('students.html', 'Students',
     'Learn translation by doing: find clinical needs, scope a problem, test a lean prototype, and build a company around it with BMTT. Free for undergraduate and graduate students.',
     students)

# ---------------------------------------------------------------- TEAM
PEOPLE = [
 ('JC', 'i', 'Jake Crandall', 'Director of Beating Down Doors',
  'U.S. Army veteran with eight years of service and a career defined by showing up for others. Jake is founder and CEO of Blackhawk Services, a Service-Disabled Veteran-Owned small business providing heavy equipment hauling across the contiguous 48 states, and the former owner and COO of TF Property Solutions, a nationwide staffing firm for distribution and manufacturing. He backed BMTT because of what he saw firsthand, and he brings the relentless, mission-first energy that opens doors others do not know exist.',
  'https://www.linkedin.com/in/thejakecrandall/'),
]
people = ''.join(f'''<article class="person"><div class="av {c}" aria-hidden="true">{ini}</div><div><h3>{n}</h3><div class="role">{r}</div><p>{b}</p><div class="links"><a href="{li}" target="_blank" rel="noopener">LinkedIn</a></div></div></article>''' for ini, c, n, r, b, li in PEOPLE)

team = f'''<section class="page-hero">
  <div class="wrap">
    <h1>Built by people who have taken ideas from the lab to the market.</h1>
    <p class="lead">BMTT is led by a biomedical engineer and venture investor who has licensed university technology, built companies around it, and trained students to do the same.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <article class="lead-card">
      <picture class="headshot"><source srcset="parker-brewster.webp" type="image/webp"><img src="parker-brewster.png" alt="Parker Brewster" width="480" height="480" loading="eager" decoding="async"></picture>
      <div>
        <h2>Parker Brewster, PhD</h2>
        <div class="role">Founder and CEO</div>
        <p>Parker Brewster is a biomedical engineer and entrepreneur who has spent his career moving technology out of labs and into companies. His first venture, built in high school around a patented alternative to angioplasty, carried him through accelerators in college and into venture capital. He holds three engineering degrees, including a PhD in Biomedical Engineering, with research in drug delivery and surface-eroding implants.</p>
        <p>He has personally licensed university technology and built startups around it, raised more than $6 million in non-dilutive capital including an NIH STTR, and helped founders raise over $20 million. Across more than seven years in venture he has worked with six-plus venture capital firms, led technical due diligence for one of the world&#8217;s largest angel networks, and completed VC University&#8217;s Life Sciences cohort on full scholarship. He is a former NIH fellow at the National Center for Advancing Translational Sciences, where he led research on AI in healthcare.</p>
        <p>He serves as Head of Programs at <a href="https://xfoundry.org" target="_blank" rel="noopener">xFoundry</a> and as faculty at the University of Maryland&#8217;s Clark School of Engineering. He is the author of <em>From Shelf to Startup</em>. He has designed and taught undergraduate and MBA courses on technology commercialization, mentored more than 20 startups, and sits on the boards of four companies.</p>
        <ul class="creds">
          <li>PhD, Biomedical Engineering</li><li>Former NIH NCATS fellow</li><li>Founder, Interval Therapeutics</li><li>Founder, Innovative Heart Technologies</li><li>20+ startups mentored</li>
        </ul>
        <div class="links"><a href="https://www.linkedin.com/in/parker-brewster/" target="_blank" rel="noopener">LinkedIn</a><a href="mailto:{EMAIL}">Email</a></div>
      </div>
    </article>
    <div class="people">{people}</div>

    <aside class="book">
      <div>
        <h3>From Shelf to Startup</h3>
        <p>Parker&#8217;s playbook for building ideas that don&#8217;t collect dust. Adopted at several universities and woven into BMTT&#8217;s curriculum.</p>
      </div>
      <a class="btn btn-ghost" href="https://www.amazon.com/Shelf-Startup-playbook-transforming-thriving/dp/B0FVNTYSDN" target="_blank" rel="noopener">Now on Amazon</a>
    </aside>
  </div>
</section>

<section class="cta"><div class="cta-inner">
  <div class="wrap">
    <div>
      <h2>Help build BMTT.</h2>
      <p>We have a rotating advisory board and are actively adding advisors, venture partners, and program and operations managers. If BMTT is something you want to be part of, reach out.</p>
    </div>
    <div class="btns">
      <a class="btn btn-light" href="join.html">Express interest</a>
      <a class="btn btn-line-light" href="contact.html">Contact us</a>
    </div>
  </div>
</div></section>'''

page('team.html', 'Team',
     'Meet the people behind Biomedical Think-Tank, and how to join the team.', team)

# ---------------------------------------------------------------- CONTACT
CONTACTS = [
 ('University or tech-transfer office', 'Ask about a free portfolio sweep or bringing a cohort to your campus.', 'Partner interest form', 'partner-interest.html?type=university'),
 ('Department or faculty member', 'Bring a workshop, a cohort, or course modules to your students.', 'Partner interest form', 'partner-interest.html?type=department'),
 ('Clinical or healthcare organization', 'Share the needs you want worked and the support you can offer.', 'Partner interest form', 'partner-interest.html?type=clinical'),
 ('Venture studio or investor', 'Tell us what a foundation needs to show for you to take a serious look.', 'Partner interest form', 'partner-interest.html?type=studio'),
 ('Student', 'Undergraduate or graduate, any year or major. Tell us about yourself and your university.', 'Student interest form', 'get-involved.html'),
 ('Joining the team', 'Advisors, venture partners, and program and operations roles.', 'Team interest form', 'join.html'),
]
cards = ''.join(f'<li><h3>{h}</h3><p>{p}</p><a class="btn btn-ghost" href="{u}">{b}</a></li>' for h, p, b, u in CONTACTS)

contact = f'''<section class="page-hero">
  <div class="wrap">
    <h1>Start with a conversation.</h1>
    <p class="lead">Choose the option closest to you. Each one opens a short form, and we follow up by email. For anything else, write to us directly.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <ul class="contact-list">{cards}</ul>
  </div>
</section>
<section class="section band">
  <div class="wrap">
    <h2 style="margin-bottom:40px">Reach us directly.</h2>
    <div class="direct">
      <div><div class="k">Email</div><a href="mailto:{EMAIL}">{EMAIL}</a></div>
      <div><div class="k">Parker on LinkedIn</div><a href="https://www.linkedin.com/in/parker-brewster/" target="_blank" rel="noopener">Parker Brewster</a></div>
      <div><div class="k">Company on LinkedIn</div><a href="https://www.linkedin.com/company/biomedical-think-tank/" target="_blank" rel="noopener">Biomedical Think-Tank</a></div>
    </div>
  </div>
</section>'''

page('contact.html', 'Contact',
     'Contact Biomedical Think-Tank about portfolio sweeps, student cohorts, clinical needs pilots, or studio partnerships.', contact)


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
        ctl = f'<input id="{fid}" type="file" name="{name}" accept=".pdf,.doc,.docx"{r}{desc} data-maxmb="25">'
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
    body = f'''<section class="page-hero form-hero">
  <div class="wrap">
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>
<section class="section form-section">
  <div class="wrap form-grid">
    <form class="bmtt-form" action="https://forminit.com/f/{FORMINIT_ID}" method="POST"{enc} data-form data-forminit="{FORMINIT_ID}" data-next="{DOMAIN}/thanks.html" data-email="{EMAIL}">
      {hidden(form_label)}
      <div class="fields">{form_body}</div>
      <p class="form-note">Fields marked <span class="req">*</span> are required. We use what you send to follow up with you.</p>
      <div class="btns"><button class="btn btn-primary" type="submit">Send</button></div>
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
  field('Resume (optional)', 'fi-file-resume', 'file', hint='PDF or Word, up to 25 MB.', full=True),
])
form_page('get-involved.html', 'Get engaged',
  'Student interest form for Biomedical Think-Tank. Undergraduate and graduate students in every year and major.',
  'Get engaged.',
  'Tell us a little about yourself. We will follow up about upcoming cohorts and other ways to take part. Open to undergraduate and graduate students in every year and major.',
  '<h3>What happens next</h3><ul class="ticks"><li><strong>We review every submission</strong><span>and follow up by email.</span></li><li><strong>We look for a fit</strong><span>a cohort, a team, or a way to start at your university.</span></li><li><strong>No partner school yet?</strong><span>Send it anyway. It helps us decide where to go next.</span></li></ul><p class="small" style="margin-top:20px">Want the full picture first? <a href="students.html">See the student experience</a>.</p>',
  student_body, 'Student interest', multipart=True)

PARTNER_TYPES = [('university', 'University or tech-transfer office'), ('department', 'Department or faculty'), ('clinical', 'Clinical or healthcare organization'), ('studio', 'Venture studio or investor'), ('industry', 'Industry or corporate'), ('other', 'Other')]
PARTNER_INTERESTS = {
  'university': ['A free portfolio sweep', 'A student cohort on campus', 'IP programming for students', 'Spinout support', 'Something else'],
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
  '<h3>Good to know</h3><ul class="ticks"><li><strong>No cost to get started</strong><span>BMTT&#8217;s return comes mainly from equity in the companies it helps build.</span></li><li><strong>Start small</strong><span>Most partnerships begin with one concrete, low-lift step.</span></li><li><strong>Non-confidential first</strong><span>Please do not send confidential information through this form.</span></li></ul><p class="small" style="margin-top:20px">Details by partner type are on the <a href="partners.html">Partners page</a>.</p>',
  partner_body, 'Partner interest')

join_body = ''.join([
  field('Full name', 'fi-sender-fullName', req=True, auto='name'),
  field('Email', 'fi-sender-email', 'email', req=True, auto='email'),
  field('LinkedIn or website', 'fi-text-linkedin', auto='url'),
  field('Location', 'fi-text-based_in', auto='address-level2'),
  checks('Which roles interest you?', 'fi-checkbox-roles[]', ['Advisory board', 'Venture partner', 'Program or operations manager', 'Mentor or subject-matter expert', 'Something else']),
  field('Availability', 'fi-select-availability', 'select', options=['A few hours a month', 'A few hours a week', 'Part time', 'Full time']),
  field('Background and what you would bring', 'fi-text-background', 'textarea', req=True, full=True),
  field('Resume or CV', 'fi-file-resume', 'file', hint='PDF or Word, up to 25 MB.', full=True),
])
form_page('join.html', 'Join the team',
  'Express interest in advisory, venture partner, and program roles at Biomedical Think-Tank.',
  'Help build BMTT.',
  'We have a rotating advisory board and are adding advisors, venture partners, and program and operations managers. Tell us about yourself and attach a resume if you have one handy.',
  '<h3>What we look for</h3><ul class="ticks"><li><strong>Healthcare and life sciences depth</strong><span>clinical, regulatory, engineering, or commercial.</span></li><li><strong>Venture experience</strong><span>building, investing in, or advising early companies.</span></li><li><strong>A teaching instinct</strong><span>Much of the work is helping students do it themselves.</span></li></ul>',
  join_body, 'Join the team', multipart=True)

page('thanks.html', 'Thank you', 'Your submission was received.', '''<section class="page-hero" style="min-height:52vh">
  <div class="wrap">
    <h1>Thanks. We have it.</h1>
    <p class="lead">Your submission came through, and Parker reads every one. You will hear back by email from parker@biomedicalthinktank.com, so watch your inbox and spam folder. If anything is time-sensitive, write to that address directly.</p>
    <div class="btns"><a class="btn btn-primary" href="index.html">Back to the home page</a><a class="btn btn-ghost" href="model.html">How BMTT works</a></div>
  </div>
</section>''')

# ---------------------------------------------------------------- 404
page('404.html', 'Page not found', 'The page you requested could not be found.', '''<section class="page-hero" style="border-bottom:0;min-height:50vh">
  <div class="wrap">
    <h1>This page isn&#8217;t on the shelf.</h1>
    <p class="lead">The link may be out of date. Start from the home page or see how the studio works.</p>
    <div class="btns"><a class="btn btn-primary" href="index.html">Go to the home page</a><a class="btn btn-ghost" href="model.html">See how it works</a></div>
  </div>
</section>''')

# ---------------------------------------------------------------- sitemap / robots
pages = ['', 'model.html', 'students.html', 'partners.html', 'team.html', 'contact.html', 'get-involved.html', 'partner-interest.html', 'join.html']
with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            ''.join(f'  <url><loc>{DOMAIN}/{p}</loc></url>\n' for p in pages) + '</urlset>\n')
with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
    f.write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
print('built')
