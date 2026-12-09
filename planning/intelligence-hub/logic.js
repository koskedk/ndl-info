class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { county: '', mapInd: 'RMN-04', win: '3' };
  }

  renderVals() {
    const st = this.state || {};
    const county = st.county || '';
    const mapCode = st.mapInd || 'RMN-04';
    const win = st.win || '3';
    const set = (o) => () => this.setState(o);

    const INK = '#172643', MUTED = '#52627b', RMN = '#2a5ea8', MAL = '#087e77';
    const NAMES = /*NAMES*/[];
    // Where the illustrative values lean: counties with year-round malaria, and the arid north.
    const ENDEMIC = ['Kisumu', 'Siaya', 'Homa Bay', 'Migori', 'Busia', 'Kakamega', 'Vihiga', 'Bungoma', 'Kilifi', 'Kwale', 'Mombasa', 'Lamu', 'Tana River', 'Taita Taveta'];
    const ARID = ['Turkana', 'Marsabit', 'Mandera', 'Wajir', 'Garissa', 'Samburu', 'Isiolo', 'West Pokot', 'Tana River'];

    // The lead indicators the lake holds for each programme. Every value here is illustrative.
    const IND = [
      { code: 'RMN-04', prog: 'rmn', name: 'Mothers checked within 48 hours of delivery', short: 'Mothers checked in 48 h', unit: 'of women who delivered in a facility', kind: 'pct', lower: false, green: 80, amber: 65, base: 71.4, base12: 70.2, chg: 2.3, chgUnit: 'points', spread: 13, cap: 104, map: true, foot: 'Target: 80% or more' },
      { code: 'RMN-08', prog: 'rmn', name: 'Newborns checked within 48 hours of birth', short: 'Newborns checked in 48 h', unit: 'of live births in facilities', kind: 'pct', lower: false, green: 80, amber: 65, base: 80.6, base12: 79.1, chg: 1.8, chgUnit: 'points', spread: 12, cap: 104, map: true, foot: 'Target: 80% or more' },
      { code: 'RMN-16', prog: 'rmn', name: 'Adolescents aged 10 to 19 among first ANC clients', short: 'Adolescent share of ANC', unit: 'of first ANC clients with a known age', kind: 'pct', lower: true, green: 12, amber: 16, base: 14.6, base12: 15.1, chg: -0.7, chgUnit: 'points', spread: 5.5, map: true, foot: 'Green at 12% or less' },
      { code: 'RMN-01', prog: 'rmn', name: 'Facility maternal mortality ratio', short: 'Maternal mortality', unit: 'per 100,000 facility deliveries', kind: 'rate', dec: 0, lower: true, green: 70, amber: 90, base: 84, base12: 89, chg: -6.0, chgUnit: '%', natOnly: true, foot: 'Target: 70 or fewer · national only' },
      { code: 'RMN-06', prog: 'rmn', name: 'Facility neonatal death rate', short: 'Neonatal deaths', unit: 'per 1,000 facility live births', kind: 'rate', dec: 1, lower: true, green: 4, amber: 10, base: 10.6, base12: 9.8, chg: 4.1, chgUnit: '%', natOnly: true, foot: 'Green at 4 or fewer · national only' },
      { code: 'RMN-21', prog: 'rmn', name: 'Facility perinatal mortality rate', short: 'Perinatal mortality', unit: 'per 1,000 facility births', kind: 'rate', dec: 1, lower: true, base: 21.2, base12: 21.9, chg: -2.4, chgUnit: '%', natOnly: true, foot: 'No band agreed yet · national only' },
      { code: 'MAL-15', prog: 'mal', name: 'Malaria share of outpatient attendance', short: 'Malaria share of outpatients', unit: 'of outpatient attendances', kind: 'pct', lower: true, neutral: true, base: 7.4, base12: 8.1, chg: -0.9, chgUnit: 'points', season: 0.16, map: true, foot: 'Holds steady in thin months' },
      { code: 'MAL-06', prog: 'mal', name: 'Suspected cases tested', short: 'Suspected cases tested', unit: 'of suspected malaria cases', kind: 'pct', lower: false, neutral: true, base: 84.8, base12: 83.9, chg: 1.2, chgUnit: 'points', spread: 9, map: true, foot: 'Kenya Malaria Strategy target: 100%' },
      { code: 'MAL-02', prog: 'mal', name: 'Confirmed malaria cases', short: 'Confirmed cases', unit: 'cases, facility and community', kind: 'count', neutral: true, base: 834300, base12: 4803600, thin: true, season: 0.2, foot: 'A count: it follows how many units report' },
      { code: 'MAL-03', prog: 'mal', name: 'Inpatient malaria admissions', short: 'Admissions', unit: 'admissions with severe malaria', kind: 'count', neutral: true, base: 31200, base12: 181500, thin: true, season: 0.18, foot: 'A count: it follows how many units report' },
      { code: 'MAL-20', prog: 'mal', name: 'Malaria case fatality in hospital', short: 'Case fatality', unit: 'of admissions with severe malaria', kind: 'pct', lower: true, neutral: true, base: 0.8, base12: 0.8, chg: 0.0, chgUnit: 'points', natOnly: true, foot: 'Few deaths: national only' },
      { code: 'MAL-09', prog: 'mal', name: 'Facilities submitting outpatient data', short: 'Facilities reporting', unit: 'of facilities that have reported before', kind: 'pct', lower: false, neutral: true, base: 89.4, base12: 90.6, chg: -1.1, chgUnit: 'points', spread: 8, map: true, foot: 'Also feeds the reporting signal' }
    ];
    const byCode = (c) => IND.find((i) => i.code === c);

    // A steady number between 0 and 1 from a piece of text, so the sample values do not jump about.
    const h01 = (s) => { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return ((h >>> 0) % 100000) / 100000; };
    const nat = (ind) => (win === '12' ? ind.base12 : ind.base);
    const cv = (ind, c) => {
      const u = h01(ind.code + '|' + c) * 2 - 1;
      let v;
      if (ind.code === 'MAL-15') v = ENDEMIC.indexOf(c) >= 0 ? 19 + 9 * u : (ARID.indexOf(c) >= 0 ? 4 + 2.5 * u : 2.2 + 1.6 * u);
      else if (ind.code === 'RMN-04' || ind.code === 'RMN-08') v = ind.base + (ARID.indexOf(c) >= 0 ? -15 : 3) + ind.spread * u;
      else v = ind.base + (ind.spread || 0) * u;
      if (win === '12') v = v * (1 + 0.03 * (h01('y' + ind.code + c) - 0.5));
      if (ind.kind === 'pct') v = Math.max(0.4, Math.min(ind.cap || 99.4, v));
      return v;
    };
    const fmt = (ind, v) => {
      if (ind.kind === 'count') return Math.round(v).toLocaleString('en-US');
      if (ind.kind === 'rate') return ind.dec === 0 ? String(Math.round(v)) : v.toFixed(1);
      return v.toFixed(1) + '%';
    };
    const CH = {
      good: ['Within green band', '#e1f3ec', '#1c6a50', '#379777', '#8fd0b4'],
      watch: ['Watch', '#fbefcf', '#7a4b00', '#e2ad39', '#f3d283'],
      poor: ['Needs attention', '#fbe1e4', '#9c2733', '#cb5662', '#e9929b'],
      none: ['No band set', '#eef2f7', '#52627b', '#356dba', '#b9d6f2']
    };
    const band = (ind, v) => {
      if (ind.green == null) return 'none';
      if (ind.lower) return v <= ind.green ? 'good' : (v <= ind.amber ? 'watch' : 'poor');
      return v >= ind.green ? 'good' : (v >= ind.amber ? 'watch' : 'poor');
    };

    const spark = (ind) => {
      const pts = [];
      const phase = h01('p' + ind.code) * 6;
      for (let i = 0; i < 12; i++) pts.push(1 + (ind.season || 0.05) * Math.sin(i * 0.9 + phase) + ((ind.chg || 0) > 0 ? 0.004 : -0.004) * i);
      const mn = Math.min.apply(null, pts), sp = (Math.max.apply(null, pts) - mn) || 1;
      const xy = pts.map((p, i) => [4 + i * (112 / 11), 29 - ((p - mn) / sp) * 24]);
      const line = xy.map((p, i) => (i ? 'L' : 'M') + p[0].toFixed(1) + ',' + p[1].toFixed(1)).join('');
      return { spark: line, area: line + 'L116,33L4,33Z', endX: xy[11][0].toFixed(1), endY: xy[11][1].toFixed(1) };
    };
    const tileOf = (ind) => {
      const v = nat(ind);
      const b = band(ind, v);
      let chg, chgFg = MUTED;
      if (win === '12') chg = 'Twelve months: no earlier year to compare with';
      else if (ind.thin) chg = 'Change not shown: August 2026 is a thin month';
      else if (!ind.chg) chg = 'No change on the same months of 2025';
      else {
        const up = ind.chg > 0;
        chg = (up ? 'Up ' : 'Down ') + Math.abs(ind.chg).toFixed(1) + (ind.chgUnit === '%' ? '%' : ' ' + ind.chgUnit) + ' on the same months of 2025';
        if (!ind.neutral) chgFg = (ind.lower ? !up : up) ? '#1c6a50' : '#9c2733';
      }
      return Object.assign({ code: ind.code, name: ind.name, value: fmt(ind, v), unit: ind.unit, chip: CH[b][0], chipBg: CH[b][1], chipFg: CH[b][2], chg: chg, chgFg: chgFg, foot: ind.foot, accent: ind.prog === 'rmn' ? RMN : MAL }, spark(ind));
    };

    // The map and its rankings
    const mi = byCode(mapCode) || IND[0];
    const vals = NAMES.map((n) => cv(mi, n));
    const mn = Math.min.apply(null, vals), mx = Math.max.apply(null, vals);
    const SEQ = ['#e4f0fb', '#b9d6f2', '#84b3e3', '#4d88c9', '#174e88'];
    const banded = mi.green != null;
    const colOf = (v) => (banded ? CH[band(mi, v)][4] : SEQ[Math.min(4, Math.floor(((v - mn) / ((mx - mn) || 1)) * 5))]);
    const m = {};
    NAMES.forEach((n, i) => {
      m['f' + i] = colOf(vals[i]);
      m['k' + i] = set({ county: n });
      m['t' + i] = n + ': ' + fmt(mi, vals[i]);
      m['s' + i] = n === county ? '#10213d' : '#ffffff';
      m['w' + i] = n === county ? '2.4px' : '0.7px';
    });
    const legend = banded
      ? [{ col: CH.good[4], label: 'Within green band' }, { col: CH.watch[4], label: 'Watch' }, { col: CH.poor[4], label: 'Needs attention' }]
      : [{ col: SEQ[0], label: 'Lowest, ' + fmt(mi, mn) }, { col: SEQ[2], label: 'Middle' }, { col: SEQ[4], label: 'Highest, ' + fmt(mi, mx) }];
    const sorted = NAMES.map((n, i) => ({ n: n, v: vals[i] })).sort((a, b) => a.v - b.v);
    const rowOf = (x) => ({ name: x.n, value: fmt(mi, x.v), w: Math.max(4, Math.round((x.v / (mx || 1)) * 100)) + '%', col: banded ? CH[band(mi, x.v)][3] : '#356dba', bg: x.n === county ? '#e6effb' : '#ffffff', pick: set({ county: x.n }) });
    const asc = sorted.slice(0, 5), desc = sorted.slice().reverse().slice(0, 5);
    let top, bottom, topTitle, bottomTitle;
    if (mi.neutral) { top = desc; bottom = asc; topTitle = 'Highest five'; bottomTitle = 'Lowest five'; }
    else if (mi.lower) { top = asc; bottom = desc; topTitle = 'Doing best'; bottomTitle = 'Furthest behind'; }
    else { top = desc; bottom = asc; topTitle = 'Doing best'; bottomTitle = 'Furthest behind'; }

    const rmnPeriod = win === '12' ? 'KHIS · November 2025 to October 2026' : 'KHIS · August to October 2026';
    const malPeriod = win === '12' ? 'KHIS · October 2025 to September 2026' : 'KHIS · July to September 2026';

    // The area card: Kenya, or the selected county beside Kenya
    const areaRows = IND.filter((i) => i.map).map((ind) => {
      const v = county ? cv(ind, county) : nat(ind);
      const b = band(ind, v);
      return { name: ind.short, sub: county ? 'Kenya: ' + fmt(ind, nat(ind)) : (ind.prog === 'rmn' ? 'RMNCAH-N' : 'Malaria'), value: fmt(ind, v), chip: CH[b][0], chipBg: CH[b][1], chipFg: CH[b][2] };
    });

    // Signals, worked out from the same sample values
    const i04 = byCode('RMN-04'), i16 = byCode('RMN-16'), i15 = byCode('MAL-15');
    const v04 = NAMES.map((n) => ({ n: n, v: cv(i04, n) })).sort((a, b) => a.v - b.v);
    const red04 = v04.filter((x) => x.v < i04.amber).length;
    const v16 = NAMES.map((n) => ({ n: n, v: cv(i16, n) })).sort((a, b) => b.v - a.v);
    const rise = ENDEMIC.map((n) => ({ n: n, now: cv(i15, n), by: 1.6 + 3.2 * h01('rise' + n) })).sort((a, b) => b.by - a.by)[0];
    const signals = [
      { tag: 'In the red band', prog: 'RMNCAH-N', dot: '#cb5662', fg: '#9c2733', canShow: true, pick: set({ county: v04[0].n, mapInd: 'RMN-04' }),
        title: red04 + ' counties are below 65% for mothers checked within 48 hours',
        text: 'The lowest is ' + v04[0].n + ' at ' + fmt(i04, v04[0].v) + '. The target is 80% or more.' },
      { tag: 'Watch', prog: 'RMNCAH-N', dot: '#e2ad39', fg: '#7a4b00', canShow: true, pick: set({ county: v16[0].n, mapInd: 'RMN-16' }),
        title: v16[0].n + ' has the highest adolescent share of first ANC visits',
        text: fmt(i16, v16[0].v) + ' of its first ANC clients are aged 10 to 19, against ' + fmt(i16, nat(i16)) + ' for Kenya.' },
      { tag: 'Sharp change', prog: 'Malaria', dot: '#087e77', fg: '#075f5a', canShow: true, pick: set({ county: rise.n, mapInd: 'MAL-15' }),
        title: 'Malaria share of outpatient visits rose in ' + rise.n,
        text: 'From ' + (rise.now - rise.by).toFixed(1) + '% to ' + fmt(i15, rise.now) + ' against the same months of 2025. A change to look at, not an alert: the programme has not set thresholds.' },
      { tag: 'Reporting', prog: 'Both programmes', dot: '#356dba', fg: '#234f8f', canShow: true, pick: set({ county: '', mapInd: 'MAL-09' }),
        title: 'August 2026 is a thin month in KHIS',
        text: 'About 7 in 10 of the usual facilities reported. Counts that include August read low, so their change is not shown.' }
    ];

    const withBand = IND.filter((i) => i.green != null);
    const cnt = { good: 0, watch: 0, poor: 0 };
    withBand.forEach((i) => { cnt[band(i, nat(i))]++; });
    const span = win === '12' ? 'twelve months' : 'three months';
    const summary = 'In the ' + span + ' to October 2026, ' + cnt.good + ' of the ' + withBand.length + ' RMNCAH-N indicators with a band ' + (cnt.good === 1 ? 'is' : 'are') + ' within green nationally, ' + cnt.watch + ' ' + (cnt.watch === 1 ? 'is' : 'are') + ' on watch and ' + cnt.poor + ' ' + (cnt.poor === 1 ? 'needs' : 'need') + ' attention. Malaria made up ' + fmt(i15, nat(i15)) + ' of outpatient visits in the ' + span + ' to September 2026' + (win === '12' ? '.' : ', down from 8.3% a year earlier.') + ' Four signals are worth a look.';

    const pill = (on, dark) => (dark
      ? { bg: on ? '#ffffff' : 'transparent', fg: on ? '#10213d' : '#ffffff', bd: on ? '#ffffff' : '#7f93b3' }
      : { bg: on ? INK : '#ffffff', fg: on ? '#ffffff' : INK, bd: on ? INK : '#b9c6d8' });

    return {
      wins: [['3', 'Latest 3 months'], ['12', 'Last 12 months']].map((w) => Object.assign({ label: w[1], on: win === w[0], pick: set({ win: w[0] }) }, pill(win === w[0], true))),
      rmn: IND.filter((i) => i.prog === 'rmn').map(tileOf),
      mal: IND.filter((i) => i.prog === 'mal').map(tileOf),
      rmnPeriod: rmnPeriod,
      malPeriod: malPeriod,
      signals: signals,
      signalCount: 'Four signals from the latest load',
      summary: summary,
      briefDate: '9 December 2026',
      m: m,
      mapPills: IND.filter((i) => i.map).map((i) => Object.assign({ label: i.short, on: i.code === mi.code, pick: set({ mapInd: i.code }) }, pill(i.code === mi.code, false))),
      mapTitle: mi.name,
      mapSub: (mi.prog === 'rmn' ? rmnPeriod : malPeriod) + (banded ? ' · shaded by band' : ' · darker is higher') + ' · illustrative values',
      legend: legend,
      top: top.map(rowOf),
      bottom: bottom.map(rowOf),
      topTitle: topTitle,
      bottomTitle: bottomTitle,
      areaKind: county ? 'County' : 'National',
      areaName: county ? county + ' County' : 'Kenya',
      areaHint: county ? 'This county beside the national figure. Mortality is shown nationally only, because one death can move a county rate.' : 'Select a county on the map, in a ranking or in a signal to set it beside Kenya.',
      areaRows: areaRows,
      hasCounty: !!county,
      reset: set({ county: '' }),
      countyChips: NAMES.slice().sort().map((n) => ({ name: n, pick: set({ county: n }), bg: n === county ? '#e6effb' : '#ffffff' }))
    };
  }
}
