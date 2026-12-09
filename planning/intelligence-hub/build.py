"""Builds the three landing-page design drafts as Design Component artboards (.dc.html) under project/."""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
GEO = json.loads((HERE / "ke-counties.json").read_text())
LOGO = "/_blob/39b7161d49e980287c71560b992a711f"

INK, MUTED, LINE, BG, NAVY = "#172643", "#52627b", "#dce4ef", "#edf2f8", "#10213d"
RMN, MAL = "#2a5ea8", "#087e77"
CARD = f"background: #ffffff; border: 1px solid {LINE}; border-radius: 10px"
EYEBROW = f"font-size: 11px; letter-spacing: 1.2px; font-weight: 700; text-transform: uppercase; color: {MUTED}"
BTN = "min-height: 44px; border-radius: 8px; font: inherit; font-weight: 600; font-size: 13px; cursor: pointer"


def H(x):
    return "{{" + x + "}}"


# ---------------------------------------------------------------- shared blocks
def mast(subtitle):
    return f"""<header style="background: {NAVY}; color: #ffffff; border-top: 4px solid #0b9c83">
<div style="max-width: 1360px; margin: 0 auto; padding: 16px 24px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px">
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 16px">
<img src="{LOGO}" alt="Digital Health Agency" style="height: 54px; width: auto; background: #ffffff; border-radius: 8px">
<div style="display: flex; flex-direction: column; gap: 4px">
<div style="display: flex; align-items: center; gap: 8px; font-size: 11px; letter-spacing: 1.4px; font-weight: 600; color: #c3d0e3">
<span aria-hidden="true" style="display: inline-block; width: 26px; height: 16px; border-radius: 2px; background: linear-gradient(#171717 0 28%, #ffffff 28% 34%, #bb1d30 34% 66%, #ffffff 66% 72%, #17723d 72%)"></span>
KENYA · NATIONAL HEALTH ANALYTICS &amp; INTELLIGENCE</div>
<h1 style="margin: 0; font-size: 27px; line-height: 32px; font-weight: 800; letter-spacing: -0.3px">Kenya Health Intelligence Hub</h1>
<div style="font-size: 13px; line-height: 18px; color: #c9d5e6">{subtitle}</div>
</div>
</div>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px">
<span style="border: 1px solid #907a58; color: #ffe1a4; border-radius: 6px; padding: 6px 10px; font-size: 11px; font-weight: 700; letter-spacing: 0.8px">DESIGN DRAFT · ILLUSTRATIVE VALUES</span>
<div role="group" aria-label="Period" style="display: flex; gap: 6px">
<sc-for list="{H('wins')}" as="w" hint-placeholder-count="2">
<button type="button" aria-pressed="{H('w.on')}" onClick="{H('w.pick')}" style="{BTN}; padding: 0 14px; background: {H('w.bg')}; color: {H('w.fg')}; border: 1px solid {H('w.bd')}">{H('w.label')}</button>
</sc-for>
</div>
</div>
</div>
</header>"""


def tile():
    """One headline tile; sits inside an sc-for over a programme's tiles as `t`."""
    return f"""<article style="{CARD}; border-top: 3px solid {H('t.accent')}; padding: 14px 16px; display: flex; flex-direction: column; gap: 8px; min-width: 0">
<div style="display: flex; justify-content: space-between; align-items: baseline; gap: 8px">
<span style="font-size: 11px; font-weight: 700; letter-spacing: 0.6px; color: {MUTED}">{H('t.code')}</span>
<span style="font-size: 11px; font-weight: 700; border-radius: 4px; padding: 3px 7px; white-space: nowrap; background: {H('t.chipBg')}; color: {H('t.chipFg')}">{H('t.chip')}</span>
</div>
<div style="font-size: 14px; line-height: 19px; font-weight: 600; color: {INK}">{H('t.name')}</div>
<div style="display: flex; align-items: flex-end; justify-content: space-between; gap: 10px">
<div style="display: flex; flex-direction: column; gap: 2px; min-width: 0">
<span style="font-size: 30px; line-height: 34px; font-weight: 800; letter-spacing: -0.5px; color: {INK}; font-variant-numeric: tabular-nums">{H('t.value')}</span>
<span style="font-size: 12px; line-height: 16px; color: {MUTED}">{H('t.unit')}</span>
</div>
<svg viewBox="0 0 120 34" role="img" aria-label="Twelve-month trend" style="width: 120px; height: 34px; flex: none">
<path d="{H('t.area')}" style="fill: {H('t.accent')}; opacity: 0.12; stroke: none"></path>
<path d="{H('t.spark')}" style="fill: none; stroke: {H('t.accent')}; stroke-width: 2px"></path>
<circle cx="{H('t.endX')}" cy="{H('t.endY')}" r="3" style="fill: {H('t.accent')}"></circle>
</svg>
</div>
<div style="font-size: 12px; line-height: 17px; font-weight: 600; color: {H('t.chgFg')}">{H('t.chg')}</div>
<div style="font-size: 12px; line-height: 17px; color: {MUTED}">{H('t.foot')}</div>
</article>"""


def programme(key, title, blurb, accent, period, cols, link_label):
    return f"""<section aria-label="{title}" style="{CARD}; border-radius: 12px; padding: 20px; display: flex; flex-direction: column; gap: 16px; min-width: 0">
<div style="display: flex; flex-wrap: wrap; align-items: flex-start; justify-content: space-between; gap: 12px">
<div style="display: flex; flex-direction: column; gap: 4px; min-width: 0">
<div style="display: flex; align-items: center; gap: 8px">
<span aria-hidden="true" style="width: 10px; height: 10px; border-radius: 50%; background: {accent}"></span>
<span style="{EYEBROW}">{period}</span>
</div>
<h2 style="margin: 0; font-size: 21px; line-height: 27px; font-weight: 800; color: {INK}">{title}</h2>
<p style="margin: 0; font-size: 13px; line-height: 19px; color: {MUTED}; max-width: 62ch">{blurb}</p>
</div>
<a href="#" style="display: inline-flex; align-items: center; gap: 8px; min-height: 44px; padding: 0 16px; border-radius: 8px; background: {accent}; color: #ffffff; font-size: 14px; font-weight: 700; text-decoration: none; white-space: nowrap">{link_label}
<svg aria-hidden="true" viewBox="0 0 16 16" style="width: 14px; height: 14px"><path d="M4 12L12 4M6 4h6v6" style="fill: none; stroke: #ffffff; stroke-width: 2px"></path></svg></a>
</div>
<div style="display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: 12px">
<sc-for list="{H(key)}" as="t" hint-placeholder-count="6">
{tile()}
</sc-for>
</div>
</section>"""


PROG_RMN = dict(key="rmn", title="RMNCAH-N", accent=RMN,
                blurb="Mothers, newborns and adolescents: care around delivery, and deaths in facilities. Six lead indicators from KHIS monthly reports.",
                link_label="Open RMNCAH-N intelligence")
PROG_MAL = dict(key="mal", title="Malaria", accent=MAL,
                blurb="Burden, testing and reporting. Six lead indicators from KHIS monthly reports. The programme has not set bands yet, so no status is shown.",
                link_label="Open malaria intelligence")


def signals(columns):
    return f"""<div style="display: grid; grid-template-columns: repeat({columns}, minmax(0, 1fr)); gap: 12px">
<sc-for list="{H('signals')}" as="s" hint-placeholder-count="4">
<article style="{CARD}; padding: 14px 16px; display: flex; flex-direction: column; gap: 8px; min-width: 0">
<div style="display: flex; align-items: center; gap: 8px">
<span aria-hidden="true" style="width: 8px; height: 8px; border-radius: 50%; background: {H('s.dot')}"></span>
<span style="font-size: 11px; font-weight: 700; letter-spacing: 0.8px; text-transform: uppercase; color: {H('s.fg')}">{H('s.tag')}</span>
<span style="font-size: 11px; color: {MUTED}">{H('s.prog')}</span>
</div>
<div style="font-size: 15px; line-height: 20px; font-weight: 700; color: {INK}">{H('s.title')}</div>
<div style="font-size: 13px; line-height: 19px; color: {MUTED}">{H('s.text')}</div>
<sc-if value="{H('s.canShow')}" hint-placeholder-val="{H('true')}">
<button type="button" onClick="{H('s.pick')}" style="{BTN}; align-self: flex-start; padding: 0 12px; background: #ffffff; color: {INK}; border: 1px solid #b9c6d8">Show on the map</button>
</sc-if>
</article>
</sc-for>
</div>"""


def kenya_map(height):
    paths = []
    for i, (name, d) in enumerate(GEO):
        paths.append(f'<path d="{d}" onClick="{H(f"m.k{i}")}" style="fill: {H(f"m.f{i}")}; stroke: {H(f"m.s{i}")}; stroke-width: {H(f"m.w{i}")}; cursor: pointer"><title>{H(f"m.t{i}")}</title></path>')
    return (f'<svg viewBox="0 0 300 365" role="img" aria-label="Map of Kenya\'s 47 counties, shaded by the chosen indicator" style="width: 100%; height: {height}px; display: block">\n'
            + "\n".join(paths) + "\n</svg>")


def map_controls():
    return f"""<div role="group" aria-label="Indicator shown on the map" style="display: flex; flex-wrap: wrap; gap: 6px">
<sc-for list="{H('mapPills')}" as="p" hint-placeholder-count="6">
<button type="button" aria-pressed="{H('p.on')}" onClick="{H('p.pick')}" style="{BTN}; padding: 0 12px; background: {H('p.bg')}; color: {H('p.fg')}; border: 1px solid {H('p.bd')}">{H('p.label')}</button>
</sc-for>
</div>"""


def legend():
    return f"""<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 12px; font-size: 12px; color: {MUTED}">
<sc-for list="{H('legend')}" as="l" hint-placeholder-count="4">
<span style="display: inline-flex; align-items: center; gap: 6px"><span aria-hidden="true" style="width: 14px; height: 14px; border-radius: 3px; background: {H('l.col')}; border: 1px solid #b9c6d8"></span>{H('l.label')}</span>
</sc-for>
</div>"""


def ranking(list_name, heading_hole):
    return f"""<div style="display: flex; flex-direction: column; gap: 6px; min-width: 0">
<div style="{EYEBROW}">{H(heading_hole)}</div>
<sc-for list="{H(list_name)}" as="r" hint-placeholder-count="5">
<button type="button" onClick="{H('r.pick')}" style="{BTN}; font-weight: 500; text-align: left; padding: 6px 10px; background: {H('r.bg')}; border: 1px solid {LINE}; color: {INK}; display: flex; flex-direction: column; gap: 5px">
<span style="display: flex; justify-content: space-between; gap: 8px; width: 100%"><span>{H('r.name')}</span><span style="font-weight: 700; font-variant-numeric: tabular-nums">{H('r.value')}</span></span>
<span aria-hidden="true" style="display: block; height: 5px; border-radius: 3px; background: #e6ecf4; width: 100%"><span style="display: block; height: 5px; border-radius: 3px; width: {H('r.w')}; background: {H('r.col')}"></span></span>
</button>
</sc-for>
</div>"""


def county_card():
    return f"""<div style="{CARD}; padding: 16px; display: flex; flex-direction: column; gap: 12px; min-width: 0">
<div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px">
<div style="display: flex; flex-direction: column; gap: 2px">
<span style="{EYEBROW}">{H('areaKind')}</span>
<span style="font-size: 20px; line-height: 26px; font-weight: 800; color: {INK}">{H('areaName')}</span>
</div>
<sc-if value="{H('hasCounty')}" hint-placeholder-val="{H('false')}">
<button type="button" onClick="{H('reset')}" style="{BTN}; padding: 0 12px; background: #ffffff; color: {INK}; border: 1px solid #b9c6d8">Back to Kenya</button>
</sc-if>
</div>
<p style="margin: 0; font-size: 13px; line-height: 19px; color: {MUTED}">{H('areaHint')}</p>
<div style="display: flex; flex-direction: column; gap: 8px">
<sc-for list="{H('areaRows')}" as="a" hint-placeholder-count="6">
<div style="display: flex; align-items: center; justify-content: space-between; gap: 10px; padding-bottom: 8px; border-bottom: 1px solid {LINE}">
<span style="display: flex; flex-direction: column; gap: 2px; min-width: 0"><span style="font-size: 13px; line-height: 18px; font-weight: 600; color: {INK}">{H('a.name')}</span><span style="font-size: 12px; color: {MUTED}">{H('a.sub')}</span></span>
<span style="display: flex; flex-direction: column; align-items: flex-end; gap: 3px; flex: none"><span style="font-size: 17px; font-weight: 800; color: {INK}; font-variant-numeric: tabular-nums">{H('a.value')}</span>
<span style="font-size: 11px; font-weight: 700; border-radius: 4px; padding: 2px 6px; background: {H('a.chipBg')}; color: {H('a.chipFg')}">{H('a.chip')}</span></span>
</div>
</sc-for>
</div>
</div>"""


def all_counties():
    return f"""<details style="font-size: 13px; color: {MUTED}">
<summary style="cursor: pointer; min-height: 44px; display: flex; align-items: center; font-weight: 600; color: {INK}">Pick a county from the list</summary>
<div style="display: flex; flex-wrap: wrap; gap: 6px; padding-top: 6px">
<sc-for list="{H('countyChips')}" as="c" hint-placeholder-count="12">
<button type="button" onClick="{H('c.pick')}" style="{BTN}; font-weight: 500; padding: 0 10px; background: {H('c.bg')}; color: {INK}; border: 1px solid {LINE}">{H('c.name')}</button>
</sc-for>
</div>
</details>"""


COVERAGE_ROWS = [
    ("KHIS monthly reports", "RMNCAH-N, malaria", "October 2026; malaria September 2026", "about 5,800 facilities; 15,800 reporting units", "47", "Current", "#e1f3ec", "#1c6a50",
     "August 2026 is thin and November is partial, so neither is shown as a full month."),
    ("Tiberbu", "RMNCAH-N, malaria", "November 2026", "about 3,300 facilities", "42", "Current", "#e1f3ec", "#1c6a50",
     "Patient records from August 2026. Shown in the programme pages, not on this page."),
    ("KenyaEMR", "RMNCAH-N, malaria", "October 2026", "about 450 facilities", "5", "Behind", "#fbefcf", "#7a4b00",
     "No new records since 23 November 2026."),
    ("AMRS", "RMNCAH-N, malaria", "November 2026", "about 25 facilities", "5", "Current", "#e1f3ec", "#1c6a50",
     "A small footprint: read its figures as facility figures, not county ones."),
    ("KHIS tracker (death notices)", "RMNCAH-N", "November 2026", "about 500 facilities", "45", "Current", "#e1f3ec", "#1c6a50",
     "Deaths only, one record each. It holds no deliveries or live births."),
]


def coverage():
    head = "".join(f'<th scope="col" style="width: {w}%; text-align: left; padding: 10px 12px; font-size: 11px; letter-spacing: 0.8px; text-transform: uppercase; color: {MUTED}; border-bottom: 1px solid {LINE}; background: #f6f9fc">{t}</th>'
                   for t, w in (("Source", 18), ("Programmes", 13), ("Latest complete month", 17), ("Reporting", 17), ("Counties", 8), ("State", 9), ("What to know", 18)))
    body = ""
    for src, prog, latest, units, counties, state, sbg, sfg, note in COVERAGE_ROWS:
        td = f"padding: 12px; font-size: 13px; line-height: 18px; color: {INK}; border-bottom: 1px solid {LINE}; vertical-align: top"
        body += (f'<tr><th scope="row" style="{td}; text-align: left; font-weight: 700">{src}</th><td style="{td}">{prog}</td><td style="{td}">{latest}</td><td style="{td}">{units}</td>'
                 f'<td style="{td}; font-variant-numeric: tabular-nums">{counties}</td>'
                 f'<td style="{td}"><span style="font-size: 11px; font-weight: 700; border-radius: 4px; padding: 3px 7px; background: {sbg}; color: {sfg}">{state}</span></td>'
                 f'<td style="{td}; color: {MUTED}">{note}</td></tr>\n')
    return f"""<section aria-label="Data freshness and coverage" style="display: flex; flex-direction: column; gap: 12px">
<div style="display: flex; flex-direction: column; gap: 4px">
<span style="{EYEBROW}">How far to trust it</span>
<h2 style="margin: 0; font-size: 21px; line-height: 27px; font-weight: 800; color: {INK}">Data freshness and coverage</h2>
</div>
<div style="overflow-x: auto; {CARD}">
<table class="cov" style="width: 100%; min-width: 860px">
<thead><tr>{head}</tr></thead>
<tbody>
{body}</tbody>
</table>
</div>
</section>"""


FOOT = f"""<footer style="font-size: 12px; line-height: 18px; color: {MUTED}; border-top: 1px solid {LINE}; padding-top: 14px">
A design draft. Every figure on this page is illustrative: the indicators, periods, sources and counties are the ones the lake holds, the values are not. Map adapted from <a href="https://www.geoboundaries.org/">geoBoundaries Kenya ADM1</a> (<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>).
</footer>"""


def section_head(eyebrow, title, sub=""):
    extra = f'<p style="margin: 0; font-size: 13px; line-height: 19px; color: {MUTED}; max-width: 70ch">{sub}</p>' if sub else ""
    return f"""<div style="display: flex; flex-direction: column; gap: 4px">
<span style="{EYEBROW}">{eyebrow}</span>
<h2 style="margin: 0; font-size: 21px; line-height: 27px; font-weight: 800; color: {INK}">{title}</h2>
{extra}</div>"""


def map_block(height, with_card=True):
    """Map on the left; rankings and the area card on the right."""
    right = f"""<div style="flex: 1 1 320px; min-width: 0; display: flex; flex-direction: column; gap: 14px">
{county_card() if with_card else ''}
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px">
{ranking('top', 'topTitle')}
{ranking('bottom', 'bottomTitle')}
</div>
</div>"""
    return f"""<div style="display: flex; flex-wrap: wrap; gap: 20px; align-items: flex-start">
<div style="flex: 1 1 420px; min-width: 0; {CARD}; padding: 16px; display: flex; flex-direction: column; gap: 12px">
<div style="display: flex; flex-direction: column; gap: 2px">
<span style="font-size: 16px; line-height: 22px; font-weight: 700; color: {INK}">{H('mapTitle')}</span>
<span style="font-size: 12px; line-height: 17px; color: {MUTED}">{H('mapSub')}</span>
</div>
{map_controls()}
{kenya_map(height)}
{legend()}
{all_counties()}
</div>
{right}
</div>"""


# ---------------------------------------------------------------- the three layouts
def layout_a():
    return f"""{mast('RMNCAH-N and malaria in one view · design A, the briefing')}
<main style="max-width: 1360px; margin: 0 auto; padding: 24px; display: flex; flex-direction: column; gap: 28px">
<section aria-label="Briefing" style="display: flex; flex-wrap: wrap; gap: 24px; align-items: flex-start">
<div style="flex: 1 1 380px; min-width: 0; display: flex; flex-direction: column; gap: 12px">
<span style="{EYEBROW}">Briefing · {H('briefDate')}</span>
<p style="margin: 0; font-size: 24px; line-height: 33px; font-weight: 600; color: {INK}; text-wrap: balance">{H('summary')}</p>
<p style="margin: 0; font-size: 13px; line-height: 19px; color: {MUTED}">Written from the figures below each time the lake is loaded. No person writes it and no model guesses it.</p>
</div>
<div style="flex: 2 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 10px">
<span style="{EYEBROW}">What needs attention</span>
{signals(2)}
</div>
</section>
{programme(cols=3, period=H('rmnPeriod'), **PROG_RMN)}
{programme(cols=3, period=H('malPeriod'), **PROG_MAL)}
<section aria-label="Counties" style="display: flex; flex-direction: column; gap: 14px">
{section_head('Where', 'Counties at a glance', 'Choose an indicator, then select a county to set it beside Kenya.')}
{map_block(470)}
</section>
{coverage()}
{FOOT}
</main>"""


def layout_b():
    return f"""{mast('RMNCAH-N and malaria in one view · design B, the map room')}
<main style="max-width: 1360px; margin: 0 auto; padding: 24px; display: flex; flex-direction: column; gap: 28px">
<section aria-label="Map room" style="display: flex; flex-wrap: wrap; gap: 20px; align-items: flex-start">
<div style="flex: 3 1 520px; min-width: 0; {CARD}; border-radius: 12px; padding: 18px; display: flex; flex-direction: column; gap: 12px">
<div style="display: flex; flex-direction: column; gap: 2px">
<span style="{EYEBROW}">The country, by county</span>
<span style="font-size: 20px; line-height: 26px; font-weight: 800; color: {INK}">{H('mapTitle')}</span>
<span style="font-size: 12px; line-height: 17px; color: {MUTED}">{H('mapSub')}</span>
</div>
{map_controls()}
{kenya_map(620)}
{legend()}
{all_counties()}
</div>
<div style="flex: 2 1 380px; min-width: 0; display: flex; flex-direction: column; gap: 16px">
{county_card()}
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px">
{ranking('top', 'topTitle')}
{ranking('bottom', 'bottomTitle')}
</div>
</div>
</section>
<section aria-label="What needs attention" style="display: flex; flex-direction: column; gap: 12px">
{section_head('Signals', 'What needs attention', H('summary'))}
{signals(4)}
</section>
<section aria-label="Programmes" style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px">
{programme(cols=2, period=H('rmnPeriod'), **PROG_RMN)}
{programme(cols=2, period=H('malPeriod'), **PROG_MAL)}
</section>
{coverage()}
{FOOT}
</main>"""


def layout_c():
    return f"""{mast('RMNCAH-N and malaria in one view · design C, two doors')}
<main style="max-width: 1360px; margin: 0 auto; padding: 24px; display: flex; flex-direction: column; gap: 28px">
<section aria-label="What needs attention" style="display: flex; flex-direction: column; gap: 12px">
<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 8px">
<span style="{EYEBROW}">What needs attention · {H('briefDate')}</span>
<span style="font-size: 13px; color: {MUTED}">{H('signalCount')}</span>
</div>
{signals(4)}
</section>
<section aria-label="Programmes" style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; align-items: start">
{programme(cols=2, period=H('rmnPeriod'), **PROG_RMN)}
{programme(cols=2, period=H('malPeriod'), **PROG_MAL)}
</section>
<section aria-label="Briefing" style="background: {NAVY}; border-radius: 12px; padding: 22px 24px; display: flex; flex-direction: column; gap: 8px">
<span style="font-size: 11px; letter-spacing: 1.2px; font-weight: 700; text-transform: uppercase; color: #c3d0e3">In one paragraph</span>
<p style="margin: 0; font-size: 19px; line-height: 28px; font-weight: 500; color: #ffffff; max-width: 95ch">{H('summary')}</p>
</section>
<section aria-label="Counties" style="display: flex; flex-direction: column; gap: 14px">
{section_head('Where', 'Counties at a glance', 'Choose an indicator, then select a county to set it beside Kenya.')}
{map_block(440)}
</section>
{coverage()}
{FOOT}
</main>"""


LOGIC = (HERE / "logic.js").read_text().replace("/*NAMES*/[]", json.dumps([n for n, _ in GEO]))

HELMET = f"""<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;display=swap">
<style>
body{{margin:0;background:{BG};font-family:Inter,system-ui,-apple-system,"Segoe UI",sans-serif;color:{INK}}}
a{{color:#1f5fa8}}a:hover{{color:#123f73}}
button:focus-visible,a:focus-visible,summary:focus-visible{{outline:3px solid #f2b33d;outline-offset:2px}}
.cov{{border-collapse:separate;border-spacing:0;overflow:clip}}
.cov tbody tr:last-child td,.cov tbody tr:last-child th{{border-bottom:0}}
@media (max-width:900px){{main section[aria-label="Programmes"]{{grid-template-columns:minmax(0,1fr)!important}}}}
@media (max-width:640px){{main div[style*="repeat(3"],main div[style*="repeat(4"],main div[style*="repeat(2"]{{grid-template-columns:minmax(0,1fr)!important}}}}
</style>
</helmet>"""


def page(title, body, w, h):
    props = json.dumps({"$preview": {"width": w, "height": h}})
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
{HELMET}
<div style="min-height: 100vh; background: {BG}">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
{LOGIC}
</script>
</body>
</html>
"""


BOARDS = [("Main.dc.html", "A · The briefing", layout_a, 1440, 3380),
          ("MapRoom.dc.html", "B · The map room", layout_b, 1440, 3180),
          ("TwoDoors.dc.html", "C · Two doors", layout_c, 1440, 3180)]

out = HERE / "project"
out.mkdir(exist_ok=True)
x = 0
boards, order = {}, []
for name, title, fn, w, h in BOARDS:
    html = page(f"Intelligence hub, design {title[0]}", fn(), w, h)
    (out / name).write_text(html)
    boards[name] = {"x": x, "y": 0, "w": w, "h": h, "title": title, "expand": "fill", "is_interactive": True}
    order.append(name)
    x += w + 80
    print(name, round(len(html) / 1024, 1), "KB")
import sys
keep = int(sys.argv[1]) if len(sys.argv) > 1 else 3
canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-09T09:36:00Z"}, "title": "Intelligence Hub Designs", "launch": {"view": "canvas"}, "pages": [],
          "boards": {k: boards[k] for k in order[:keep]}, "order": order[:keep],
          "notes": {"heading": {"x": 0, "y": -300, "text": "Kenya Health Intelligence Hub · three landing page designs", "kind": "title1", "maxW": 4480}},
          "designSystems": []}
(out / "canvas.json").write_text(json.dumps(canvas, indent=1))
print("canvas.json with", keep, "boards")
