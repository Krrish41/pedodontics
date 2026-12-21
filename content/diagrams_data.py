# -*- coding: utf-8 -*-
"""
Original inline SVG schematics, intuitive analogies, and active-recall flashcards
for Pedodontics Pro. Zero textbook images or Unicode emojis.
Coverage: Section 10 (Pediatric Endodontics), Chapters 54 and 55.
"""

_SVG_OPEN = '<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; font-family:\'Plus Jakarta Sans\',sans-serif; background:#0b1329; border-radius:12px;">'

_TITLE = '<text x="{x}" y="32" fill="#fb7185" font-size="15" font-weight="700" text-anchor="middle">{t}</text>'


def _svg_ch54_ipc_layers():
    return (_SVG_OPEN.format(w=820, h=470) + _TITLE.format(x=410, t="INDIRECT PULP CAPPING: LAYERS OF CARIOUS DENTIN (TPD p639-641)") + '''
            <rect x="24" y="50" width="420" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <path d="M70 140 Q60 90 110 80 Q170 70 234 80 Q300 70 360 80 Q410 90 400 140 L392 250 Q360 280 320 262 L330 420 L290 420 L262 290 L210 290 L182 420 L142 420 L152 262 Q112 280 80 250 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/>
            <path d="M150 200 Q160 150 234 145 Q310 150 322 200 L300 250 L172 250 Z" fill="#7f1d1d" stroke="#fca5a5" stroke-width="1.5"/>
            <text x="236" y="236" fill="#fecaca" font-size="11" text-anchor="middle">PULP</text>
            <rect x="160" y="100" width="150" height="20" fill="#78350f" stroke="#fbbf24" stroke-width="1"/>
            <rect x="160" y="120" width="150" height="14" fill="#a16207"/>
            <rect x="160" y="134" width="150" height="10" fill="#ca8a04"/>
            <rect x="140" y="86" width="190" height="14" fill="#64748b" stroke="#cbd5e1" stroke-width="1"/>
            <path d="M180 160 Q236 150 290 160" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="5,3"/>
            <text x="236" y="76" fill="#cbd5e1" font-size="10" text-anchor="middle">Restoration over reinforced ZOE / GIC base</text>

            <rect x="460" y="50" width="336" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="628" y="74" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">LAYERS (outer to inner)</text>
            <rect x="478" y="90" width="18" height="18" fill="#78350f"/>
            <text x="504" y="104" fill="#e2e8f0" font-size="11">Outer: necrotic, soft, brown - teeming</text>
            <text x="504" y="118" fill="#94a3b8" font-size="10">with bacteria, not painful - REMOVE</text>
            <rect x="478" y="134" width="18" height="18" fill="#a16207"/>
            <text x="504" y="148" fill="#e2e8f0" font-size="11">Middle: firm leathery, discolored -</text>
            <text x="504" y="162" fill="#94a3b8" font-size="10">fewer bacteria, painful to remove</text>
            <rect x="478" y="178" width="18" height="18" fill="#ca8a04"/>
            <text x="504" y="192" fill="#e2e8f0" font-size="11">Inner: hard, discolored - minimal</text>
            <text x="504" y="206" fill="#94a3b8" font-size="10">bacteria - RETAIN (affected dentin)</text>
            <line x1="478" y1="226" x2="500" y2="226" stroke="#34d399" stroke-width="3" stroke-dasharray="5,3"/>
            <text x="504" y="230" fill="#34d399" font-size="11">Reparative (tertiary) dentin forming</text>
            <text x="628" y="268" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">SEQUELAE (TPD p642)</text>
            <text x="478" y="292" fill="#e2e8f0" font-size="10.5">1. Cellular fibrillar dentin - first 2 months</text>
            <text x="478" y="312" fill="#e2e8f0" font-size="10.5">2. Globular dentin - 3 months</text>
            <text x="478" y="332" fill="#e2e8f0" font-size="10.5">3. Tubular (uniform mineralized) dentin</text>
            <text x="478" y="356" fill="#fbbf24" font-size="10.5">1/5th begins in less than 30 days</text>
            <text x="478" y="376" fill="#fbbf24" font-size="10.5">0.1 mm formed after 3 months</text>
            <text x="478" y="404" fill="#94a3b8" font-size="10">Objectives (Eidelman 1965): arrest caries,</text>
            <text x="478" y="420" fill="#94a3b8" font-size="10">sclerosis, tertiary dentin, remineralization</text>
            <text x="478" y="440" fill="#94a3b8" font-size="10">Re-entry (two-appointment): 6 to 8 weeks</text>
        </svg>''')


def _svg_ch54_dpc():
    zones = [("Necrotic zone", "#7f1d1d"), ("Calcified bridge (osteodentin)", "#e2e8f0"),
             ("Odontoblasts", "#fbbf24"), ("Normal fibroblasts", "#fb7185"), ("Normal pulp", "#9f1239")]
    parts = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="DIRECT PULP CAPPING AND HEALING ZONES (TPD p642-643)"), '''
            <rect x="24" y="50" width="360" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <path d="M60 130 Q52 80 100 72 Q150 64 204 72 Q260 64 310 72 Q352 80 344 130 L336 230 Q306 256 270 240 L280 420 L244 420 L222 270 L182 270 L160 420 L124 420 L134 240 Q98 256 68 230 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/>
            <path d="M130 190 Q140 140 204 136 Q270 140 280 190 L262 236 L146 236 Z" fill="#9f1239" stroke="#fda4af" stroke-width="1.5"/>
            <circle cx="204" cy="137" r="5" fill="#fef2f2"/>
            <rect x="150" y="112" width="108" height="20" rx="4" fill="#f1f5f9"/>
            <text x="204" y="126" fill="#0f172a" font-size="10" font-weight="700" text-anchor="middle">Ca(OH)2</text>
            <rect x="130" y="92" width="148" height="20" fill="#475569"/>
            <text x="204" y="106" fill="#e2e8f0" font-size="10" text-anchor="middle">Base</text>
            <rect x="118" y="76" width="172" height="16" fill="#64748b"/>
            <text x="204" y="88" fill="#e2e8f0" font-size="9.5" text-anchor="middle">Restoration (good marginal seal)</text>
            <line x1="209" y1="137" x2="330" y2="160" stroke="#fbbf24" stroke-width="1.2"/>
            <text x="300" y="176" fill="#fbbf24" font-size="10">Pin point exposure</text>
            <text x="300" y="190" fill="#fbbf24" font-size="10">(less than 1 mm)</text>
            <rect x="400" y="50" width="396" height="230" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="598" y="74" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">ZONES FROM MATERIAL INWARD (Fig. 54.2)</text>''']
    for i, (name, col) in enumerate(zones):
        y = 90 + i * 36
        parts.append(f'''
            <rect x="420" y="{y}" width="120" height="30" fill="{col}" stroke="#334155"/>
            <text x="556" y="{y + 20}" fill="#e2e8f0" font-size="11">{name}</text>''')
    parts.append('''
            <rect x="400" y="292" width="396" height="158" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="598" y="314" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">GLASS AND ZANDER (1949) TIME LINE</text>
            <line x1="430" y1="350" x2="770" y2="350" stroke="#94a3b8" stroke-width="2"/>
            <circle cx="440" cy="350" r="6" fill="#f43f5e"/><circle cx="550" cy="350" r="6" fill="#f43f5e"/>
            <circle cx="660" cy="350" r="6" fill="#f43f5e"/><circle cx="760" cy="350" r="6" fill="#f43f5e"/>
            <text x="440" y="338" fill="#e2e8f0" font-size="10.5" text-anchor="middle">24 h</text>
            <text x="550" y="338" fill="#e2e8f0" font-size="10.5" text-anchor="middle">7 days</text>
            <text x="660" y="338" fill="#e2e8f0" font-size="10.5" text-anchor="middle">14 days</text>
            <text x="760" y="338" fill="#e2e8f0" font-size="10.5" text-anchor="middle">28 days</text>
            <text x="440" y="374" fill="#94a3b8" font-size="9.5" text-anchor="middle">Basophilic</text>
            <text x="440" y="386" fill="#94a3b8" font-size="9.5" text-anchor="middle">layer</text>
            <text x="550" y="374" fill="#94a3b8" font-size="9.5" text-anchor="middle">Cellular,</text>
            <text x="550" y="386" fill="#94a3b8" font-size="9.5" text-anchor="middle">fibroblastic</text>
            <text x="660" y="374" fill="#94a3b8" font-size="9.5" text-anchor="middle">Calcified fibrous</text>
            <text x="660" y="386" fill="#94a3b8" font-size="9.5" text-anchor="middle">tissue</text>
            <text x="760" y="374" fill="#94a3b8" font-size="9.5" text-anchor="middle">New</text>
            <text x="760" y="386" fill="#94a3b8" font-size="9.5" text-anchor="middle">dentin</text>
            <text x="598" y="420" fill="#fbbf24" font-size="10.5" text-anchor="middle">Ca(OH)2 pH 11; bridge calcium comes from the blood stream</text>
            <text x="598" y="438" fill="#f87171" font-size="10.5" text-anchor="middle">Primary teeth: contraindicated (odontoclasts - internal resorption)</text>
        </svg>''')
    return "".join(parts)


def _svg_ch54_formocresol():
    return (_SVG_OPEN.format(w=820, h=470) + _TITLE.format(x=410, t="FORMOCRESOL PULPOTOMY AND FIXATION ZONES (TPD p646-648)") + '''
            <rect x="24" y="50" width="400" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <path d="M70 120 L80 80 Q224 56 368 80 L378 120 L372 168 Q340 190 300 178 L310 420 L270 420 L246 208 L202 208 L178 420 L138 420 L148 178 Q108 190 76 168 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/>
            <path d="M66 118 L76 70 Q224 44 372 70 L382 118 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.5"/>
            <text x="224" y="98" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">Stainless steel crown</text>
            <rect x="136" y="126" width="176" height="56" rx="6" fill="#e7e5e4"/>
            <text x="224" y="158" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">ZOE in pulp chamber</text>
            <rect x="152" y="182" width="22" height="16" fill="#92400e"/>
            <rect x="274" y="182" width="22" height="16" fill="#92400e"/>
            <path d="M163 198 L150 410" stroke="#fb7185" stroke-width="10" stroke-linecap="round"/>
            <path d="M285 198 L298 410" stroke="#fb7185" stroke-width="10" stroke-linecap="round"/>
            <text x="224" y="240" fill="#fbbf24" font-size="10.5" text-anchor="middle">Brown fixed stumps</text>
            <text x="224" y="256" fill="#fbbf24" font-size="10.5" text-anchor="middle">(sign of fixation)</text>
            <text x="224" y="300" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Vital radicular pulp</text>
            <text x="224" y="440" fill="#94a3b8" font-size="10" text-anchor="middle">1/5 Buckley's formocresol: 4 min (TPD) / 5 min (TOP)</text>

            <rect x="440" y="50" width="356" height="250" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="618" y="74" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">ZONES AT 7 TO 14 DAYS</text>
            <rect x="470" y="90" width="80" height="44" fill="#be185d"/>
            <text x="562" y="110" fill="#e2e8f0" font-size="11">Broad eosinophilic (acidophilic)</text>
            <text x="562" y="124" fill="#94a3b8" font-size="10">zone of fixation</text>
            <rect x="470" y="134" width="80" height="44" fill="#f9a8d4"/>
            <text x="562" y="154" fill="#e2e8f0" font-size="11">Broad pale-staining zone</text>
            <text x="562" y="168" fill="#94a3b8" font-size="10">of atrophy</text>
            <rect x="470" y="178" width="80" height="44" fill="#7c3aed"/>
            <text x="562" y="198" fill="#e2e8f0" font-size="11">Broad zone of inflammation</text>
            <text x="562" y="212" fill="#94a3b8" font-size="10">extending apically</text>
            <rect x="470" y="222" width="80" height="44" fill="#9f1239"/>
            <text x="562" y="248" fill="#e2e8f0" font-size="11">Normal pulp</text>
            <text x="618" y="288" fill="#fbbf24" font-size="10.5" text-anchor="middle">1 year: zones move apically; only acidophilic zone left</text>

            <rect x="440" y="312" width="356" height="138" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="618" y="334" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">BUCKLEY'S FORMULA (1904)</text>
            <text x="470" y="360" fill="#e2e8f0" font-size="11">Cresol 35%</text>
            <text x="630" y="360" fill="#e2e8f0" font-size="11">Glycerol 15%</text>
            <text x="470" y="382" fill="#e2e8f0" font-size="11">Formaldehyde 19%</text>
            <text x="630" y="382" fill="#e2e8f0" font-size="11">Water 31%</text>
            <text x="618" y="410" fill="#94a3b8" font-size="10" text-anchor="middle">1/5 strength: 30 mL formocresol + 120 mL diluent</text>
            <text x="618" y="426" fill="#94a3b8" font-size="10" text-anchor="middle">(diluent = 3 parts glycerine + 1 part water)</text>
        </svg>''')


def _svg_ch54_agent_map():
    cats = [
        ("DEVITALIZATION", "#be123c", ["Formocresol: 1/5 Buckley, 4-5 min", "Electrosurgery: 40%, 1 s arc, 5 s cool", "Laser: Nd:YAG 20 Hz", "Two stage: Gysi, Easlick's, paraform", "  - sealed 1 to 2 weeks"]),
        ("PRESERVATION", "#0e7490", ["Glutaraldehyde 2-5% (Kopel 1979)", "  - 90 percent gone in 3 days", "Ferric sulfate 15.5%", "  - metal-protein clot (Ranly)", "ZOE"]),
        ("REGENERATION", "#15803d", ["Ca(OH)2 - dentin bridge", "MTA - pH 10.2 to 12.5, 70 MPa", "BMP (Urist 1965), osteogenic protein", "Enriched collagen, freeze dried bone", "Lyophilized platelet, EMD"]),
        ("MORTAL (NONVITAL)", "#6d28d9", ["Beechwood cresol / formocresol", "Sealed 1 to 2 weeks", "Antiseptic paste in chamber", "Stainless steel crown", "Now: pulpectomy preferred"]),
    ]
    parts = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="PULPOTOMY AGENTS BY TREATMENT OBJECTIVE (TPD p645; TOP p348-349)"), '''
            <rect x="300" y="48" width="220" height="40" rx="8" fill="#4c0519" stroke="#f43f5e" stroke-width="1.5"/>
            <text x="410" y="66" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">CORONAL PULP AMPUTATED</text>
            <text x="410" y="81" fill="#fecdd3" font-size="10" text-anchor="middle">Bleeding stops within 5 minutes?</text>''']
    for i, (name, col, items) in enumerate(cats):
        x = 24 + i * 196
        parts.append(f'''
            <line x1="410" y1="88" x2="{x + 92}" y2="112" stroke="#64748b" stroke-width="1.5"/>
            <g transform="translate({x},112)">
                <rect width="184" height="330" fill="#101a33" stroke="{col}" stroke-width="1.8" rx="8"/>
                <rect width="184" height="30" fill="{col}" rx="8"/>
                <text x="92" y="20" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">{name}</text>''')
        for j, it in enumerate(items):
            parts.append(f'''
                <text x="10" y="{58 + j * 26}" fill="#e2e8f0" font-size="10">{it}</text>''')
        parts.append('''
            </g>''')
    parts.append('''
            <text x="410" y="460" fill="#94a3b8" font-size="10" text-anchor="middle">Dark, sluggish, uncontrollable bleeding from canal orifices = pulpectomy, not pulpotomy</text>
        </svg>''')
    return "".join(parts)


def _svg_ch54_cvek_apexogenesis():
    return (_SVG_OPEN.format(w=820, h=470) + _TITLE.format(x=410, t="CVEK PARTIAL PULPOTOMY AND APEXOGENESIS (TPD p651, p654; AAPD p6)") + '''
            <rect x="24" y="50" width="380" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="214" y="74" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">AT TREATMENT</text>
            <path d="M150 110 L170 96 L262 96 L276 120 L270 200 L262 420 L250 430 L178 430 L166 420 L158 200 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/>
            <path d="M150 110 L196 150 L170 96 Z" fill="#0b1329" stroke="#f87171" stroke-width="1.5"/>
            <text x="120" y="104" fill="#f87171" font-size="10" text-anchor="end">Fracture</text>
            <path d="M196 156 L234 156 L240 420 L190 420 Z" fill="#9f1239"/>
            <rect x="196" y="140" width="38" height="16" fill="#f1f5f9"/>
            <text x="300" y="152" fill="#e2e8f0" font-size="10">Ca(OH)2 / MTA</text>
            <line x1="236" y1="148" x2="296" y2="148" stroke="#94a3b8"/>
            <rect x="196" y="156" width="38" height="10" fill="#fbbf24" opacity="0.8"/>
            <text x="300" y="176" fill="#fbbf24" font-size="10">1-3 mm pulp removed</text>
            <line x1="236" y1="162" x2="296" y2="172" stroke="#94a3b8"/>
            <text x="300" y="214" fill="#e2e8f0" font-size="10">Vital radicular pulp</text>
            <text x="214" y="446" fill="#94a3b8" font-size="10" text-anchor="middle">Open apex, thin divergent walls</text>

            <rect x="416" y="50" width="380" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="606" y="74" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">FOLLOW-UP</text>
            <path d="M542 110 L562 96 L654 96 L668 120 L662 200 L640 410 Q606 440 572 410 L550 200 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/>
            <rect x="584" y="138" width="44" height="10" fill="#e2e8f0"/>
            <text x="700" y="146" fill="#e2e8f0" font-size="10">Dentin bridge</text>
            <line x1="630" y1="143" x2="696" y2="143" stroke="#94a3b8"/>
            <path d="M588 150 L626 150 L614 400 L598 400 Z" fill="#9f1239"/>
            <text x="700" y="300" fill="#34d399" font-size="10">Walls thicken</text>
            <text x="700" y="410" fill="#34d399" font-size="10">Apex closes</text>
            <line x1="640" y1="406" x2="696" y2="406" stroke="#34d399"/>
            <text x="606" y="446" fill="#94a3b8" font-size="10" text-anchor="middle">RCT only after root development completes</text>
        </svg>''')


def _svg_ch55_pulpectomy():
    panels = [
        ("1. ACCESS AND EXTIRPATION", "Deroof chamber; broach removes pulp", "Do not grind the thin pulpal floor"),
        ("2. CLEANING AND SHAPING", "File 2-3 mm short of radiographic apex", "Minimum size 30-35; NaOCl, RC-prep"),
        ("3. OBTURATION", "Resorbable paste; chamber sealed", "Stainless steel crown; recall 1 week"),
    ]
    parts = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="PULPECTOMY IN A PRIMARY MOLAR (TPD p658-661; TOP p357-360)")]
    for i, (head, l1, l2) in enumerate(panels):
        x = 24 + i * 262
        parts.append(f'''
            <g transform="translate({x},50)">
                <rect width="250" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
                <rect width="250" height="28" fill="#9f1239" rx="8"/>
                <text x="125" y="19" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">{head}</text>
                <path d="M30 90 Q24 60 60 54 Q125 44 190 54 Q226 60 220 90 L214 140 Q196 156 176 150 L190 300 Q180 316 168 300 L144 176 L106 176 L82 300 Q70 316 60 300 L74 150 Q54 156 36 140 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/>
                <ellipse cx="125" cy="330" rx="40" ry="22" fill="#1e293b" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4,3"/>
                <text x="125" y="334" fill="#94a3b8" font-size="9.5" text-anchor="middle">Successor bud</text>
                <text x="125" y="372" fill="#e2e8f0" font-size="10.5" text-anchor="middle">{l1}</text>
                <text x="125" y="390" fill="#fbbf24" font-size="10" text-anchor="middle">{l2}</text>''')
        if i == 0:
            parts.append('''
                <rect x="82" y="96" width="86" height="34" fill="#0b1329" stroke="#f87171"/>
                <path d="M96 176 L80 290" stroke="#9f1239" stroke-width="8"/>
                <path d="M154 176 L176 290" stroke="#9f1239" stroke-width="8"/>
                <line x1="150" y1="60" x2="168" y2="250" stroke="#e2e8f0" stroke-width="2"/>
                <text x="200" y="110" fill="#e2e8f0" font-size="9.5">Broach</text>''')
        elif i == 1:
            parts.append('''
                <rect x="82" y="96" width="86" height="34" fill="#0b1329" stroke="#f87171"/>
                <path d="M96 176 L84 272" stroke="#475569" stroke-width="8"/>
                <path d="M154 176 L170 272" stroke="#475569" stroke-width="8"/>
                <line x1="150" y1="60" x2="168" y2="272" stroke="#fbbf24" stroke-width="2.5"/>
                <line x1="150" y1="272" x2="200" y2="272" stroke="#fbbf24" stroke-dasharray="3,3"/>
                <line x1="150" y1="298" x2="200" y2="298" stroke="#94a3b8" stroke-dasharray="3,3"/>
                <text x="206" y="290" fill="#fbbf24" font-size="9.5">2-3 mm</text>''')
        else:
            parts.append('''
                <path d="M26 92 L32 52 Q125 36 218 52 L224 92 Z" fill="#94a3b8"/>
                <rect x="82" y="96" width="86" height="34" fill="#e7e5e4"/>
                <path d="M96 176 L84 272" stroke="#fde68a" stroke-width="8"/>
                <path d="M154 176 L170 272" stroke="#fde68a" stroke-width="8"/>
                <text x="125" y="118" fill="#0f172a" font-size="9.5" text-anchor="middle">Seal</text>''')
        parts.append('''
            </g>''')
    parts.append('''
        </svg>''')
    return "".join(parts)


def _svg_ch55_obturation():
    methods = [
        ("PRESSURE SYRINGE", "Greenberg; Spedding and Krakow 1965", "Needle 1 mm short; withdraw 3 mm", "per quarter turn"),
        ("LENTULOSPIRAL", "Kopel 1970", "Rotated to predetermined length;", "add paste until filled"),
        ("INCREMENTAL (PLUGGER)", "Gould 1972", "Thick mix shaped like a flame,", "tapped apically with plugger"),
        ("TUBERCULIN SYRINGE", "Aylord and Johnson 1987", "26 gauge, 3/8 inch needle;", "slow finger pressure"),
    ]
    parts = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="OBTURATION TECHNIQUES FOR PRIMARY TEETH (TPD p661-662)")]
    for i, (name, who, l1, l2) in enumerate(methods):
        x = 24 + (i % 2) * 392
        y = 50 + (i // 2) * 206
        parts.append(f'''
            <g transform="translate({x},{y})">
                <rect width="380" height="194" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
                <text x="250" y="30" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">{name}</text>
                <text x="250" y="52" fill="#94a3b8" font-size="10" text-anchor="middle">{who}</text>
                <text x="250" y="96" fill="#e2e8f0" font-size="10.5" text-anchor="middle">{l1}</text>
                <text x="250" y="114" fill="#e2e8f0" font-size="10.5" text-anchor="middle">{l2}</text>
                <path d="M40 30 L80 30 L74 170 Q60 184 46 170 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="1.8"/>
                <path d="M52 40 L68 40 L64 150 L56 150 Z" fill="#fde68a"/>''')
        if i == 0:
            parts.append('''
                <rect x="54" y="0" width="12" height="20" fill="#94a3b8"/>
                <line x1="60" y1="20" x2="60" y2="140" stroke="#cbd5e1" stroke-width="2"/>''')
        elif i == 1:
            parts.append('''
                <path d="M60 10 L60 30 Q54 40 66 50 Q54 60 66 70 Q54 80 66 90 Q54 100 66 110 Q54 120 60 130" fill="none" stroke="#fbbf24" stroke-width="2"/>''')
        elif i == 2:
            parts.append('''
                <rect x="54" y="0" width="12" height="40" fill="#94a3b8"/>
                <path d="M56 100 Q60 80 64 100 Q60 120 56 100 Z" fill="#f59e0b"/>''')
        else:
            parts.append('''
                <rect x="48" y="0" width="24" height="16" fill="#94a3b8"/>
                <line x1="60" y1="16" x2="60" y2="120" stroke="#cbd5e1" stroke-width="1.5"/>''')
        parts.append('''
                <text x="250" y="160" fill="#fbbf24" font-size="10" text-anchor="middle">Prevent extrusion; check by radiograph</text>
            </g>''')
    parts.append('''
        </svg>''')
    return "".join(parts)


def _svg_ch55_apexification():
    return (_SVG_OPEN.format(w=820, h=470) + _TITLE.format(x=410, t="APEXIFICATION: CALCIUM HYDROXIDE VERSUS MTA APICAL PLUG (TPD p665-666)") + '''
            <rect x="24" y="50" width="380" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="214" y="74" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">A. CALCIUM HYDROXIDE</text>
            <path d="M150 96 L278 96 L272 200 L286 410 L262 410 L240 220 L188 220 L166 410 L142 410 L156 200 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/>
            <path d="M192 110 L236 110 L256 380 L172 380 Z" fill="#f1f5f9"/>
            <text x="214" y="250" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">Ca(OH)2</text>
            <text x="214" y="266" fill="#0f172a" font-size="9.5" text-anchor="middle">+ BaSO4</text>
            <path d="M166 406 Q214 392 262 406" fill="none" stroke="#34d399" stroke-width="4"/>
            <text x="300" y="392" fill="#94a3b8" font-size="9.5">2 mm short</text>
            <text x="214" y="432" fill="#34d399" font-size="10" text-anchor="middle">Calcific barrier: re-enter after 6-24 months</text>

            <rect x="416" y="50" width="380" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="606" y="74" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">B. MTA APICAL PLUG</text>
            <path d="M542 96 L670 96 L664 200 L678 410 L654 410 L632 220 L580 220 L558 410 L534 410 L548 200 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/>
            <path d="M584 110 L628 110 L644 340 L568 340 Z" fill="#fb7185"/>
            <text x="606" y="230" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">Gutta percha</text>
            <path d="M568 340 L644 340 L654 408 L558 408 Z" fill="#cbd5e1"/>
            <text x="606" y="380" fill="#0f172a" font-size="11" font-weight="700" text-anchor="middle">MTA 3-4 mm</text>
            <text x="606" y="432" fill="#34d399" font-size="10" text-anchor="middle">Hardening checked after 2 days; recall 3-6 months</text>
            <text x="410" y="462" fill="#94a3b8" font-size="10" text-anchor="middle">Thin divergent (blunderbuss) walls remain - fracture risk</text>
        </svg>''')


def generate_svg_schematic(ch_id, title=""):
    """Return an original inline SVG schematic by topic ID, or an empty string if unknown."""
    if "pulp_ch54_indirect_pulp_capping" in ch_id:
        return _svg_ch54_ipc_layers()
    if "pulp_ch54_direct_pulp_capping" in ch_id:
        return _svg_ch54_dpc()
    if "pulp_ch54_pulpotomy_formocresol" in ch_id:
        return _svg_ch54_formocresol()
    if "pulp_ch54_other_pulpotomy_techniques" in ch_id:
        return _svg_ch54_agent_map()
    if "pulp_ch54_current_concepts_cvek_apexogenesis" in ch_id:
        return _svg_ch54_cvek_apexogenesis()
    if "pulp_ch55_pulpectomy_primary_teeth" in ch_id:
        return _svg_ch55_pulpectomy()
    if "pulp_ch55_obturation_materials" in ch_id:
        return _svg_ch55_obturation()
    if "pulp_ch55_apexification" in ch_id:
        return _svg_ch55_apexification()
    return ""


LAYMAN_ANALOGIES = {
    "pulp_ch54_indirect_pulp_capping": {
        "title": "Scraping Rot Off a Wooden Beam",
        "analogy": "Think of a beam with surface rot: you scrape away the soft, crumbling, rotten outer layer, but stop when the wood is merely stained yet firm, because digging further would go straight through. Seal it with varnish and the sound wood underneath hardens and strengthens itself over the following weeks."
    },
    "pulp_ch54_direct_pulp_capping": {
        "title": "A Plaster Over a Pin Prick",
        "analogy": "A tiny clean prick in healthy skin heals under a clean dressing because the tissue around it is strong. A direct pulp cap is that dressing on a pin-point opening into a healthy pulp; but in a baby tooth the tissue is primed to dissolve rather than repair, so the dressing tends to provoke resorption instead of healing."
    },
    "pulp_ch54_pulpotomy_formocresol": {
        "title": "Amputating a Diseased Branch",
        "analogy": "A gardener cuts off the infected top branch of a plant and seals the cut so the healthy trunk below survives. Pulpotomy removes the infected crown pulp and treats the cut stumps; formocresol acts like a preservative that fixes the cut surface so it cannot rot further."
    },
    "pulp_ch54_other_pulpotomy_techniques": {
        "title": "Different Ways to Seal a Cut Stump",
        "analogy": "You can pickle the stump (formocresol), lightly varnish only its surface (glutaraldehyde), press a clotting sponge on it (ferric sulfate), or cauterize it with heat (electrosurgery and laser). The newer choices all aim to disturb the living tissue below as little as possible."
    },
    "pulp_ch54_current_concepts_cvek_apexogenesis": {
        "title": "Letting a Sapling Finish Growing",
        "analogy": "A young tree with a damaged crown can still grow its roots if you trim only the damaged part and protect the rest. Cvek pulpotomy and apexogenesis trim just the injured pulp so the living tissue can keep building the root longer and its walls thicker."
    },
    "pulp_ch55_pulpectomy_primary_teeth": {
        "title": "Cleaning a Tangle of Old Pipes",
        "analogy": "A primary molar's canals are like a tangle of thin, branching old pipes that are already being dismantled from below. You cannot scrub every branch, so you flush them with a strong cleaner, stop well short of the crumbling end, and fill them with a material that will dissolve away when the pipes are removed."
    },
    "pulp_ch55_obturation_materials": {
        "title": "Temporary Filler in a Wall Due for Demolition",
        "analogy": "If a wall is going to be knocked down for a new one, you patch its holes with a soft filler that crumbles away with it, never with steel rods that would block the new wall. Primary root fillings must likewise resorb with the root and spare the permanent tooth waiting underneath, which is why gutta percha is not used."
    },
    "pulp_ch55_apexification": {
        "title": "Building a Stop at the End of a Wide Pipe",
        "analogy": "A wide, open-ended pipe cannot hold a plug pushed from above because nothing stops it falling through. Apexification first builds a hard shelf at the open end - slowly with calcium hydroxide, or at once with an MTA plug - so the filling can then be packed firmly against it."
    },
}

FLASHCARDS = {
    "pulp_ch54_indirect_pulp_capping": [
        {"q": "Define indirect pulp capping (Ingle).", "a": "A procedure where a small amount of carious dentin is retained in deep areas of the cavity to avoid pulp exposure, followed by a suitable medicament and restorative material that seals off the carious dentin and encourages pulp recovery (TPD p639)."},
        {"q": "Eidelman's (1965) objectives of IPC?", "a": "Arrest the carious process, promote dentin sclerosis, stimulate tertiary dentin, remineralize carious dentin (TPD p639)."},
        {"q": "Re-entry interval in two-appointment IPC?", "a": "6 to 8 weeks (TPD p641; TOP p345)."},
        {"q": "Three dentin types formed after IPC?", "a": "Cellular fibrillar (first 2 months), globular (3 months), tubular dentin; 0.1 mm at 3 months (TPD p642)."},
        {"q": "Stain for infected dentin?", "a": "0.5% fuschin or 1.0% acid red in 0.2% propylene glycol (TOP p345)."}
    ],
    "pulp_ch54_direct_pulp_capping": [
        {"q": "Define direct pulp capping (Kopel 1992).", "a": "Placement of a medicament or nonmedicated material on a pulp exposed while excavating the last portions of deep dentinal caries or as a result of trauma (TPD p642)."},
        {"q": "Dycal base and catalyst composition?", "a": "Base (brown): titanium dioxide in glycol salicylate. Catalyst (white): calcium hydroxide and zinc oxide in ethyl toluene sulfonamide (TPD p642)."},
        {"q": "Glass and Zander (1949) - 28 days?", "a": "Zone of new dentin (TPD p642)."},
        {"q": "Why is DPC contraindicated in primary teeth?", "a": "More odontoclasts than odontoblasts; capping triggers internal resorption; abundant blood supply and poor localization of infection (TPD p645)."},
        {"q": "Source of calcium in the dentin bridge?", "a": "The blood stream, not the calcium hydroxide (TOP p348)."}
    ],
    "pulp_ch54_pulpotomy_formocresol": [
        {"q": "Define pulpotomy (Finn 1995).", "a": "Complete removal of the coronal portion of the dental pulp, followed by a suitable dressing or medicament that will promote healing and preserve vitality (TPD p645)."},
        {"q": "Buckley's formula?", "a": "Cresol 35%, glycerol 15%, formaldehyde 19%, water 31% (TPD p647)."},
        {"q": "Current formocresol application time?", "a": "4 minutes (TPD p646); 5 minutes in TOP (p351); 1 minute suggested by Garcia Godoy (TOP p352)."},
        {"q": "Sign of adequate fixation?", "a": "Brownish discoloration of the pellet and pulp stump (TPD p647)."},
        {"q": "Bleeding must stop within?", "a": "Five minutes (Heilig 1984, Waterhouse 2000) (TPD p646)."}
    ],
    "pulp_ch54_other_pulpotomy_techniques": [
        {"q": "Three two-visit devitalizing pastes?", "a": "Gysi Triopaste, Easlick's paraformaldehyde paste, paraform devitalizing paste (TPD p649)."},
        {"q": "Glutaraldehyde concentration and elimination?", "a": "2 to 5% (TOP p354); 90 percent gone in 3 days (TPD p650)."},
        {"q": "Ferric sulfate concentration and action?", "a": "15.5%; agglutinated blood proteins plug capillary orifices, metal-protein clot (TPD p650)."},
        {"q": "Electrosurgery settings?", "a": "Hyfrecator 40% power, 705A electrode 1-2 mm above stump, 1 s arc, 5 s cool-down (TPD p650)."},
        {"q": "Mortal pulpotomy medicament?", "a": "Beechwood cresol sealed 1 to 2 weeks (TPD p651; TOP p352)."}
    ],
    "pulp_ch54_current_concepts_cvek_apexogenesis": [
        {"q": "MTA pH and strength?", "a": "Initial pH 10.2, set 12.5; compressive strength 70 MPa (TPD p652)."},
        {"q": "Growth factors in lyophilized platelet?", "a": "TGF, PDGF, BMPs, IGF (TPD p652)."},
        {"q": "Who proposed Cvek's pulpotomy?", "a": "Mejare and Cvek in 1978 (TPD p651)."},
        {"q": "Define apexogenesis.", "a": "Treatment of a vital pulp by capping or pulpotomy to permit continued root growth and closure of the open apex (TPD p654)."},
        {"q": "AAPD partial pulpotomy depth?", "a": "1 mm to 3 mm or deeper; calcium silicate at least 1.5 mm thick (AAPD p6)."}
    ],
    "pulp_ch55_pulpectomy_primary_teeth": [
        {"q": "Define pulpectomy (Mathewson 1995).", "a": "Complete removal of the necrotic pulp from the root canals of primary teeth and filling them with an inert resorbable material so as to maintain the tooth in the dental arch (TPD p657)."},
        {"q": "Who gave indications for multiple visit pulpectomy?", "a": "Paterson and Curzon, 1992 (TPD p660)."},
        {"q": "Interval between pulpectomy appointments?", "a": "5 to 7 days (TPD p661)."},
        {"q": "Working length in primary teeth?", "a": "2 or 3 mm short of the radiographic root length; minimum file size 30 to 35 (TOP p360)."},
        {"q": "When is LSTR preferred to pulpectomy?", "a": "When the tooth is to be maintained for less than 12 months and exhibits root resorption (AAPD p5)."}
    ],
    "pulp_ch55_obturation_materials": [
        {"q": "Who gave ideal requirements of primary root canal filling material?", "a": "Castagnola (TPD p661)."},
        {"q": "Pressure syringe technique?", "a": "Needle 1 mm short of apex, withdrawn 3 mm per quarter turn; Spedding and Krakow 1965 (TPD p661)."},
        {"q": "Lentulospiral technique by?", "a": "Kopel, 1970 (TPD p662)."},
        {"q": "KRI paste composition?", "a": "Iodoform 80.8%, camphor 4.86%, parachlorophenol 2.025%, menthol 1.215% (TOP p361)."},
        {"q": "Why no gutta percha in primary teeth?", "a": "It is not resorbable (TOP p361)."}
    ],
    "pulp_ch55_apexification": [
        {"q": "Define apexification (Cohen).", "a": "A method to induce development of the root apex of an immature pulpless tooth by formation of osteocementum/bone like tissue (TPD p664)."},
        {"q": "Ca(OH)2 placement in apexification?", "a": "2 mm short of the radiographic apex; barium sulfate for radiopacity; re-entry after 6-24 months (TPD p665)."},
        {"q": "Frank's criteria?", "a": "Apex closed with minimum canal recession; closed with no change in root space; radiographic calcific bridge; no radiographic closure but definite stop on instrumentation (TPD p666)."},
        {"q": "Which file tests the apical barrier?", "a": "Size 35 file (TOP p367)."},
        {"q": "MTA apical plug depth and check?", "a": "Apical 3 to 4 mm; hardening checked after 2 days; recall 3-6 months (TPD p666)."}
    ],
}
