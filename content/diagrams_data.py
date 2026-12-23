# -*- coding: utf-8 -*-
"""
Original inline SVG schematics, intuitive analogies, and active-recall flashcards
for Pedodontics Pro. Zero textbook images or Unicode emojis.
Coverage: Section 5 (Behavioral Pedodontics), Chapters 18 to 20; Section 10 (Pediatric Endodontics), Chapters 54 and 55; Section 12, Chapters 63 and 65.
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


def _incisor(x, y, s=1.0, fill="#13223e"):
    """Outline of a maxillary incisor (crown up), origin at the incisal edge centre."""
    return (f'<path d="M{x-22*s} {y} Q{x} {y-6*s} {x+22*s} {y} L{x+26*s} {y+70*s} Q{x+20*s} {y+86*s} {x+14*s} {y+92*s} '
            f'L{x+6*s} {y+190*s} Q{x} {y+200*s} {x-6*s} {y+190*s} L{x-14*s} {y+92*s} Q{x-20*s} {y+86*s} {x-26*s} {y+70*s} Z" '
            f'fill="{fill}" stroke="#e2e8f0" stroke-width="2"/>'
            f'<path d="M{x-8*s} {y+40*s} Q{x} {y+30*s} {x+8*s} {y+40*s} L{x+3*s} {y+180*s} L{x-3*s} {y+180*s} Z" fill="#9f1239" opacity="0.85"/>')


def _svg_ch63_classification():
    parts = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="ELLIS AND DAVEY CLASSES AND HALLET'S FACTORS (TPD p737-740)"),
             '<rect x="24" y="50" width="440" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>']
    cols = [(90, "Class I", "Enamel only", 62), (190, "Class II", "Enamel + dentin", 92), (290, "Class III", "Pulp exposed", 118), (390, "Class VI", "Root fracture", 200)]
    for x, cls, lab, fy in cols:
        parts.append(_incisor(x, 100, 0.95))
        if cls == "Class VI":
            parts.append(f'<line x1="{x-20}" y1="{fy+40}" x2="{x+18}" y2="{fy+26}" stroke="#fbbf24" stroke-width="3"/>')
        else:
            parts.append(f'<line x1="{x-24}" y1="{fy+40}" x2="{x+4}" y2="{100}" stroke="#fbbf24" stroke-width="3"/>')
        parts.append(f'<text x="{x}" y="330" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">{cls}</text>')
        parts.append(f'<text x="{x}" y="348" fill="#e2e8f0" font-size="10.5" text-anchor="middle">{lab}</text>')
    parts.append('''
            <text x="244" y="384" fill="#94a3b8" font-size="10.5" text-anchor="middle">IV nonvital | V avulsion | VII displacement</text>
            <text x="244" y="402" fill="#94a3b8" font-size="10.5" text-anchor="middle">VIII crown en masse (TPD displacement / TOP replacement)</text>
            <text x="244" y="420" fill="#94a3b8" font-size="10.5" text-anchor="middle">IX primary teeth (Cohen: cracked tooth; Mathewson: cyclic dislocation)</text>
            <rect x="480" y="50" width="316" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="638" y="76" fill="#fda4af" font-size="12.5" font-weight="700" text-anchor="middle">HALLET (1954): EXTENT OF TRAUMA</text>
            <text x="498" y="110" fill="#fbbf24" font-size="11.5" font-weight="700">1. Energy of impact</text>
            <text x="512" y="128" fill="#e2e8f0" font-size="10.5">Energy = Mass x Velocity</text>
            <text x="512" y="144" fill="#94a3b8" font-size="10">Low velocity: supporting tissues; high: crown</text>
            <text x="498" y="178" fill="#fbbf24" font-size="11.5" font-weight="700">2. Resilience of object</text>
            <text x="512" y="196" fill="#94a3b8" font-size="10">Cushioned (lip): fewer fractures, more luxation</text>
            <text x="498" y="230" fill="#fbbf24" font-size="11.5" font-weight="700">3. Shape of object</text>
            <text x="512" y="248" fill="#94a3b8" font-size="10">Sharp: clean crown fracture</text>
            <text x="512" y="264" fill="#94a3b8" font-size="10">Blunt: luxation or root fracture</text>
            <text x="498" y="298" fill="#fbbf24" font-size="11.5" font-weight="700">4. Direction of force</text>
            <text x="512" y="316" fill="#94a3b8" font-size="10">Enamel weakest parallel to rods;</text>
            <text x="512" y="332" fill="#94a3b8" font-size="10">dentin perpendicular to tubules</text>
            <text x="638" y="380" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Upper central 37% | lower central 18%</text>
            <text x="638" y="398" fill="#e2e8f0" font-size="10.5" text-anchor="middle">lower lateral 6% | upper lateral 3%</text>
            <text x="638" y="426" fill="#94a3b8" font-size="10" text-anchor="middle">Primary: luxation | Permanent: crown fracture</text>
        </svg>''')
    return "".join(parts)


def _svg_ch63_examination():
    steps = [("ABC + cervical spine (ATLS)", "#f43f5e"), ("Neurological signs: amnesia, vomiting, drowsiness -> refer", "#fb7185"),
             ("History: when, where (tetanus), how, treated elsewhere, previous injury", "#fda4af"),
             ("Extraoral wounds, facial skeleton, lips (hidden fragments)", "#fbbf24"),
             ("Each tooth: fracture, exposure, colour, displacement, mobility", "#34d399"),
             ("Percussion: metallic = locked in bone; dull = subluxation / extrusion", "#38bdf8"),
             ("Sensibility tests (baseline; not in primary teeth - IADT)", "#a78bfa"),
             ("Radiographs: 3 periapicals + occlusal + lower incisors (IADT)", "#e2e8f0")]
    parts = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="EXAMINATION OF THE TRAUMATIZED CHILD (TPD p744-747; TOP p510-514)")]
    for i, (txt, col) in enumerate(steps):
        y = 52 + i * 51
        parts.append(f'<rect x="130" y="{y}" width="560" height="38" rx="8" fill="#101a33" stroke="{col}" stroke-width="1.6"/>')
        parts.append(f'<text x="410" y="{y + 24}" fill="#e2e8f0" font-size="12" text-anchor="middle">{i + 1}. {txt}</text>')
        if i < len(steps) - 1:
            parts.append(f'<line x1="410" y1="{y + 38}" x2="410" y2="{y + 51}" stroke="#94a3b8" stroke-width="2"/>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch63_root_fracture():
    parts = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="ROOT FRACTURE LEVELS AND MANAGEMENT (TPD p751; TOP p528; IADT 1 Table 7)"),
             '<rect x="24" y="50" width="360" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>',
             '<rect x="60" y="230" width="290" height="200" fill="#1e293b" opacity="0.7"/>',
             '<text x="330" y="446" fill="#94a3b8" font-size="10" text-anchor="end">Alveolar bone</text>',
             _incisor(204, 90, 1.25),
             '<line x1="168" y1="222" x2="240" y2="212" stroke="#fbbf24" stroke-width="3"/>',
             '<line x1="180" y1="285" x2="230" y2="292" stroke="#fb7185" stroke-width="3"/>',
             '<line x1="190" y1="340" x2="220" y2="334" stroke="#38bdf8" stroke-width="3"/>',
             '<line x1="150" y1="150" x2="258" y2="150" stroke="#cbd5e1" stroke-width="4"/>',
             '<text x="204" y="140" fill="#cbd5e1" font-size="10" text-anchor="middle">Labial wire-composite splint</text>',
             '''<rect x="400" y="50" width="396" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="598" y="80" fill="#fbbf24" font-size="12.5" font-weight="700" text-anchor="middle">CERVICAL THIRD (near gingival margin)</text>
            <text x="598" y="100" fill="#e2e8f0" font-size="10.5" text-anchor="middle">TPD: orthodontic / surgical extrusion, crown</text>
            <text x="598" y="116" fill="#e2e8f0" font-size="10.5" text-anchor="middle">TOP: root canal or extraction</text>
            <text x="598" y="132" fill="#94a3b8" font-size="10" text-anchor="middle">IADT: flexible splint up to 4 months</text>
            <text x="598" y="176" fill="#fb7185" font-size="12.5" font-weight="700" text-anchor="middle">MIDDLE THIRD</text>
            <text x="598" y="196" fill="#e2e8f0" font-size="10.5" text-anchor="middle">TPD: extraction</text>
            <text x="598" y="212" fill="#e2e8f0" font-size="10.5" text-anchor="middle">TOP: splint 2-3 months (Andreasen 1981)</text>
            <text x="598" y="228" fill="#94a3b8" font-size="10" text-anchor="middle">IADT: reposition, flexible splint 4 weeks</text>
            <text x="598" y="272" fill="#38bdf8" font-size="12.5" font-weight="700" text-anchor="middle">APICAL THIRD</text>
            <text x="598" y="292" fill="#e2e8f0" font-size="10.5" text-anchor="middle">TPD: obturate to working length +</text>
            <text x="598" y="308" fill="#e2e8f0" font-size="10.5" text-anchor="middle">apical surgery to remove fragment</text>
            <text x="598" y="324" fill="#94a3b8" font-size="10" text-anchor="middle">Best prognosis; pulp often stays vital</text>
            <text x="598" y="372" fill="#fda4af" font-size="11" text-anchor="middle">Beam within 15-20 degrees of fracture plane</text>
            <text x="598" y="392" fill="#fda4af" font-size="11" text-anchor="middle">Incidence 0.5-7% permanent, 2-4% primary</text>
            <text x="598" y="412" fill="#94a3b8" font-size="10" text-anchor="middle">Necrosis usually in the coronal fragment only (IADT)</text>
        </svg>''']
    return "".join(parts)


def _svg_ch63_luxation():
    items = [("CONCUSSION", 0, 0, "Normal position", "Tender, no mobility"),
             ("SUBLUXATION", 0, 0, "Loose, not displaced", "Sulcus bleeding"),
             ("INTRUSION", 26, 0, "Crown shorter", "Apical PDL obliterated"),
             ("EXTRUSION", -26, 0, "Crown longer", "PDL widened"),
             ("LATERAL", 0, 1, "Crown palatal, apex labial", "PDL wide / crushed")]
    parts = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="LUXATION INJURIES (TPD p752-756; IADT 1 Tables 9-13)")]
    for i, (name, dy, tilt, l1, l2) in enumerate(items):
        cx = 90 + i * 160
        parts.append(f'<rect x="{cx - 72}" y="50" width="144" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.2" rx="8"/>')
        parts.append(f'<rect x="{cx - 64}" y="170" width="128" height="200" fill="#1e293b" opacity="0.75"/>')
        parts.append(f'<line x1="{cx - 64}" y1="170" x2="{cx + 64}" y2="170" stroke="#fb7185" stroke-width="2"/>')
        g = f'<g transform="rotate({-14 if tilt else 0} {cx} 200)">' + _incisor(cx, 90 + dy, 0.85) + '</g>'
        parts.append(g)
        if i == 1:
            parts.append(f'<circle cx="{cx - 20}" cy="172" r="4" fill="#ef4444"/><circle cx="{cx + 20}" cy="172" r="4" fill="#ef4444"/>')
        parts.append(f'<text x="{cx}" y="396" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">{name}</text>')
        parts.append(f'<text x="{cx}" y="416" fill="#e2e8f0" font-size="9.5" text-anchor="middle">{l1}</text>')
        parts.append(f'<text x="{cx}" y="432" fill="#94a3b8" font-size="9.5" text-anchor="middle">{l2}</text>')
    parts.append('<text x="410" y="66" fill="#94a3b8" font-size="10" text-anchor="middle">Red line = alveolar crest; metallic percussion in intrusion and lateral luxation</text></svg>')
    return "".join(parts)


def _svg_ch63_avulsion():
    return (_SVG_OPEN.format(w=820, h=470) + _TITLE.format(x=410, t="AVULSION: DCNA 1995 ROOT PREPARATION AND HEALING TYPES (TPD p759-763)") + '''
            <rect x="24" y="50" width="470" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <rect x="170" y="62" width="180" height="32" rx="8" fill="#1e293b" stroke="#fbbf24"/>
            <text x="260" y="83" fill="#e2e8f0" font-size="11.5" text-anchor="middle">Avulsed permanent tooth</text>
            <line x1="260" y1="94" x2="90" y2="128" stroke="#94a3b8" stroke-width="1.6"/>
            <line x1="260" y1="94" x2="260" y2="128" stroke="#94a3b8" stroke-width="1.6"/>
            <line x1="260" y1="94" x2="420" y2="128" stroke="#94a3b8" stroke-width="1.6"/>
            <rect x="36" y="128" width="140" height="30" rx="6" fill="#064e3b" stroke="#34d399"/>
            <text x="106" y="148" fill="#e2e8f0" font-size="11" text-anchor="middle">Less than 20 min</text>
            <rect x="190" y="128" width="140" height="30" rx="6" fill="#78350f" stroke="#fbbf24"/>
            <text x="260" y="148" fill="#e2e8f0" font-size="11" text-anchor="middle">20 to 60 min</text>
            <rect x="344" y="128" width="140" height="30" rx="6" fill="#7f1d1d" stroke="#f87171"/>
            <text x="414" y="148" fill="#e2e8f0" font-size="11" text-anchor="middle">More than 60 min</text>
            <text x="106" y="182" fill="#e2e8f0" font-size="10" text-anchor="middle">Open apex: doxycycline</text>
            <text x="106" y="196" fill="#e2e8f0" font-size="10" text-anchor="middle">1 mg / 20 saline, 5 min</text>
            <text x="106" y="214" fill="#94a3b8" font-size="10" text-anchor="middle">Closed: rinse, replant</text>
            <text x="260" y="182" fill="#e2e8f0" font-size="10" text-anchor="middle">Soak saline / HBSS</text>
            <text x="260" y="196" fill="#e2e8f0" font-size="10" text-anchor="middle">30 min (+doxycycline</text>
            <text x="260" y="210" fill="#e2e8f0" font-size="10" text-anchor="middle">5 min)</text>
            <text x="414" y="182" fill="#e2e8f0" font-size="10" text-anchor="middle">Citric acid 5 min</text>
            <text x="414" y="196" fill="#e2e8f0" font-size="10" text-anchor="middle">2% SnF2 5 min</text>
            <text x="414" y="210" fill="#e2e8f0" font-size="10" text-anchor="middle">Doxycycline 5 min</text>
            <text x="414" y="224" fill="#e2e8f0" font-size="10" text-anchor="middle">Extraoral RCT</text>
            <rect x="60" y="250" width="400" height="34" rx="8" fill="#1e293b" stroke="#38bdf8"/>
            <text x="260" y="272" fill="#e2e8f0" font-size="11" text-anchor="middle">Replant gently; flexible splint 2 weeks (IADT, wire up to 0.4 mm)</text>
            <text x="260" y="310" fill="#fda4af" font-size="11.5" font-weight="700" text-anchor="middle">STORAGE (IADT order): milk, HBSS, saliva, saline</text>
            <text x="260" y="332" fill="#e2e8f0" font-size="10.5" text-anchor="middle">HBSS pH 7.2, 320 mOsm/kg | saline 280 | saliva 60-70</text>
            <text x="260" y="352" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Milk within 20 min, good 6 h | tap water unacceptable</text>
            <text x="260" y="384" fill="#94a3b8" font-size="10.5" text-anchor="middle">Prognosis: survival 51-89%, PDL 9-50%, pulp 4-15%</text>
            <text x="260" y="404" fill="#94a3b8" font-size="10.5" text-anchor="middle">Closed apex: endodontics within 1-2 weeks</text>
            <text x="260" y="424" fill="#94a3b8" font-size="10.5" text-anchor="middle">Most PDL cells non-viable after 30 min dry (IADT)</text>
            <rect x="508" y="50" width="288" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="652" y="76" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">HEALING AFTER REPLANTATION</text>
            <rect x="530" y="96" width="60" height="70" fill="#13223e" stroke="#e2e8f0"/><rect x="590" y="96" width="8" height="70" fill="#fb7185"/>
            <text x="610" y="120" fill="#e2e8f0" font-size="10.5">1. Normal PDL</text><text x="610" y="136" fill="#94a3b8" font-size="9.5">2 to 4 weeks</text>
            <rect x="530" y="180" width="60" height="70" fill="#13223e" stroke="#e2e8f0"/><path d="M590 200 q-8 8 0 16" fill="#fbbf24"/><rect x="592" y="180" width="6" height="70" fill="#fb7185"/>
            <text x="610" y="204" fill="#e2e8f0" font-size="10.5">2. Surface resorption</text><text x="610" y="220" fill="#94a3b8" font-size="9.5">repaired by cementum</text>
            <rect x="530" y="264" width="60" height="70" fill="#13223e" stroke="#e2e8f0"/><rect x="590" y="264" width="14" height="70" fill="#94a3b8"/>
            <text x="612" y="288" fill="#e2e8f0" font-size="10.5">3. Replacement (ankylosis)</text><text x="612" y="304" fill="#94a3b8" font-size="9.5">bone fused; metallic note</text>
            <rect x="530" y="348" width="60" height="70" fill="#13223e" stroke="#e2e8f0"/><path d="M590 360 q-14 10 0 22 M590 392 q-12 8 0 18" fill="#ef4444" stroke="#ef4444"/>
            <text x="610" y="372" fill="#e2e8f0" font-size="10.5">4. Inflammatory</text><text x="610" y="388" fill="#94a3b8" font-size="9.5">bowl-shaped cavities;</text><text x="610" y="402" fill="#94a3b8" font-size="9.5">infected pulp</text>
            <text x="652" y="438" fill="#94a3b8" font-size="9.5" text-anchor="middle">Late ankylosis: tunneling resorption</text>
        </svg>''')


def _svg_ch63_splint():
    parts = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="WIRE-COMPOSITE SPLINT (TPD p765; IADT 1 p13; IADT 2 p5)"),
             '<rect x="24" y="50" width="772" height="270" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>']
    labels = ["13", "12", "11", "21", "22", "23"]
    for i, lab in enumerate(labels):
        cx = 160 + i * 100
        w = 30 if lab in ("13", "23") else (40 if lab in ("11", "21") else 32)
        col = "#4c0519" if lab == "21" else "#13223e"
        parts.append(f'<path d="M{cx - w} 90 Q{cx} 80 {cx + w} 90 L{cx + w - 4} 220 Q{cx} 240 {cx - w + 4} 220 Z" fill="{col}" stroke="#e2e8f0" stroke-width="2"/>')
        parts.append(f'<ellipse cx="{cx}" cy="155" rx="13" ry="10" fill="#fef3c7" stroke="#fbbf24"/>')
        parts.append(f'<text x="{cx}" y="265" fill="#e2e8f0" font-size="12" text-anchor="middle">{lab}</text>')
    parts.append('<line x1="140" y1="155" x2="680" y2="155" stroke="#cbd5e1" stroke-width="3"/>')
    parts.append('<path d="M60 238 Q410 262 760 238" fill="none" stroke="#fb7185" stroke-width="2" stroke-dasharray="5,4"/>')
    parts.append('<text x="410" y="300" fill="#fb7185" font-size="10.5" text-anchor="middle">Gingival margin: keep composite away from gingiva and proximal contacts</text>')
    parts.append('<text x="460" y="140" fill="#fda4af" font-size="10.5" text-anchor="middle">Injured 21</text>')
    steps = ["1. Reposition the injured tooth with adjacent crowns as support",
             "2. Wire of desired gauge spanning at least one abutment tooth on either side",
             "3. Etch middle 1/3rd of crowns: 37% phosphoric acid 30 s, then bonding agent",
             "4. Composite blob on each tooth, place wire, cure from one end - injured tooth last",
             "5. Add composite to secure. IADT: passive flexible wire up to 0.4 mm or nylon 0.13-0.25 mm, labial surface"]
    for i, s in enumerate(steps):
        parts.append(f'<text x="40" y="{348 + i * 22}" fill="#e2e8f0" font-size="11.5">{s}</text>')
    parts.append('</svg>')
    return "".join(parts)


def _svg_ch63_primary():
    return (_SVG_OPEN.format(w=820, h=470) + _TITLE.format(x=410, t="PRIMARY INCISOR TRAUMA AND THE SUCCESSOR GERM (TPD p765-767; IADT 3)") + '''
            <rect x="24" y="50" width="370" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="209" y="74" fill="#34d399" font-size="12" font-weight="700" text-anchor="middle">A. APEX DISPLACED LABIALLY</text>
            <rect x="44" y="170" width="330" height="200" fill="#1e293b" opacity="0.75"/>
            <g transform="rotate(18 170 200)"><path d="M150 110 Q170 104 190 110 L192 170 L182 250 L160 250 L148 170 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/></g>
            <ellipse cx="250" cy="300" rx="34" ry="44" fill="#4c0519" stroke="#fda4af" stroke-width="2"/>
            <text x="250" y="304" fill="#fecdd3" font-size="10" text-anchor="middle">Successor</text>
            <text x="209" y="396" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Image foreshortened; away from germ</text>
            <text x="209" y="414" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Allow spontaneous re-eruption</text>
            <text x="209" y="432" fill="#94a3b8" font-size="10" text-anchor="middle">TPD 2-4 months; TOP / IADT within 6 months</text>
            <rect x="410" y="50" width="386" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="603" y="74" fill="#f87171" font-size="12" font-weight="700" text-anchor="middle">B. APEX DISPLACED INTO THE GERM</text>
            <rect x="430" y="170" width="346" height="200" fill="#1e293b" opacity="0.75"/>
            <g transform="rotate(-16 560 200)"><path d="M540 120 Q560 114 580 120 L582 180 L572 262 L550 262 L538 180 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/></g>
            <ellipse cx="610" cy="300" rx="34" ry="44" fill="#4c0519" stroke="#f87171" stroke-width="2"/>
            <text x="610" y="304" fill="#fecdd3" font-size="10" text-anchor="middle">Successor</text>
            <text x="700" y="200" fill="#fbbf24" font-size="10">White / yellow-brown</text>
            <text x="700" y="214" fill="#fbbf24" font-size="10">opacity 23%</text>
            <text x="700" y="236" fill="#fbbf24" font-size="10">+ circular</text>
            <text x="700" y="250" fill="#fbbf24" font-size="10">hypoplasia 12%</text>
            <text x="700" y="272" fill="#fbbf24" font-size="10">Dilaceration,</text>
            <text x="700" y="286" fill="#fbbf24" font-size="10">root arrest 2%</text>
            <text x="603" y="396" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Image elongated. TPD / TOP: extract if obstructing</text>
            <text x="603" y="414" fill="#e2e8f0" font-size="10.5" text-anchor="middle">IADT 2020: immediate extraction no longer advised</text>
            <text x="603" y="432" fill="#94a3b8" font-size="10" text-anchor="middle">Avulsed primary teeth are never replanted</text>
        </svg>''')


def _svg_ch65_skull():
    return (_SVG_OPEN.format(w=820, h=470) + _TITLE.format(x=410, t="CHILD VERSUS ADULT SKULL PROPORTIONS (TPD p780-783; TOP p518)") + '''
            <rect x="24" y="50" width="380" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="214" y="76" fill="#fda4af" font-size="12.5" font-weight="700" text-anchor="middle">CHILD: SKULL-TO-FACE RATIO HIGH</text>
            <ellipse cx="214" cy="190" rx="150" ry="104" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/>
            <path d="M120 250 Q214 236 308 250 L296 330 Q214 368 132 330 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/>
            <circle cx="170" cy="262" r="16" fill="none" stroke="#94a3b8"/><circle cx="258" cy="262" r="16" fill="none" stroke="#94a3b8"/>
            <circle cx="150" cy="322" r="9" fill="#4c0519" stroke="#fda4af"/><circle cx="180" cy="334" r="9" fill="#4c0519" stroke="#fda4af"/>
            <circle cx="248" cy="334" r="9" fill="#4c0519" stroke="#fda4af"/><circle cx="278" cy="322" r="9" fill="#4c0519" stroke="#fda4af"/>
            <text x="214" y="170" fill="#e2e8f0" font-size="11" text-anchor="middle">Large cranium, prominent forehead</text>
            <text x="214" y="186" fill="#94a3b8" font-size="10" text-anchor="middle">Skeletal body ratio 8:1 in first year (TOP)</text>
            <text x="214" y="300" fill="#94a3b8" font-size="9.5" text-anchor="middle">Sinuses unpneumatized</text>
            <text x="214" y="390" fill="#fbbf24" font-size="10.5" text-anchor="middle">Tooth crypts fill the mandible (mixed dentition)</text>
            <text x="214" y="408" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Elastic bone: greenstick, nondisplaced</text>
            <text x="214" y="426" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Midface 0.5 percent (Rowe); Le Fort rare before 2</text>
            <rect x="416" y="50" width="380" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="606" y="76" fill="#fda4af" font-size="12.5" font-weight="700" text-anchor="middle">MANDIBULAR FRACTURE SITES</text>
            <path d="M470 170 L470 280 Q480 360 606 380 Q732 360 742 280 L742 170" fill="none" stroke="#e2e8f0" stroke-width="10" stroke-linecap="round"/>
            <circle cx="470" cy="160" r="14" fill="#f43f5e"/><circle cx="742" cy="160" r="14" fill="#f43f5e"/>
            <circle cx="606" cy="380" r="12" fill="#fbbf24"/>
            <circle cx="478" cy="300" r="10" fill="#38bdf8"/><circle cx="734" cy="300" r="10" fill="#38bdf8"/>
            <text x="606" y="140" fill="#f43f5e" font-size="11.5" font-weight="700" text-anchor="middle">1. Condyle - commonest, bilateral 20%</text>
            <text x="606" y="156" fill="#94a3b8" font-size="10" text-anchor="middle">Male:female 8:1; thin neck, vascular head</text>
            <text x="606" y="230" fill="#fbbf24" font-size="11.5" font-weight="700" text-anchor="middle">2. Symphysis / parasymphysis</text>
            <text x="606" y="246" fill="#94a3b8" font-size="10" text-anchor="middle">More than adults; often greenstick</text>
            <text x="606" y="300" fill="#38bdf8" font-size="11.5" font-weight="700" text-anchor="middle">3. Angle, then body</text>
            <text x="606" y="420" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Nasal bones commonest overall; mandible second (TPD)</text>
            <text x="606" y="438" fill="#94a3b8" font-size="10" text-anchor="middle">TOP: mandible commonest in hospitalized children</text>
        </svg>''')


def _svg_ch65_lip_closure():
    layers = [("Oral mucosa - closed first", "#fb7185"), ("Muscle - resorbable sutures", "#f43f5e"),
              ("Key suture at vermilion border", "#fbbf24"), ("Skin - non-resorbable, everted, tension free", "#e2e8f0")]
    parts = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="LAYERED CLOSURE OF A THROUGH-AND-THROUGH LIP LACERATION (TOP p516-517)"),
             '<rect x="24" y="50" width="400" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>',
             '<path d="M90 120 Q224 96 360 120 L360 380 Q224 404 90 380 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/>',
             '<rect x="90" y="120" width="40" height="260" fill="#7f1d1d" opacity="0.8"/>',
             '<rect x="320" y="120" width="40" height="260" fill="#fef3c7" opacity="0.35"/>',
             '<line x1="210" y1="110" x2="240" y2="392" stroke="#fbbf24" stroke-width="3" stroke-dasharray="7,4"/>',
             '<text x="110" y="110" fill="#fda4af" font-size="10" text-anchor="middle">Mucosa</text>',
             '<text x="340" y="110" fill="#e2e8f0" font-size="10" text-anchor="middle">Skin</text>',
             '<text x="224" y="430" fill="#94a3b8" font-size="10" text-anchor="middle">Wound line through the full thickness</text>',
             '<rect x="440" y="50" width="356" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>',
             '<text x="618" y="78" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">ORDER OF CLOSURE</text>']
    for i, (txt, col) in enumerate(layers):
        y = 96 + i * 52
        parts.append(f'<rect x="460" y="{y}" width="316" height="38" rx="8" fill="#13223e" stroke="{col}" stroke-width="1.6"/>')
        parts.append(f'<text x="618" y="{y + 24}" fill="#e2e8f0" font-size="11.5" text-anchor="middle">{i + 1}. {txt}</text>')
    parts.append('''
            <text x="618" y="330" fill="#94a3b8" font-size="10.5" text-anchor="middle">Debride, irrigate, remove grit (tattooing)</text>
            <text x="618" y="350" fill="#94a3b8" font-size="10.5" text-anchor="middle">Close within 12 hours (TPD p783)</text>
            <text x="618" y="370" fill="#94a3b8" font-size="10.5" text-anchor="middle">Tetanus prophylaxis in all wounds</text>
            <text x="618" y="390" fill="#94a3b8" font-size="10.5" text-anchor="middle">Steristrips 48 h; sutures out at 5 days</text>
            <text x="618" y="410" fill="#94a3b8" font-size="10.5" text-anchor="middle">Soft tissue radiograph if fragments missing</text>
        </svg>''')
    return "".join(parts)


def _svg_ch65_mandible():
    return (_SVG_OPEN.format(w=820, h=470) + _TITLE.format(x=410, t="CAP SPLINT WITH CIRCUMMANDIBULAR WIRES AND DISLOCATION REDUCTION (TPD p784, p791)") + '''
            <rect x="24" y="50" width="420" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="234" y="76" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">A. OPEN CAP SPLINT (INFANCY - 2 YEARS)</text>
            <path d="M60 140 L60 260 Q70 360 234 380 Q398 360 408 260 L408 140" fill="#13223e" stroke="#e2e8f0" stroke-width="3"/>
            <path d="M90 150 L90 250 Q100 330 234 348 Q368 330 378 250 L378 150" fill="none" stroke="#94a3b8" stroke-width="1.5"/>
            <circle cx="130" cy="300" r="11" fill="#4c0519" stroke="#fda4af"/><circle cx="180" cy="330" r="11" fill="#4c0519" stroke="#fda4af"/>
            <circle cx="290" cy="330" r="11" fill="#4c0519" stroke="#fda4af"/><circle cx="340" cy="300" r="11" fill="#4c0519" stroke="#fda4af"/>
            <path d="M74 196 L102 196 L102 244 Q112 300 234 318 Q356 300 366 244 L366 196 L394 196" fill="none" stroke="#38bdf8" stroke-width="6" opacity="0.8"/>
            <line x1="250" y1="300" x2="262" y2="390" stroke="#fbbf24" stroke-width="3"/>
            <path d="M206 312 Q200 360 214 392" fill="none" stroke="#e2e8f0" stroke-width="2"/>
            <path d="M296 306 Q304 356 290 392" fill="none" stroke="#e2e8f0" stroke-width="2"/>
            <text x="234" y="414" fill="#38bdf8" font-size="10.5" text-anchor="middle">Acrylic cap splint over teeth and alveolus</text>
            <text x="234" y="430" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Two circumferential wires (awl), one each side of fracture; 2-3 weeks</text>
            <text x="234" y="446" fill="#94a3b8" font-size="9.5" text-anchor="middle">Crypts shown in red - avoid with monocortical screws</text>
            <rect x="460" y="50" width="336" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="628" y="76" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">B. REDUCING ANTERIOR DISLOCATION</text>
            <path d="M520 200 Q560 150 620 160 L700 160 Q720 170 700 182 L640 186" fill="none" stroke="#94a3b8" stroke-width="2"/>
            <text x="652" y="152" fill="#94a3b8" font-size="10" text-anchor="middle">Articular eminence</text>
            <circle cx="690" cy="196" r="14" fill="#f43f5e"/>
            <text x="690" y="226" fill="#fda4af" font-size="10" text-anchor="middle">Condyle in front</text>
            <path d="M690 196 Q660 240 610 214" fill="none" stroke="#fbbf24" stroke-width="2.5" marker-end="url(#arr65)"/>
            <defs><marker id="arr65" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#fbbf24"/></marker></defs>
            <text x="628" y="270" fill="#e2e8f0" font-size="11" text-anchor="middle">Thumbs on mandibular molars</text>
            <text x="628" y="290" fill="#e2e8f0" font-size="11" text-anchor="middle">Fingers under angle and body</text>
            <text x="628" y="310" fill="#fbbf24" font-size="11" text-anchor="middle">Press DOWN, then BACK</text>
            <text x="628" y="340" fill="#94a3b8" font-size="10" text-anchor="middle">Muscle relaxant / analgesic helps</text>
            <text x="628" y="358" fill="#94a3b8" font-size="10" text-anchor="middle">(temporalis, lateral pterygoid spasm)</text>
            <text x="628" y="388" fill="#94a3b8" font-size="10" text-anchor="middle">Success: mouth closes at once</text>
            <text x="628" y="406" fill="#94a3b8" font-size="10" text-anchor="middle">Risk: iatrogenic fracture, cartilage avulsion</text>
        </svg>''')


def _svg_ch65_lefort():
    return (_SVG_OPEN.format(w=820, h=470) + _TITLE.format(x=410, t="LE FORT LINES AND THE ZYGOMATIC COMPLEX (TPD p787-790; TOP p519)") + '''
            <rect x="24" y="50" width="460" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <path d="M254 70 Q380 74 410 170 Q420 260 380 320 L360 410 Q254 440 148 410 L128 320 Q88 260 98 170 Q128 74 254 70 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/>
            <ellipse cx="190" cy="190" rx="44" ry="36" fill="#0b1329" stroke="#94a3b8"/>
            <ellipse cx="318" cy="190" rx="44" ry="36" fill="#0b1329" stroke="#94a3b8"/>
            <path d="M254 200 L236 290 L272 290 Z" fill="#0b1329" stroke="#94a3b8"/>
            <rect x="180" y="352" width="148" height="26" rx="6" fill="#e2e8f0" opacity="0.8"/>
            <path d="M120 330 Q254 318 388 330" fill="none" stroke="#34d399" stroke-width="4"/>
            <path d="M150 318 L200 232 L232 176 L254 168 L276 176 L308 232 L358 318" fill="none" stroke="#fbbf24" stroke-width="4"/>
            <path d="M96 180 L146 178 L190 154 L254 150 L318 154 L362 178 L412 180" fill="none" stroke="#f43f5e" stroke-width="4"/>
            <circle cx="122" cy="160" r="7" fill="#38bdf8"/><circle cx="150" cy="226" r="7" fill="#38bdf8"/>
            <circle cx="140" cy="290" r="7" fill="#38bdf8"/><circle cx="100" cy="230" r="7" fill="#38bdf8"/>
            <text x="254" y="440" fill="#94a3b8" font-size="10" text-anchor="middle">Blue dots: ZMC sites - FZ suture, infraorbital rim, buttress, arch</text>
            <rect x="500" y="50" width="296" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="648" y="82" fill="#34d399" font-size="12.5" font-weight="700" text-anchor="middle">LE FORT I (green)</text>
            <text x="648" y="100" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Horizontal at nasal fossa; floating palate</text>
            <text x="648" y="116" fill="#94a3b8" font-size="10" text-anchor="middle">Guerin; uncommon before 10 years</text>
            <text x="648" y="154" fill="#fbbf24" font-size="12.5" font-weight="700" text-anchor="middle">LE FORT II (yellow)</text>
            <text x="648" y="172" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Pyramidal; telecanthus, nasal flattening</text>
            <text x="648" y="188" fill="#94a3b8" font-size="10" text-anchor="middle">Commoner in children, may be unilateral</text>
            <text x="648" y="226" fill="#f43f5e" font-size="12.5" font-weight="700" text-anchor="middle">LE FORT III (red)</text>
            <text x="648" y="244" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Transverse; dish face, CSF rhinorrhea</text>
            <text x="648" y="260" fill="#94a3b8" font-size="10" text-anchor="middle">Severe airway obstruction</text>
            <text x="648" y="300" fill="#fda4af" font-size="11.5" font-weight="700" text-anchor="middle">CHILD-SPECIFIC POINTS</text>
            <text x="648" y="320" fill="#e2e8f0" font-size="10" text-anchor="middle">MMF 2 weeks is adequate</text>
            <text x="648" y="338" fill="#e2e8f0" font-size="10" text-anchor="middle">Piriform rim takes plates well</text>
            <text x="648" y="356" fill="#e2e8f0" font-size="10" text-anchor="middle">Avoid buttress under 12 years</text>
            <text x="648" y="374" fill="#e2e8f0" font-size="10" text-anchor="middle">No antral packing; explore orbital floor</text>
            <text x="648" y="392" fill="#e2e8f0" font-size="10" text-anchor="middle">Blowout: object under 5-6 cm</text>
            <text x="648" y="410" fill="#e2e8f0" font-size="10" text-anchor="middle">Orbit under 7 years: roof more than floor</text>
            <text x="648" y="428" fill="#e2e8f0" font-size="10" text-anchor="middle">Nasal: open book fracture</text>
        </svg>''')


def _box(x, y, w, h, col, lines, size=11):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#13223e" stroke="{col}" stroke-width="1.6"/>']
    cy = y + h / 2 - (len(lines) - 1) * (size + 3) / 2 + size / 3
    for i, (txt, fill, bold) in enumerate(lines):
        fw = ' font-weight="700"' if bold else ''
        out.append(f'<text x="{x + w / 2}" y="{cy + i * (size + 3)}" fill="{fill}" font-size="{size}"{fw} text-anchor="middle">{txt}</text>')
    return "".join(out)


def _svg_ch18_theory_tree():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="CLASSIFICATION OF THEORIES OF CHILD PSYCHOLOGY (TPD p183; TOP p129, p132)")]
    p.append(_box(310, 56, 200, 46, "#f43f5e", [("THEORIES OF", "#fda4af", True), ("CHILD PSYCHOLOGY", "#fda4af", True)], 12))
    p.append('<path d="M410 102 L410 126 L210 126 L210 148 M410 126 L610 126 L610 148" fill="none" stroke="#94a3b8" stroke-width="2"/>')
    p.append(_box(90, 148, 240, 44, "#fbbf24", [("1. PSYCHODYNAMIC", "#fbbf24", True), ("theories", "#e2e8f0", False)], 12))
    p.append(_box(490, 148, 240, 44, "#38bdf8", [("2. LEARNING / BEHAVIOURAL", "#38bdf8", True), ("theories of behavior", "#e2e8f0", False)], 12))
    left = [("Psychosexual", "Freud 1905"), ("Cognitive", "Piaget 1952"), ("Psychosocial", "Erikson 1963")]
    right = [("Classical conditioning", "Pavlov 1927"), ("Operant conditioning", "Skinner 1938"), ("Hierarchy of needs", "Maslow 1954"), ("Social learning", "Bandura 1963")]
    for i, (a, b) in enumerate(left):
        y = 212 + i * 58
        p.append(f'<line x1="210" y1="{y - 20}" x2="210" y2="{y}" stroke="#94a3b8"/>')
        p.append(_box(110, y, 200, 44, "#fbbf24", [(a, "#e2e8f0", True), (b, "#94a3b8", False)]))
    for i, (a, b) in enumerate(right):
        y = 212 + i * 58
        p.append(f'<line x1="610" y1="{y - 20}" x2="610" y2="{y}" stroke="#94a3b8"/>')
        p.append(_box(510, y, 200, 44, "#38bdf8", [(a, "#e2e8f0", True), (b, "#94a3b8", False)]))
    p.append(_box(110, 392, 200, 44, "#34d399", [("Object relations (TOP only)", "#e2e8f0", True), ("Mahler 1933", "#94a3b8", False)]))
    p.append('<text x="410" y="456" fill="#94a3b8" font-size="10" text-anchor="middle">TOP calls group 2 "Behavioural theories"; Erikson dated 1950 by his book, Maslow 1943 by his paper (TPD p188, p197)</text></svg>')
    return "".join(p)


def _svg_ch18_iceberg():
    return (_SVG_OPEN.format(w=820, h=470) + _TITLE.format(x=410, t="FREUD: THE ICEBERG AND THE PSYCHIC TRIAD (TPD p184-185; TOP p129)") + '''
            <rect x="24" y="150" width="500" height="300" fill="#0c2a4a" opacity="0.7"/>
            <line x1="24" y1="150" x2="524" y2="150" stroke="#38bdf8" stroke-width="2" stroke-dasharray="6,4"/>
            <text x="500" y="144" fill="#38bdf8" font-size="10" text-anchor="end">Water line</text>
            <path d="M234 70 L294 70 L330 150 L198 150 Z" fill="#e2e8f0" opacity="0.9"/>
            <path d="M198 150 L330 150 L372 210 L156 210 Z" fill="#cbd5e1" opacity="0.75"/>
            <path d="M156 210 L372 210 L470 430 L60 430 Z" fill="#94a3b8" opacity="0.55"/>
            <text x="264" y="118" fill="#0b1329" font-size="12" font-weight="700" text-anchor="middle">CONSCIOUS</text>
            <text x="264" y="186" fill="#0b1329" font-size="12" font-weight="700" text-anchor="middle">PRECONSCIOUS</text>
            <text x="264" y="300" fill="#0b1329" font-size="13" font-weight="700" text-anchor="middle">UNCONSCIOUS</text>
            <text x="264" y="318" fill="#0b1329" font-size="10" text-anchor="middle">impulses, passions, inaccessible memories</text>
            <rect x="236" y="96" width="60" height="230" fill="none" stroke="#fbbf24" stroke-width="2.5" rx="6"/>
            <text x="266" y="344" fill="#fbbf24" font-size="11" font-weight="700" text-anchor="middle">EGO</text>
            <rect x="306" y="120" width="54" height="130" fill="none" stroke="#34d399" stroke-width="2.5" rx="6"/>
            <text x="372" y="262" fill="#34d399" font-size="11" font-weight="700">SUPEREGO</text>
            <ellipse cx="190" cy="384" rx="60" ry="26" fill="none" stroke="#f43f5e" stroke-width="2.5"/>
            <text x="190" y="388" fill="#f43f5e" font-size="12" font-weight="700" text-anchor="middle">ID</text>
            <rect x="540" y="56" width="256" height="394" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="668" y="84" fill="#f43f5e" font-size="12.5" font-weight="700" text-anchor="middle">ID - pleasure principle</text>
            <text x="668" y="102" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Present at birth; reservoir of instincts</text>
            <text x="668" y="118" fill="#94a3b8" font-size="10" text-anchor="middle">Wants food whatever the circumstances</text>
            <text x="668" y="160" fill="#fbbf24" font-size="12.5" font-weight="700" text-anchor="middle">EGO - reality principle</text>
            <text x="668" y="178" fill="#e2e8f0" font-size="10.5" text-anchor="middle">From id at 2nd-6th month (TOP)</text>
            <text x="668" y="194" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Executive organ; spans all three levels</text>
            <text x="668" y="210" fill="#94a3b8" font-size="10" text-anchor="middle">Hunger must wait until food is given</text>
            <text x="668" y="252" fill="#34d399" font-size="12.5" font-weight="700" text-anchor="middle">SUPEREGO - conscience</text>
            <text x="668" y="270" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Internalized values of society</text>
            <text x="668" y="286" fill="#94a3b8" font-size="10" text-anchor="middle">Shame and guilt (TOP); forms in phallic stage</text>
            <text x="668" y="330" fill="#fda4af" font-size="11.5" font-weight="700" text-anchor="middle">ANXIETY (TOP p129)</text>
            <text x="668" y="348" fill="#e2e8f0" font-size="10" text-anchor="middle">Discomfort from conflict between</text>
            <text x="668" y="364" fill="#e2e8f0" font-size="10" text-anchor="middle">the three components</text>
            <text x="668" y="404" fill="#94a3b8" font-size="10" text-anchor="middle">Tripartite structural model, 1923</text>
            <text x="668" y="420" fill="#94a3b8" font-size="10" text-anchor="middle">Psychosexual theory, 1905</text>
        </svg>''')


def _svg_ch18_erikson():
    steps = [("Trust vs Mistrust", "0-1 (TOP 0-1)", "Parent holds child"), ("Autonomy vs Doubt", "1-2 (TOP 2-3)", "Treatment is his choice"),
             ("Initiative vs Guilt", "2-6 (TOP 4-5)", "Exploratory first visit"), ("Industry vs Inferiority", "6-12", "Attainable goals"),
             ("Identity vs Role confusion", "12-18 (TOP 13-18)", "For him, not to him"), ("Intimacy vs Isolation", "19-40 (TOP 19-25)", "Esthetic, ortho"),
             ("Generativity vs Stagnation", "40-65 (TOP 26-50)", ""), ("Integrity vs Despair", "65+ (TOP 50+)", "")]
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="ERIKSON: EIGHT PSYCHOSOCIAL CRISES (TPD p188-191; TOP p135)")]
    for i, (c, a, d) in enumerate(steps):
        x = 24 + i * 98
        y = 400 - i * 42
        col = "#f43f5e" if i < 5 else "#94a3b8"
        p.append(f'<rect x="{x}" y="{y}" width="96" height="{450 - y}" fill="#13223e" stroke="{col}" stroke-width="1.5"/>')
        p.append(f'<text x="{x + 48}" y="{y + 16}" fill="#fda4af" font-size="11" font-weight="700" text-anchor="middle">{i + 1}</text>')
        words = c.split(" vs ")
        p.append(f'<text x="{x + 48}" y="{y - 30}" fill="#e2e8f0" font-size="9.5" font-weight="700" text-anchor="middle">{words[0]}</text>')
        p.append(f'<text x="{x + 48}" y="{y - 18}" fill="#e2e8f0" font-size="9.5" text-anchor="middle">vs {words[1]}</text>')
        p.append(f'<text x="{x + 48}" y="{y - 6}" fill="#fbbf24" font-size="9" text-anchor="middle">{a}</text>')
        if d:
            p.append(f'<text x="{x + 48}" y="{y + 32}" fill="#94a3b8" font-size="8.5" text-anchor="middle">{d}</text>')
    p.append('<text x="410" y="464" fill="#94a3b8" font-size="10" text-anchor="middle">Ages in years from the TPD text; TOP Table 4.4 in brackets. Red steps carry the dental applications.</text></svg>')
    return "".join(p)


def _svg_ch18_piaget():
    stages = [("SENSORIMOTOR", "0-2 y (TOP 0-2)", "Object permanence", "#34d399"), ("PREOPERATIONAL", "2-7 y (TOP 2-6)", "Animism, no conservation", "#fbbf24"),
              ("CONCRETE OPERATIONAL", "7-11 y (TOP 6-12)", "Conservation, reversibility", "#38bdf8"), ("FORMAL OPERATIONAL", "11+ y (TOP 11-15)", "Abstract reasoning", "#f43f5e")]
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="PIAGET: STAGES AND THE GLASS WATER EXPERIMENT (TPD p192-194; TOP p134)")]
    for i, (n, a, f, col) in enumerate(stages):
        x = 24 + i * 194
        p.append(_box(x, 56, 186, 78, col, [(n, col, True), (a, "#e2e8f0", False), (f, "#94a3b8", False)], 11))
    p.append('<rect x="24" y="150" width="772" height="300" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>')
    p.append('<text x="410" y="176" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">GLASS WATER EXPERIMENT (Figs 18.5A to C)</text>')
    glasses = [(90, 260, 70, 120, 60), (200, 260, 70, 120, 60), (380, 260, 70, 120, 60), (560, 210, 40, 170, 110)]
    for gx, gy, gw, gh, wh in glasses:
        p.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="none" stroke="#e2e8f0" stroke-width="2"/>')
        p.append(f'<rect x="{gx + 2}" y="{gy + gh - wh}" width="{gw - 4}" height="{wh - 2}" fill="#38bdf8" opacity="0.6"/>')
    p.append('<text x="180" y="404" fill="#e2e8f0" font-size="10.5" text-anchor="middle">A. Two equal glasses: child agrees equal</text>')
    p.append('<path d="M460 300 L540 300" stroke="#fbbf24" stroke-width="2.5" marker-end="url(#arr18)"/>')
    p.append('<defs><marker id="arr18" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#fbbf24"/></marker></defs>')
    p.append('<text x="500" y="404" fill="#e2e8f0" font-size="10.5" text-anchor="middle">B-C. One poured into a tall narrow glass</text>')
    p.append('<text x="680" y="270" fill="#fbbf24" font-size="11" font-weight="700" text-anchor="middle">Preoperational:</text>')
    p.append('<text x="680" y="286" fill="#e2e8f0" font-size="10.5" text-anchor="middle">"the tall one has more"</text>')
    p.append('<text x="680" y="318" fill="#38bdf8" font-size="11" font-weight="700" text-anchor="middle">Concrete operational:</text>')
    p.append('<text x="680" y="334" fill="#e2e8f0" font-size="10.5" text-anchor="middle">"same amount" (reversibility)</text>')
    p.append('<text x="410" y="432" fill="#94a3b8" font-size="10" text-anchor="middle">Thought dominated by immediate sensory impressions in the preoperational child</text></svg>')
    return "".join(p)


def _svg_ch18_conditioning():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="CLASSICAL CONDITIONING AND OPERANT TYPES (TPD p195-196; TOP p132-133)")]
    p.append('<rect x="24" y="50" width="420" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>')
    p.append('<text x="234" y="76" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">A. PAVLOV (1927): BELL-DOG</text>')
    rows = [("Food (US)", "Salivation (UR)"), ("Bell alone (NS)", "No response"), ("Bell + food", "Salivation (UR)"), ("Bell alone (CS)", "Salivation (CR)")]
    for i, (a, b) in enumerate(rows):
        y = 96 + i * 62
        p.append(_box(44, y, 160, 42, "#fbbf24", [(a, "#e2e8f0", True)]))
        p.append(f'<line x1="204" y1="{y + 21}" x2="256" y2="{y + 21}" stroke="#94a3b8" stroke-width="2" marker-end="url(#arr18b)"/>')
        p.append(_box(262, y, 164, 42, "#38bdf8", [(b, "#e2e8f0", True)]))
    p.append('<defs><marker id="arr18b" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#94a3b8"/></marker></defs>')
    p.append('<text x="234" y="370" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Dental: handpiece sound + dentist, then dentist alone = anxiety</text>')
    p.append('<text x="234" y="390" fill="#94a3b8" font-size="10" text-anchor="middle">Acquisition, generalization (white coats),</text>')
    p.append('<text x="234" y="406" fill="#94a3b8" font-size="10" text-anchor="middle">extinction, discrimination</text>')
    p.append('<rect x="460" y="50" width="336" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>')
    p.append('<text x="628" y="76" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">B. SKINNER (1938): OPERANT GRID</text>')
    p.append('<text x="602" y="104" fill="#94a3b8" font-size="10.5" text-anchor="middle">Stimulus ADDED</text><text x="730" y="104" fill="#94a3b8" font-size="10.5" text-anchor="middle">Stimulus REMOVED</text>')
    p.append('<text x="500" y="170" fill="#94a3b8" font-size="10" text-anchor="middle">Pleasant</text><text x="500" y="290" fill="#94a3b8" font-size="10" text-anchor="middle">Unpleasant</text>')
    p.append(_box(540, 114, 124, 110, "#34d399", [("POSITIVE", "#34d399", True), ("REINFORCEMENT", "#34d399", True), ("increases", "#e2e8f0", False), ("toy reward", "#94a3b8", False)], 10))
    p.append(_box(668, 114, 124, 110, "#fbbf24", [("OMISSION", "#fbbf24", True), ("(time out)", "#fbbf24", True), ("decreases", "#e2e8f0", False), ("toy taken away", "#94a3b8", False)], 10))
    p.append(_box(540, 232, 124, 110, "#f43f5e", [("PUNISHMENT", "#f43f5e", True), ("decreases", "#e2e8f0", False), ("palatal rake;", "#94a3b8", False), ("voice control", "#94a3b8", False)], 10))
    p.append(_box(668, 232, 124, 110, "#38bdf8", [("NEGATIVE", "#38bdf8", True), ("REINFORCEMENT", "#38bdf8", True), ("increases", "#e2e8f0", False), ("tantrum escapes", "#94a3b8", False)], 10))
    p.append('<text x="628" y="372" fill="#e2e8f0" font-size="10.5" text-anchor="middle">TOP: positive and negative reinforcement</text>')
    p.append('<text x="628" y="388" fill="#e2e8f0" font-size="10.5" text-anchor="middle">suit the dental office; others with caution</text>')
    p.append('<text x="628" y="420" fill="#94a3b8" font-size="10" text-anchor="middle">Bandura 1963: modeling - attention, retention,</text>')
    p.append('<text x="628" y="436" fill="#94a3b8" font-size="10" text-anchor="middle">motoric reproduction, reinforcement and motivation</text></svg>')
    return "".join(p)


def _svg_ch18_maslow():
    tiers = [("SELF-ACTUALIZATION", "passion or mission; very few reach it", "#f43f5e"), ("ESTEEM", "self-respect, competence, appreciation", "#fb7185"),
             ("LOVE AND BELONGING", "affection of parents, peers; inclusion", "#fbbf24"), ("SAFETY", "protection, stability, pain avoidance", "#38bdf8"),
             ("PHYSIOLOGIC", "food, water, air, sleep, clothing", "#34d399")]
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="MASLOW: HIERARCHY OF NEEDS (TPD p197-198; TOP p135)")]
    for i, (n, d, col) in enumerate(tiers):
        y = 60 + i * 76
        half_top = 30 + i * 62
        half_bot = 30 + (i + 1) * 62
        p.append(f'<path d="M{320 - half_top} {y} L{320 + half_top} {y} L{320 + half_bot} {y + 72} L{320 - half_bot} {y + 72} Z" fill="#13223e" stroke="{col}" stroke-width="2"/>')
        p.append(f'<text x="320" y="{y + 34}" fill="{col}" font-size="11.5" font-weight="700" text-anchor="middle">{5 - i}. {n}</text>')
        p.append(f'<text x="320" y="{y + 52}" fill="#94a3b8" font-size="9.5" text-anchor="middle">{d}</text>')
    p.append('<line x1="676" y1="430" x2="676" y2="80" stroke="#fbbf24" stroke-width="2.5" marker-end="url(#arr18c)"/>')
    p.append('<defs><marker id="arr18c" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#fbbf24"/></marker></defs>')
    p.append('<text x="700" y="110" fill="#fbbf24" font-size="10.5">Rational</text><text x="700" y="124" fill="#fbbf24" font-size="10.5">intellectual</text>')
    p.append('<text x="700" y="410" fill="#fbbf24" font-size="10.5">Instinctive</text><text x="700" y="424" fill="#fbbf24" font-size="10.5">motives</text>')
    p.append('<text x="720" y="250" fill="#e2e8f0" font-size="10" text-anchor="middle">Lower need first</text>')
    p.append('<text x="720" y="266" fill="#94a3b8" font-size="9.5" text-anchor="middle">Afraid child needs</text>')
    p.append('<text x="720" y="280" fill="#94a3b8" font-size="9.5" text-anchor="middle">safety more than adult</text></svg>')
    return "".join(p)


def _svg_ch19_cries():
    cries = [("1. OBSTINATE", "#f43f5e", ["Loud, high-pitched", "Siren like wail", "Temper tantrum", "External response", "to anxiety"]),
             ("2. FRIGHTENED", "#fbbf24", ["Torrent of tears", "Convulsive breath-", "catching sobs", "Overwhelmed by", "the situation"]),
             ("3. HURT", "#38bdf8", ["Single silent tear", "from eye corner", "Small whimper,", "may be loud", "Discomfort"]),
             ("4. COMPENSATORY", "#34d399", ["Not a cry at all", "Slow, monotone", "Drowns out the drill", "Coping mechanism", ""])]
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="FOUR TYPES OF CRY (ELSBACH 1963) AND ANGER BY AGE (TOP p137-139)")]
    for i, (n, col, lines) in enumerate(cries):
        x = 24 + i * 194
        p.append(f'<rect x="{x}" y="52" width="186" height="230" rx="8" fill="#101a33" stroke="{col}" stroke-width="1.8"/>')
        p.append(f'<text x="{x + 93}" y="78" fill="{col}" font-size="12.5" font-weight="700" text-anchor="middle">{n}</text>')
        p.append(f'<circle cx="{x + 93}" cy="122" r="26" fill="#13223e" stroke="{col}" stroke-width="2"/>')
        p.append(f'<circle cx="{x + 84}" cy="116" r="3" fill="{col}"/><circle cx="{x + 102}" cy="116" r="3" fill="{col}"/>')
        mouth = {0: f'<ellipse cx="{x + 93}" cy="134" rx="10" ry="8" fill="{col}"/>', 1: f'<path d="M{x + 82} 138 Q{x + 93} 128 {x + 104} 138" fill="none" stroke="{col}" stroke-width="2"/>',
                 2: f'<line x1="{x + 85}" y1="134" x2="{x + 101}" y2="134" stroke="{col}" stroke-width="2"/>', 3: f'<ellipse cx="{x + 93}" cy="134" rx="6" ry="3" fill="{col}"/>'}[i]
        p.append(mouth)
        if i in (1, 2):
            p.append(f'<path d="M{x + 104} 120 L{x + 107} 134" stroke="#38bdf8" stroke-width="2"/>')
        for j, t in enumerate(lines):
            p.append(f'<text x="{x + 93}" y="{176 + j * 18}" fill="#e2e8f0" font-size="10.5" text-anchor="middle">{t}</text>')
    ages = [("15 mo", "throws objects"), ("2 y", "attacks to hurt"), ("4 y", "begging"), ("5 y", "less anger"), ("6 y", "violent again"),
            ("7 y", "kicks, throws"), ("8-9 y", "one person"), ("10 y", "physical"), ("12 y", "verbal"), ("14 y", "on someone else")]
    p.append('<rect x="24" y="300" width="772" height="150" rx="8" fill="#101a33" stroke="#f43f5e" stroke-width="1.5"/>')
    p.append('<text x="410" y="324" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">EXPRESSION OF ANGER BY AGE</text>')
    p.append('<line x1="50" y1="370" x2="770" y2="370" stroke="#94a3b8" stroke-width="2"/>')
    for k, (a, t) in enumerate(ages):
        x = 60 + k * 78
        p.append(f'<circle cx="{x}" cy="370" r="5" fill="#fbbf24"/>')
        p.append(f'<text x="{x}" y="356" fill="#fbbf24" font-size="10" text-anchor="middle">{a}</text>')
        p.append(f'<text x="{x}" y="394" fill="#e2e8f0" font-size="9" text-anchor="middle">{t}</text>')
    p.append('<text x="410" y="430" fill="#94a3b8" font-size="10" text-anchor="middle">Distress (cry) is the primary emotion present at birth; anger comes from lack of skill in handling the situation</text></svg>')
    return "".join(p)


def _svg_ch19_fear_quadrant():
    return (_SVG_OPEN.format(w=820, h=470) + _TITLE.format(x=410, t="FEAR, ANXIETY, WORRY AND PHOBIA (TPD p200-202; TOP p139-144)") + '''
            <rect x="24" y="50" width="480" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="210" y="74" fill="#94a3b8" font-size="10.5" text-anchor="middle">KNOWN stimulus</text>
            <text x="400" y="74" fill="#94a3b8" font-size="10.5" text-anchor="middle">UNKNOWN / anticipated</text>
            <rect x="120" y="86" width="180" height="150" rx="8" fill="#13223e" stroke="#f43f5e" stroke-width="2"/>
            <text x="210" y="130" fill="#f43f5e" font-size="15" font-weight="700" text-anchor="middle">FEAR</text>
            <text x="210" y="152" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Reaction to known danger</text>
            <text x="210" y="170" fill="#94a3b8" font-size="10" text-anchor="middle">Fight or flight</text>
            <text x="210" y="188" fill="#94a3b8" font-size="10" text-anchor="middle">Source: consciousness (TOP)</text>
            <rect x="310" y="86" width="180" height="150" rx="8" fill="#13223e" stroke="#fbbf24" stroke-width="2"/>
            <text x="400" y="130" fill="#fbbf24" font-size="15" font-weight="700" text-anchor="middle">ANXIETY</text>
            <text x="400" y="152" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Reaction to unknown</text>
            <text x="400" y="168" fill="#e2e8f0" font-size="10.5" text-anchor="middle">anticipated stimuli</text>
            <text x="400" y="188" fill="#94a3b8" font-size="10" text-anchor="middle">Generalized, subjective</text>
            <rect x="120" y="246" width="180" height="150" rx="8" fill="#13223e" stroke="#38bdf8" stroke-width="2"/>
            <text x="210" y="290" fill="#38bdf8" font-size="15" font-weight="700" text-anchor="middle">WORRY</text>
            <text x="210" y="312" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Thinking about a</text>
            <text x="210" y="328" fill="#e2e8f0" font-size="10.5" text-anchor="middle">known stimulus</text>
            <text x="210" y="348" fill="#94a3b8" font-size="10" text-anchor="middle">"Borrowing trouble"</text>
            <rect x="310" y="246" width="180" height="150" rx="8" fill="#13223e" stroke="#34d399" stroke-width="2"/>
            <text x="400" y="290" fill="#34d399" font-size="15" font-weight="700" text-anchor="middle">PHOBIA</text>
            <text x="400" y="312" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Anxiety about a</text>
            <text x="400" y="328" fill="#e2e8f0" font-size="10.5" text-anchor="middle">specific thing</text>
            <text x="400" y="348" fill="#94a3b8" font-size="10" text-anchor="middle">Compelling avoidance</text>
            <text x="70" y="166" fill="#94a3b8" font-size="10.5" text-anchor="middle">GENERAL</text>
            <text x="70" y="326" fill="#94a3b8" font-size="10.5" text-anchor="middle">SPECIFIC</text>
            <text x="264" y="432" fill="#94a3b8" font-size="10" text-anchor="middle">TPD p200 one-line distinctions</text>
            <rect x="520" y="50" width="276" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>
            <text x="658" y="78" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">TYPES OF FEAR</text>
            <text x="658" y="106" fill="#f43f5e" font-size="11.5" font-weight="700" text-anchor="middle">Objective (real)</text>
            <text x="658" y="124" fill="#e2e8f0" font-size="10" text-anchor="middle">Direct sense-organ stimulation</text>
            <text x="658" y="140" fill="#94a3b8" font-size="10" text-anchor="middle">Painful visit, white uniforms, smells</text>
            <text x="658" y="176" fill="#fbbf24" font-size="11.5" font-weight="700" text-anchor="middle">Subjective (imagined)</text>
            <text x="658" y="194" fill="#e2e8f0" font-size="10" text-anchor="middle">Suggested by parents, peers, media</text>
            <text x="658" y="210" fill="#94a3b8" font-size="10" text-anchor="middle">Imitative fear - deep-seated</text>
            <text x="658" y="246" fill="#38bdf8" font-size="11.5" font-weight="700" text-anchor="middle">Innate (TOP)</text>
            <text x="658" y="264" fill="#e2e8f0" font-size="10" text-anchor="middle">No stimulus or prior experience</text>
            <text x="658" y="306" fill="#fda4af" font-size="11.5" font-weight="700" text-anchor="middle">FEAR-RELATED PATTERNS</text>
            <text x="658" y="326" fill="#e2e8f0" font-size="10" text-anchor="middle">Shyness (strange age, 6 months)</text>
            <text x="658" y="344" fill="#e2e8f0" font-size="10" text-anchor="middle">Embarrassment (after 5-6 years)</text>
            <text x="658" y="362" fill="#e2e8f0" font-size="10" text-anchor="middle">Worry, anxiety</text>
            <text x="658" y="400" fill="#94a3b8" font-size="10" text-anchor="middle">Fear lowers the pain threshold</text>
            <text x="658" y="416" fill="#94a3b8" font-size="10" text-anchor="middle">(TPD p202)</text>
        </svg>''')


def _svg_ch19_five_factors():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="FIVE FACTORS OF DENTAL FEAR AND AGE-GRADED CONTROL (TPD p202-204)")]
    p.append('<circle cx="250" cy="250" r="62" fill="#4c0519" stroke="#f43f5e" stroke-width="2.5"/>')
    p.append('<text x="250" y="246" fill="#fecdd3" font-size="13" font-weight="700" text-anchor="middle">DENTAL</text><text x="250" y="264" fill="#fecdd3" font-size="13" font-weight="700" text-anchor="middle">FEAR</text>')
    spokes = [("1. Pain or its", "anticipation", 250, 90), ("2. Betrayal", "(lack of trust)", 420, 190), ("3. Loss of", "control", 380, 390),
              ("4. The unknown", "tell-show-do", 120, 390), ("5. Intrusion", "personal space", 80, 190)]
    for a, b, x, y in spokes:
        p.append(f'<line x1="250" y1="250" x2="{x}" y2="{y}" stroke="#94a3b8" stroke-width="1.5"/>')
        p.append(_box(x - 70, y - 24, 140, 48, "#fbbf24", [(a, "#e2e8f0", True), (b, "#94a3b8", False)], 10.5))
    p.append('<rect x="520" y="50" width="276" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>')
    p.append('<text x="658" y="78" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">DECISIONAL CONTROL BY AGE</text>')
    steps = [("10 YEARS", "Easy treatment today", "(exams, unwell)", "#34d399"), ("6 YEARS", "Whether to have LA", "not whether to restore", "#38bdf8"), ("4 YEARS", "Which tooth to polish first", "not whether to polish", "#fbbf24")]
    for k, (a, b, c, col) in enumerate(steps):
        y = 100 + k * 96
        x = 560 + (2 - k) * 0
        p.append(_box(x, y, 196, 78, col, [(a, col, True), (b, "#e2e8f0", False), (c, "#94a3b8", False)], 11))
    p.append('<text x="658" y="400" fill="#94a3b8" font-size="10" text-anchor="middle">Information about discomfort:</text>')
    p.append('<text x="658" y="416" fill="#e2e8f0" font-size="10" text-anchor="middle">immediately before, not long in advance</text></svg>')
    return "".join(p)


def _scale_bar(y, label, lo, hi, bands, note):
    x0, x1 = 60, 760
    w = x1 - x0
    out = [f'<text x="{x0}" y="{y - 14}" fill="#fda4af" font-size="12.5" font-weight="700">{label}</text>',
           f'<rect x="{x0}" y="{y}" width="{w}" height="26" rx="5" fill="#13223e" stroke="#94a3b8"/>']
    for a, b, col, txt in bands:
        bx = x0 + (a - lo) / (hi - lo) * w
        bw = (b - a) / (hi - lo) * w
        out.append(f'<rect x="{bx:.1f}" y="{y}" width="{bw:.1f}" height="26" fill="{col}" opacity="0.75"/>')
        out.append(f'<text x="{bx + bw / 2:.1f}" y="{y + 17}" fill="#0b1329" font-size="10" font-weight="700" text-anchor="middle">{txt}</text>')
    out.append(f'<text x="{x0}" y="{y + 42}" fill="#94a3b8" font-size="10">{lo}</text><text x="{x1}" y="{y + 42}" fill="#94a3b8" font-size="10" text-anchor="end">{hi}</text>')
    out.append(f'<text x="410" y="{y + 42}" fill="#e2e8f0" font-size="10" text-anchor="middle">{note}</text>')
    return "".join(out)


def _svg_ch20_scales():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="SCORING OF DAS, MDAS AND CFSS-DS (TPD p208-210)")]
    p.append(_scale_bar(86, "CORAH'S DAS (Corah and Pantera 1969) - 4 items, total 20", 4, 20,
                        [(9, 13, "#fbbf24", "9-12 moderate"), (13, 15, "#fb7185", "13-14 high"), (15, 20, "#f43f5e", "15-20 severe / phobia")],
                        "No band printed below 9; self-administered in 2 minutes"))
    p.append(_scale_bar(212, "MODIFIED DAS (Humphris et al 1995) - 5 items incl. local anesthetic", 5, 25,
                        [(19, 25, "#f43f5e", "19 or above: highly anxious, possibly phobic")], "Not = 1, slightly = 2, fairly = 3, very = 4, extremely = 5"))
    p.append(_scale_bar(338, "CFSS-DS (Cuthbert and Melamed) - 15 items, 1 to 5 each", 15, 75,
                        [(38, 75, "#f43f5e", "38 or more: clinical dental fear")], "Dental subscale of Scherer and Nakamura's 80-item schedule (1968)"))
    p.append('<text x="410" y="446" fill="#94a3b8" font-size="10" text-anchor="middle">DFS (Kleinknecht) 20 items, 20-100; DAQ single item 1-4; STAI (Spielberger 1983) 40 items</text></svg>')
    return "".join(p)


def _svg_ch20_faces():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="FACIAL IMAGE SCALE AND VENHAM'S ANXIETY RATING (TPD p211-212)")]
    p.append('<rect x="24" y="50" width="400" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>')
    p.append('<text x="224" y="76" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">FACIAL IMAGE SCALE (5 FACES)</text>')
    curves = [(-9, "#f43f5e"), (-5, "#fb7185"), (0, "#fbbf24"), (5, "#38bdf8"), (9, "#34d399")]
    for i, (c, col) in enumerate(curves):
        cx = 64 + i * 80
        p.append(f'<circle cx="{cx}" cy="150" r="30" fill="#13223e" stroke="{col}" stroke-width="2.5"/>')
        p.append(f'<circle cx="{cx - 10}" cy="142" r="3.5" fill="{col}"/><circle cx="{cx + 10}" cy="142" r="3.5" fill="{col}"/>')
        p.append(f'<path d="M{cx - 13} {162 - c / 2} Q{cx} {162 + c} {cx + 13} {162 - c / 2}" fill="none" stroke="{col}" stroke-width="2.5"/>')
        p.append(f'<text x="{cx}" y="200" fill="{col}" font-size="14" font-weight="700" text-anchor="middle">{5 - i}</text>')
    p.append('<rect x="34" y="212" width="160" height="22" rx="6" fill="#4c0519" stroke="#f43f5e"/>')
    p.append('<text x="114" y="227" fill="#fecdd3" font-size="10.5" text-anchor="middle">Faces 4 and 5 = high anxiety</text>')
    p.append('<text x="224" y="270" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Child points to the face felt most like now</text>')
    p.append('<text x="224" y="288" fill="#e2e8f0" font-size="10.5" text-anchor="middle">1 = most positive, 5 = most negative</text>')
    p.append('<text x="224" y="324" fill="#fbbf24" font-size="11" font-weight="700" text-anchor="middle">Smiley Faces Program (Buchanan)</text>')
    p.append('<text x="224" y="342" fill="#94a3b8" font-size="10" text-anchor="middle">Computerized FIS, 7 faces, based on MDAS</text>')
    p.append('<text x="224" y="376" fill="#fbbf24" font-size="11" font-weight="700" text-anchor="middle">Venham picture test</text>')
    p.append('<text x="224" y="394" fill="#94a3b8" font-size="10" text-anchor="middle">8 paired drawings; score = fearful choices</text>')
    p.append('<text x="224" y="428" fill="#94a3b8" font-size="10" text-anchor="middle">Anxiety thermometer: 10 = extreme anxiety</text>')
    p.append('<rect x="440" y="50" width="356" height="400" fill="#101a33" stroke="#f43f5e" stroke-width="1.5" rx="8"/>')
    p.append('<text x="618" y="76" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">VENHAM ANXIETY RATING (1980)</text>')
    rungs = [("0", "Relaxed, smiling, converses", "#34d399"), ("1", "Uneasy; brief quiet protest", "#38bdf8"), ("2", "Scared; quiet crying, hands raised", "#fbbf24"),
             ("3", "Reluctant; pronounced protest, hands stop", "#fb7185"), ("4", "General crying; reachable verbally", "#f43f5e"), ("5", "Out of contact; escape; RESTRAINT", "#be123c")]
    for k, (n, t, col) in enumerate(rungs):
        y = 380 - k * 56
        p.append(f'<rect x="460" y="{y}" width="316" height="44" rx="7" fill="#13223e" stroke="{col}" stroke-width="1.6"/>')
        p.append(f'<text x="484" y="{y + 28}" fill="{col}" font-size="16" font-weight="700" text-anchor="middle">{n}</text>')
        p.append(f'<text x="632" y="{y + 27}" fill="#e2e8f0" font-size="10.5" text-anchor="middle">{t}</text>')
    p.append('</svg>')
    return "".join(p)


def _panel(x, y, w, h, title, col="#f43f5e"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#101a33" stroke="{col}" stroke-width="1.5" rx="8"/>'
            f'<text x="{x + w / 2}" y="{y + 24}" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">{title}</text>')


def _lines(x, y, rows, size=10.5, step=16, col="#e2e8f0", anchor="start"):
    return "".join(f'<text x="{x}" y="{y + i * step}" fill="{col}" font-size="{size}" text-anchor="{anchor}">{r}</text>' for i, r in enumerate(rows))


def _arrow(x1, y1, x2, y2, col="#94a3b8"):
    dx, dy = x2 - x1, y2 - y1
    n = (dx * dx + dy * dy) ** 0.5 or 1
    ux, uy = dx / n, dy / n
    bx, by = x2 - 9 * ux, y2 - 9 * uy
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="2"/>'
            f'<path d="M{x2} {y2} L{bx - 5 * uy:.1f} {by + 5 * ux:.1f} L{bx + 5 * uy:.1f} {by - 5 * ux:.1f} Z" fill="{col}"/>')


def _svg_ch21_word_pictures():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="WORD PICTURE LADDER: 2 TO 5 YEARS (TPD p215-216)")]
    steps = [("2 YEARS", "1-5 min", "5-200 words", "Watches others", "Unsteady, topples", "#f43f5e"),
             ("3 YEARS", "4-8 min", "800-900 words", "Beginning parallel play", "Rides a tricycle", "#fbbf24"),
             ("4 YEARS", "8-12 min", "About 1500 words", "Cooperative, 2 or 3", "Throws large ball", "#38bdf8"),
             ("5 YEARS", "12-28 min", "About 2200 words", "Groups of 2 to 5", "Skips on both feet", "#34d399")]
    for i, (age, att, voc, play, mot, col) in enumerate(steps):
        x, y = 30 + i * 192, 270 - i * 66
        h = 420 - y
        p.append(f'<rect x="{x}" y="{y}" width="184" height="{h}" rx="8" fill="#13223e" stroke="{col}" stroke-width="1.8"/>')
        p.append(f'<text x="{x + 92}" y="{y + 26}" fill="{col}" font-size="15" font-weight="700" text-anchor="middle">{age}</text>')
        for k, (lab, val) in enumerate([("Attention", att), ("Vocabulary", voc), ("Play", play), ("Motor", mot)]):
            p.append(f'<text x="{x + 12}" y="{y + 52 + k * 26}" fill="#94a3b8" font-size="9.5">{lab}</text>')
            p.append(f'<text x="{x + 172}" y="{y + 52 + k * 26}" fill="#e2e8f0" font-size="10" text-anchor="end">{val}</text>')
    p.append('<text x="40" y="76" fill="#e2e8f0" font-size="11">Plan each step within the attention span.</text>')
    p.append('<text x="40" y="96" fill="#94a3b8" font-size="10.5">University of Washington Nursing School and Forrester</text>')
    p.append('<text x="410" y="448" fill="#fbbf24" font-size="11" text-anchor="middle">Intellectual age of 3 years = maturational readiness to accept dental treatment (TPD p217)</text></svg>')
    return "".join(p)


def _svg_ch21_factors():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="FACTORS INFLUENCING CHILD BEHAVIOUR, BY CONTROL (TOP p148-153)")]
    cols = [("UNDER THE DENTIST", "#34d399", ["Dental office environment", "Activity and attitudes", "Dentist's attire", "Parent present or absent", "Presence of an older sibling"]),
            ("OUT OF CONTROL", "#fbbf24", ["Growth and development", "Nutritional factors", "Past dental experiences", "Genetics", "School environment (50%)", "Socioeconomic status"]),
            ("UNDER THE PARENTS", "#38bdf8", ["Home environment", "Family and peer influence", "Maternal behavior"])]
    p.append('<circle cx="410" cy="104" r="42" fill="#4c0519" stroke="#f43f5e" stroke-width="2.5"/>')
    p.append('<text x="410" y="100" fill="#fecdd3" font-size="12" font-weight="700" text-anchor="middle">CHILD</text><text x="410" y="116" fill="#fecdd3" font-size="10" text-anchor="middle">behaviour</text>')
    for i, (t, col, rows) in enumerate(cols):
        x = 26 + i * 262
        p.append(_arrow(x + 122, 172, 410 + (i - 1) * 40, 104 + (30 if i != 1 else 43), col))
        p.append(_panel(x, 172, 244, 190, t, col))
        p.append(_lines(x + 122, 222, rows, 11, 23, anchor="middle"))
    p.append(_panel(26, 374, 768, 80, "JENKS (1964): SIX ACTIVITIES THAT FOSTER COOPERATION (TOP p149)"))
    p.append(_lines(410, 420, ["Data gathering and observation  |  Structuring  |  Externalization", "Empathy and support  |  Flexible authority  |  Education and training"], 11, 19, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch21_maternal():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="MATERNAL ATTITUDE AND THE CHILD (TPD p218-219; TOP p151)")]
    p.append(_panel(24, 50, 290, 400, "TWO AXES (ONE-TAILED, BELL)"))
    p.append(_arrow(169, 250, 169, 130, "#fbbf24") + _arrow(169, 250, 169, 370, "#fbbf24") + _arrow(169, 250, 66, 250, "#38bdf8") + _arrow(169, 250, 272, 250, "#38bdf8"))
    p.append('<text x="169" y="120" fill="#fbbf24" font-size="12" font-weight="700" text-anchor="middle">AUTONOMY</text><text x="169" y="390" fill="#fbbf24" font-size="12" font-weight="700" text-anchor="middle">CONTROL</text>')
    p.append('<text x="62" y="238" fill="#38bdf8" font-size="12" font-weight="700" text-anchor="middle">HOSTILITY</text><text x="274" y="238" fill="#38bdf8" font-size="12" font-weight="700" text-anchor="middle">LOVE</text>')
    p.append(_lines(240, 164, ["Friendly,", "cooperative", "child"], 10.5, 14, "#34d399", "middle"))
    p.append(_lines(169, 420, ["Autonomy with affection gives", "the friendly, cooperative child (TOP p151)"], 10, 14, "#94a3b8", "middle"))
    p.append(_panel(330, 50, 466, 400, "BAYLEY AND SCHAEFER: MOTHER TO CHILD"))
    rows = [("Overprotective", "Submissive, shy, anxious", "#fbbf24"), ("Overindulgent", "Aggressive, spoilt, tantrums", "#fb7185"), ("Under affectionate", "Well behaved, cries easily", "#38bdf8"),
            ("Rejecting", "Aggressive, overactive, disobedient", "#f43f5e"), ("Authoritarian", "Evasive and dawdling", "#a78bfa")]
    for i, (m, c, col) in enumerate(rows):
        y = 92 + i * 66
        p.append(_box(346, y, 160, 46, col, [(m, col, True)], 12))
        p.append(_arrow(508, y + 23, 548, y + 23, col))
        p.append(_box(550, y, 232, 46, col, [(c, "#e2e8f0", False)], 11))
    p.append('<text x="563" y="436" fill="#94a3b8" font-size="10.5" text-anchor="middle">Mother\'s presence helps at 42 to 49 months (Frankl, TPD p220)</text></svg>')
    return "".join(p)


def _svg_ch21_frankl():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="FRANKL BEHAVIOUR RATING SCALE, 1962 (TPD p220-221; TOP p146)")]
    r = [("1", "(- -)", "DEFINITELY NEGATIVE", ["Refuses treatment", "Cries forcefully", "Extreme fear"], "#f43f5e"), ("2", "(-)", "NEGATIVE", ["Reluctant to accept", "Slight negativism", "Timid, whining"], "#fb923c"),
         ("3", "(+)", "POSITIVE", ["Accepts treatment", "Cautious", "May turn uncooperative"], "#fbbf24"), ("4", "(++)", "DEFINITELY POSITIVE", ["Unique behavior", "Good rapport", "Values prevention"], "#34d399")]
    for i, (n, sym, name, rows, col) in enumerate(r):
        x = 26 + i * 194
        p.append(f'<rect x="{x}" y="56" width="186" height="190" rx="8" fill="#13223e" stroke="{col}" stroke-width="2"/>')
        p.append(f'<circle cx="{x + 34}" cy="88" r="18" fill="{col}"/><text x="{x + 34}" y="94" fill="#0b1329" font-size="16" font-weight="700" text-anchor="middle">{n}</text>')
        p.append(f'<text x="{x + 120}" y="96" fill="{col}" font-size="22" font-weight="700" text-anchor="middle">{sym}</text>')
        p.append(f'<text x="{x + 93}" y="136" fill="{col}" font-size="12" font-weight="700" text-anchor="middle">{name}</text>')
        p.append(_lines(x + 93, 164, rows, 11, 22, anchor="middle"))
    p.append(_arrow(200, 272, 620, 272, "#38bdf8"))
    p.append('<text x="410" y="292" fill="#38bdf8" font-size="11" text-anchor="middle">Wright 1975: symbols added; an arrow to the right records a change during treatment</text>')
    p.append(_panel(26, 308, 768, 146, "OTHER CLASSIFICATIONS"))
    p.append(_lines(44, 356, ["Wilson 1933 (TOP): normal or bold; tasteful or timid; hysterical or rebellious; nervous or fearful",
                              "Lampshire 1970: cooperative, tense cooperative, outwardly apprehensive, fearful, stubborn, hypermotive, handicapped, immature",
                              "Wright 1975: cooperative; lacking cooperative ability; potentially cooperative (5 subtypes)",
                              "Pinkham: I emotionally compromised; II shy, introvert; III frightened; IV adverse to authority"], 11, 25))
    p.append('</svg>')
    return "".join(p)


def _svg_ch21_tsd():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="TELL - SHOW - DO, ADDLESTON 1959 (TPD p223-224; TOP p155)")]
    b = [("TELL", "#fbbf24", ["Words of the child's level", "Before, during and after", "Soft, firm, confident voice", "Truthful about discomfort"]),
         ("SHOW", "#38bdf8", ["See, hear, smell, touch", "On self, model or object", "Slowly, nonthreatening", "Do not show the syringe"]),
         ("DO", "#34d399", ["Without deviating", "Exactly as told and shown", "Same tone of voice", "Only when child is aware"])]
    for i, (t, col, rows) in enumerate(b):
        x = 26 + i * 270
        p.append(f'<rect x="{x}" y="54" width="228" height="176" rx="10" fill="#13223e" stroke="{col}" stroke-width="2.2"/>')
        p.append(f'<text x="{x + 114}" y="90" fill="{col}" font-size="22" font-weight="700" text-anchor="middle">{t}</text>')
        p.append(_lines(x + 114, 124, rows, 11.5, 25, anchor="middle"))
        if i < 2:
            p.append(_arrow(x + 230, 142, x + 268, 142, "#f43f5e"))
    p.append(_arrow(60, 256, 760, 256, "#fb7185"))
    p.append('<text x="410" y="276" fill="#fda4af" font-size="11" text-anchor="middle">Graded from the least fear promoting object to the more fearful; effective above 3 years</text>')
    p.append(_panel(26, 290, 768, 164, "SECOND LANGUAGE (EUPHEMISMS, TPD p223)"))
    e = [("Rubber dam", "Raincoat"), ("Steel crown", "Hat for the tooth"), ("Anesthetic", "Sleepy water"), ("X-ray", "Camera"), ("Explorer", "Tooth counter"), ("Matrix", "Fence for filling"), ("Evacuator", "Vacuum cleaner"), ("Handpiece", "Whistling train")]
    for i, (a, c) in enumerate(e):
        p.append(_box(40 + (i % 4) * 187, 326 + (i // 4) * 60, 179, 50, "#94a3b8", [(a, "#94a3b8", False), (c, "#fbbf24", True)], 11.5))
    p.append('</svg>')
    return "".join(p)


def _svg_ch21_contingency():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="CONTINGENCY GRID AND THE LADDER OF DENTAL FEAR (TPD p225-226)")]
    p.append(_panel(24, 50, 470, 400, "CONTINGENCY MANAGEMENT (SKINNER)"))
    p.append('<text x="220" y="100" fill="#94a3b8" font-size="11" font-weight="700" text-anchor="middle">PRESENTED</text><text x="396" y="100" fill="#94a3b8" font-size="11" font-weight="700" text-anchor="middle">WITHDRAWN</text>')
    p.append(_lines(82, 172, ["PLEASANT", "stimulus"], 10.5, 15, "#94a3b8", "middle") + _lines(82, 322, ["UNPLEASANT", "stimulus"], 10.5, 15, "#94a3b8", "middle"))
    g = [(136, 112, "#34d399", ["Positive", "reinforcement"], "Reward: praise", "INCREASES"), (312, 112, "#fb7185", ["Omission /", "time-out"], "Mother asked out", "DECREASES"),
         (136, 262, "#f43f5e", ["Punishment", ""], "Voice control, HOME", "DECREASES"), (312, 262, "#38bdf8", ["Negative", "reinforcement"], "Handpiece stopped", "INCREASES")]
    for x, y, col, t, ex, eff in g:
        p.append(f'<rect x="{x}" y="{y}" width="168" height="138" rx="8" fill="#13223e" stroke="{col}" stroke-width="2"/>')
        p.append(_lines(x + 84, y + 32, t, 13, 18, col, "middle"))
        p.append(f'<text x="{x + 84}" y="{y + 84}" fill="#e2e8f0" font-size="11" text-anchor="middle">{ex}</text><text x="{x + 84}" y="{y + 114}" fill="{col}" font-size="11" font-weight="700" text-anchor="middle">{eff}</text>')
    p.append('<text x="259" y="430" fill="#94a3b8" font-size="10.5" text-anchor="middle">Reward after, bribe before; social reinforcers are best</text>')
    p.append(_panel(510, 50, 286, 400, "HOWITT AND STRICKER"))
    rungs = ["Injection", "Dental environment", "Dental drill", "Rubber dam", "Hand instruments", "Prophylaxis"]
    cols = ["#be123c", "#f43f5e", "#fb7185", "#fb923c", "#fbbf24", "#34d399"]
    for i, (r, col) in enumerate(zip(rungs, cols)):
        y = 92 + i * 52
        p.append(f'<rect x="{560 + i * 8}" y="{y}" width="{212 - i * 16}" height="38" rx="6" fill="#13223e" stroke="{col}" stroke-width="2"/>')
        p.append(f'<text x="666" y="{y + 24}" fill="#e2e8f0" font-size="12" font-weight="600" text-anchor="middle">{r}</text>')
    p.append(_arrow(536, 396, 536, 96, "#f43f5e"))
    p.append('<text x="653" y="430" fill="#94a3b8" font-size="10.5" text-anchor="middle">Desensitize from the bottom upwards</text></svg>')
    return "".join(p)


def _svg_ch21_hypnosis():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="HYPNOSIS STEPS AND TWO KINDS OF COPING (TPD p227-230; TOP p158)")]
    st = [("1. Preparation", ["Consent,", "simple explanation"]), ("2. Induction", ["Focus, repeat,", "couple"]), ("3. Deepening", ["3 or 4 inductions", "in sequence"]), ("4. Posthypnotic", ["Suggest calm", "next visit"]), ("5. Alerting", ["Count 1 to 5,", "eyes open at 5"])]
    for i, (t, rows) in enumerate(st):
        x = 24 + i * 157
        p.append(f'<rect x="{x}" y="54" width="136" height="98" rx="8" fill="#13223e" stroke="#f43f5e" stroke-width="1.8"/>')
        p.append(f'<text x="{x + 68}" y="82" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">{t}</text>')
        p.append(_lines(x + 68, 108, rows, 10.5, 18, anchor="middle"))
        if i < 4:
            p.append(_arrow(x + 137, 103, x + 156, 103, "#fbbf24"))
    p.append('<text x="410" y="174" fill="#94a3b8" font-size="10.5" text-anchor="middle">Mesmer 1773; hypnodontics - Richardson 1980</text>')
    p.append('<path d="M200 196 A118 118 0 0 0 200 432 Z" fill="#13223e" stroke="#38bdf8" stroke-width="2"/><path d="M208 196 A118 118 0 0 1 208 432 Z" fill="#1a1433" stroke="#a78bfa" stroke-width="2" stroke-dasharray="6 4"/>')
    p.append(_lines(146, 282, ["BEHAVIORAL", "Visible", "Questions,", "activity"], 11, 20, "#38bdf8", "middle") + _lines(262, 282, ["COGNITIVE", "Hidden", "Reappraisal,", "reassurance"], 11, 20, "#a78bfa", "middle"))
    p.append('<text x="204" y="454" fill="#fbbf24" font-size="11" font-weight="700" text-anchor="middle">COPING</text>')
    p.append(_panel(350, 196, 446, 254, "RELATED TECHNIQUES"))
    rows = [("Audio distraction", "Headphones: hides sound"), ("Audiovisual distraction", "Hides both sight and sound"), ("Audio analgesia", "White noise, 1959"), ("Biofeedback", "Instrument shows fear signs, 1979"), ("Visual imagery", "Controlled day dreaming"), ("Relaxation", "15 min per day at home"), ("Signal system", "Raise hand when it hurts, 1991"), ("Drawings / poetry", "3-5 years / above 7 years")]
    for i, (a, b) in enumerate(rows):
        y = 246 + i * 25
        p.append(f'<text x="368" y="{y}" fill="#fbbf24" font-size="11.5" font-weight="600">{a}</text><text x="544" y="{y}" fill="#e2e8f0" font-size="11.5">{b}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch21_home():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="HAND OVER MOUTH FLOW AND STABILIZATION AIDS (TPD p230-234; TOP p158-160)")]
    p.append(_panel(24, 50, 380, 400, "HOME (JORDAN 1920)"))
    st = [("Healthy, 3-6 years, understands,", "but defiant or hysterical", "#fbbf24"), ("Parents informed,", "consent obtained", "#fbbf24"), ("Hand over mouth,", "AIRWAY FREE", "#f43f5e"), ("Explain expectations", "calmly, close to the ear", "#38bdf8"), ("Cooperates: remove hand,", "compliment and praise", "#34d399")]
    for i, (a, b, col) in enumerate(st):
        y = 84 + i * 64
        p.append(_box(84, y, 260, 46, col, [(a, "#e2e8f0", True), (b, "#e2e8f0", False)], 11))
        if i < 4:
            p.append(_arrow(214, y + 46, 214, y + 64, "#94a3b8"))
    p.append('<path d="M344 363 L374 363 L374 235 L346 235" fill="none" stroke="#fb7185" stroke-width="2" stroke-dasharray="5 4"/><text x="388" y="300" fill="#fb7185" font-size="10" text-anchor="middle" transform="rotate(90 388 300)">repeat if needed</text>')
    p.append('<text x="214" y="418" fill="#fda4af" font-size="11" text-anchor="middle">Not more than 20-30 seconds</text><text x="214" y="436" fill="#94a3b8" font-size="10.5" text-anchor="middle">HOMAR: nostrils 15 s - to be avoided (Belanger 1993)</text>')
    p.append(_panel(420, 50, 376, 400, "PROTECTIVE STABILIZATION"))
    p.append('<circle cx="600" cy="130" r="30" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/><path d="M590 143 Q600 149 610 143" fill="none" stroke="#fb7185" stroke-width="2.5"/>')
    p.append('<path d="M572 170 Q600 158 628 170 L634 290 Q600 300 566 290 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/><path d="M572 174 L540 262 M628 174 L660 262 M582 294 L576 392 M618 294 L624 392" stroke="#e2e8f0" stroke-width="12" stroke-linecap="round"/><path d="M572 174 L540 262 M628 174 L660 262 M582 294 L576 392 M618 294 L624 392" stroke="#13223e" stroke-width="8" stroke-linecap="round"/>')
    p.append('<path d="M534 250 L552 256 M648 256 L666 250 M568 366 L586 368 M614 368 L632 366" stroke="#fbbf24" stroke-width="6"/>')
    p.append(_lines(434, 104, ["HEAD", "Head positioner", "Plastic bowl"], 10.5, 15, "#38bdf8") + _lines(690, 104, ["MOUTH", "Molt prop", "Bite block", "Tongue blade", "Finger guard"], 10.5, 15, "#fb7185"))
    p.append(_lines(690, 214, ["BODY", "Papoose Board", "Pedi-Wrap", "Triangular sheet", "Beanbag insert", "Safety belt"], 10.5, 15, "#34d399") + _lines(434, 300, ["EXTREMITIES", "Posey straps", "Velcro straps", "Towel and tape"], 10.5, 15, "#fbbf24"))
    p.append('<path d="M516 116 L568 124 M686 120 L614 144 M686 230 L636 232 M516 296 L538 262" stroke="#94a3b8" stroke-width="1.3"/>')
    p.append('<text x="608" y="422" fill="#e2e8f0" font-size="10.5" text-anchor="middle">Documented consent; never as punishment</text><text x="608" y="438" fill="#94a3b8" font-size="10.5" text-anchor="middle">or for the convenience of the staff</text></svg>')
    return "".join(p)


def _svg_ch22_continuum():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="CONTINUUM OF SEDATION (TPD p237-240; TOP p161)")]
    lv = [("MINIMAL", "(anxiolysis)", "#34d399", ["Normal response", "to verbal command", "Airway unaffected", "Ventilation normal"]), ("CONSCIOUS", "sedation", "#38bdf8", ["Appropriate response", "Keeps own airway", "Reflexes intact", "Vital signs stable"]),
          ("DEEP", "sedation", "#fbbf24", ["Responds to repeated", "or painful stimulus", "Airway may need help", "Partial reflex loss"]), ("GENERAL", "anesthesia", "#f43f5e", ["Not arousable", "even by pain", "Airway help needed", "Ventilation impaired"])]
    for i, (a, b, col, rows) in enumerate(lv):
        x = 26 + i * 194
        p.append(f'<rect x="{x}" y="56" width="186" height="176" rx="8" fill="#13223e" stroke="{col}" stroke-width="2"/>')
        p.append(f'<text x="{x + 93}" y="84" fill="{col}" font-size="15" font-weight="700" text-anchor="middle">{a}</text><text x="{x + 93}" y="102" fill="#94a3b8" font-size="11" text-anchor="middle">{b}</text>')
        p.append(_lines(x + 93, 134, rows, 11, 23, anchor="middle"))
    p.append(_arrow(40, 252, 780, 252, "#fb7185"))
    p.append('<text x="410" y="272" fill="#fda4af" font-size="11" text-anchor="middle">Too deep? Stop the dental procedure until the child returns to the intended level</text>')
    st = [("Select", "ASA I, II"), ("Consent", "written"), ("Instruct", "parents"), ("Prepare", "SOAPME"), ("Give", "agent"), ("Monitor", "SpO2, ETCO2"), ("Complete", "treatment"), ("Discharge", "criteria met")]
    for i, (a, b) in enumerate(st):
        x = 26 + i * 97
        p.append(_box(x, 290, 85, 58, "#38bdf8", [(a, "#e2e8f0", True), (b, "#94a3b8", False)], 11))
        if i < 7:
            p.append(f'<path d="M{x + 86} 314 L{x + 96} 319 L{x + 86} 324 Z" fill="#fbbf24"/>')
    p.append(_panel(26, 364, 768, 88, "FASTING BEFORE ELECTIVE SEDATION (TPD p239)"))
    for i, (a, b) in enumerate([("Clear liquids", "2 h"), ("Breast milk", "4 h"), ("Infant formula", "6 h"), ("Nonhuman milk", "6 h"), ("Light meal", "6 h")]):
        p.append(f'<text x="{110 + i * 150}" y="412" fill="#e2e8f0" font-size="11" text-anchor="middle">{a}</text><text x="{110 + i * 150}" y="436" fill="#fbbf24" font-size="16" font-weight="700" text-anchor="middle">{b}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch22_routes():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="SIX ROUTES OF CONSCIOUS SEDATION (TPD p241-243; TOP p162-163)")]
    p.append('<circle cx="410" cy="120" r="38" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/><path d="M398 137 Q410 144 422 137" fill="none" stroke="#fb7185" stroke-width="2.5"/><path d="M410 114 L405 126 L413 126" fill="none" stroke="#e2e8f0" stroke-width="1.6"/>')
    p.append('<path d="M374 172 Q410 156 446 172 L450 300 Q410 316 370 300 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="2"/>')
    p.append('<path d="M374 178 L334 276 M446 178 L486 276 M390 308 L382 430 M430 308 L438 430" stroke="#e2e8f0" stroke-width="18" stroke-linecap="round"/><path d="M374 178 L334 276 M446 178 L486 276 M390 308 L382 430 M430 308 L438 430" stroke="#13223e" stroke-width="13" stroke-linecap="round"/>')
    items = [(24, 60, "1. INHALATION", ["Nitrous oxide by nasal hood", "Recommended route", "Most reliable onset, recovery"], "#34d399", (274, 96, 402, 122)), (24, 200, "2. INTRAVENOUS", ["Onset within 30 seconds", "Below 14 years: hospital", "Midazolam, single drug"], "#f43f5e", (274, 236, 344, 246)),
             (24, 340, "3. INTRAMUSCULAR", ["Small child: vastus lateralis", "Others: upper outer gluteal", "Not recommended in children"], "#fbbf24", (274, 376, 380, 370)), (546, 60, "4. ORAL", ["Easiest, best accepted", "Given only in the facility", "Slow recovery, hard to reverse"], "#38bdf8", (546, 96, 422, 138)),
             (546, 200, "5. SUBMUCOSAL", ["Intranasal is the best method", "Oral site: buccal vestibule", "Rarely used (TOP)"], "#a78bfa", (546, 236, 424, 140)), (546, 340, "6. RECTAL", ["Hospital facility and", "qualified anesthetist", "Rarely used (TOP)"], "#fb923c", (546, 376, 412, 306))]
    for x, y, t, rows, col, (a, b, c, d) in items:
        p.append(f'<rect x="{x}" y="{y}" width="250" height="106" rx="8" fill="#101a33" stroke="{col}" stroke-width="1.8"/><text x="{x + 125}" y="{y + 26}" fill="{col}" font-size="13" font-weight="700" text-anchor="middle">{t}</text>')
        p.append(_lines(x + 125, y + 50, rows, 11, 20, anchor="middle") + f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{col}" stroke-width="1.5" stroke-dasharray="4 3"/><circle cx="{c}" cy="{d}" r="4" fill="{col}"/>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch22_nitrous():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="NITROUS OXIDE: PLANES AND ADMINISTRATION CURVE (TOP p165-166; TPD p243)")]
    x0, w = 60, 700
    bands = [(5, 25, "#34d399", "PLANE I", ["Tingling, relaxed,", "pain threshold raised"]), (25, 45, "#38bdf8", "PLANE II", ["Floaty, detached,", "euphoric"]), (45, 65, "#fbbf24", "PLANE III", ["Complete analgesia,", "marked amnesia"]), (65, 85, "#f43f5e", "PLANE IV", ["Light anesthesia,", "contact lost"])]
    f = lambda v: x0 + v / 90 * w
    p.append(f'<rect x="{x0}" y="66" width="{w}" height="34" rx="5" fill="#13223e" stroke="#94a3b8"/>')
    for a, b, col, t, rows in bands:
        p.append(f'<rect x="{f(a):.1f}" y="66" width="{f(b) - f(a):.1f}" height="34" fill="{col}" opacity="0.85"/><text x="{(f(a) + f(b)) / 2:.1f}" y="88" fill="#0b1329" font-size="13" font-weight="700" text-anchor="middle">{t}</text>')
        p.append(_lines((f(a) + f(b)) / 2, 138, rows, 11, 16, anchor="middle"))
    for v in (5, 25, 45, 65, 85):
        p.append(f'<text x="{f(v):.1f}" y="116" fill="#e2e8f0" font-size="11" text-anchor="middle">{v}%</text>')
    p.append('<path d="M100 400 L100 200 M100 400 L780 400" stroke="#94a3b8" stroke-width="2" fill="none"/>')
    p.append('<path d="M100 220 L230 220 L330 274 L600 274 L620 220 L770 220" fill="none" stroke="#38bdf8" stroke-width="3"/><path d="M100 398 L230 398 L330 344 L600 344 L620 398 L770 398" fill="none" stroke="#f43f5e" stroke-width="3"/>')
    p.append('<path d="M230 200 L230 400 M330 200 L330 400 M610 200 L610 400" stroke="#94a3b8" stroke-dasharray="4 4"/>')
    p.append('<text x="465" y="264" fill="#38bdf8" font-size="12" font-weight="700" text-anchor="middle">OXYGEN 70%</text><text x="465" y="366" fill="#fb7185" font-size="12" font-weight="700" text-anchor="middle">NITROUS OXIDE 30%</text>')
    p.append('<text x="92" y="224" fill="#94a3b8" font-size="10.5" text-anchor="end">100%</text><text x="92" y="402" fill="#94a3b8" font-size="10.5" text-anchor="end">0%</text>')
    for x, a, b in [(165, "100% oxygen", "2-3 min"), (280, "Titrate", "slowly"), (470, "Procedure with", "continuous monitoring"), (692, "100% oxygen", "5 min")]:
        p.append(f'<text x="{x}" y="418" fill="#e2e8f0" font-size="11" text-anchor="middle">{a}</text><text x="{x}" y="433" fill="#fbbf24" font-size="11" text-anchor="middle">{b}</text>')
    p.append('<text x="692" y="300" fill="#fda4af" font-size="10.5" text-anchor="middle">Prevents diffusion</text><text x="692" y="314" fill="#fda4af" font-size="10.5" text-anchor="middle">hypoxia</text>')
    p.append('<text x="410" y="458" fill="#94a3b8" font-size="10.5" text-anchor="middle">Open mouth sign: child keeps the mouth open himself, so no mouth props</text></svg>')
    return "".join(p)


def _svg_ch22_drugs():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="MIDAZOLAM DOSE CARD AND DURATION OF SEDATIVES (TPD p246-252)")]
    p.append(_panel(24, 50, 300, 400, "MIDAZOLAM IN CHILDREN"))
    for i, (r, d, t, col) in enumerate([("ORAL", "0.5-0.75 mg/kg", "Mixture 20-30 min before", "#38bdf8"), ("INTRANASAL", "0.2-0.4 mg/kg", "Onset 10-15 min", "#a78bfa"), ("RECTAL", "0.3-0.4 mg/kg", "Max 10 mg, 10 min before", "#fb923c")]):
        y = 92 + i * 100
        p.append(f'<rect x="44" y="{y}" width="260" height="86" rx="8" fill="#13223e" stroke="{col}" stroke-width="1.8"/><text x="174" y="{y + 24}" fill="{col}" font-size="12" font-weight="700" text-anchor="middle">{r}</text><text x="174" y="{y + 50}" fill="#e2e8f0" font-size="18" font-weight="700" text-anchor="middle">{d}</text><text x="174" y="{y + 72}" fill="#94a3b8" font-size="11" text-anchor="middle">{t}</text>')
    p.append('<text x="174" y="414" fill="#fbbf24" font-size="11" text-anchor="middle">Reversal: flumazenil 0.01 mg/kg</text><text x="174" y="432" fill="#94a3b8" font-size="10.5" text-anchor="middle">Paradox: Angry Child Syndrome (IV)</text>')
    p.append(_panel(340, 50, 456, 400, "DURATION OF ACTION (LONGEST VALUE)"))
    d = [("Propofol", 15, "10-15 min", "#34d399"), ("Methohexital", 15, "10-15 min", "#34d399"), ("Midazolam", 30, "20-30 min", "#38bdf8"), ("Ketamine", 30, "15-30 min", "#38bdf8"), ("Fentanyl", 60, "30-60 min", "#fbbf24"), ("Meperidine", 240, "2-4 h", "#fb923c"), ("Morphine", 240, "2-4 h (text 3-4 h)", "#fb923c"), ("Chloral hydrate", 300, "2-5 h (oral)", "#fb7185"), ("Lorazepam", 480, "6-8 h", "#f43f5e"), ("Diazepam", 480, "1-8 h", "#f43f5e")]
    for i, (n, v, t, col) in enumerate(d):
        y = 92 + i * 33
        bw = v / 480 * 200
        p.append(f'<text x="446" y="{y + 15}" fill="#e2e8f0" font-size="11" text-anchor="end">{n}</text><rect x="454" y="{y}" width="{bw:.1f}" height="21" rx="4" fill="{col}"/><text x="{454 + bw + 8:.1f}" y="{y + 15}" fill="#94a3b8" font-size="10.5">{t}</text>')
    p.append('<text x="568" y="436" fill="#94a3b8" font-size="10.5" text-anchor="middle">Bars to scale, maximum 8 hours</text></svg>')
    return "".join(p)


def _svg_ch22_rescue():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="AIRWAY OBSTRUCTION LADDER AND REVERSAL AGENTS (TPD p249-253)")]
    st = [("1. Reposition", "Head tilt, chin lift, jaw thrust", "#34d399"), ("2. Airway adjuncts", "If obstruction persists", "#38bdf8"), ("3. Suspend drug", "No further administration", "#fbbf24"), ("4. Bag-mask", "Positive ventilation", "#fb923c"), ("5. Intubation", "If not corrected", "#f43f5e")]
    for i, (a, b, col) in enumerate(st):
        x, y = 30 + i * 46, 372 - i * 72
        p.append(_box(x, y, 250, 58, col, [(a, col, True), (b, "#e2e8f0", False)], 12.5))
    p.append(_lines(34, 80, ["Signs: stridor or snoring,", "rocking chest movements,", "absent breath sounds"], 11, 18, "#fda4af"))
    p.append(_panel(500, 50, 296, 176, "REVERSAL AGENTS"))
    p.append('<text x="516" y="104" fill="#38bdf8" font-size="13" font-weight="700">Flumazenil: benzodiazepines</text><text x="516" y="124" fill="#e2e8f0" font-size="11.5">0.01 mg/kg, repeat up to 4 times</text>')
    p.append('<text x="516" y="160" fill="#fbbf24" font-size="13" font-weight="700">Naloxone: opioids</text><text x="516" y="180" fill="#e2e8f0" font-size="11.5">0.1 mg/kg under 20 kg</text><text x="516" y="198" fill="#e2e8f0" font-size="11.5">2 mg over 20 kg, IV preferred</text>')
    p.append(_panel(500, 242, 296, 208, "DANGER LIMITS"))
    for i, (a, b, c) in enumerate([("PaCO2", "above 44 mm Hg", "Hypercarbia"), ("PaO2", "below 60 mm Hg", "Hypoxemia"), ("SpO2", "below 90 percent", "Hypoxemia")]):
        y = 300 + i * 48
        p.append(f'<text x="516" y="{y}" fill="#fb7185" font-size="14" font-weight="700">{a}</text><text x="572" y="{y}" fill="#e2e8f0" font-size="12">{b}</text><text x="784" y="{y}" fill="#94a3b8" font-size="11" text-anchor="end">{c}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch22_ga():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="GENERAL ANESTHESIA TIMELINE AND THE CHILD AIRWAY (TOP p168-174)")]
    p.append('<line x1="50" y1="140" x2="776" y2="140" stroke="#94a3b8" stroke-width="3"/>')
    ev = [("2 weeks", "Health", "assessment", "#34d399"), ("6-8 h", "Solids", "stopped", "#fbbf24"), ("2-3 h", "Clear liquids", "stopped", "#fbbf24"), ("30 min", "Atropine IM", "0.02 mg/kg", "#38bdf8"), ("2-5 min", "100% oxygen", "", "#38bdf8"), ("0", "INDUCTION", "", "#f43f5e"), ("+3 h", "Clear fluids", "", "#34d399"), ("3 months", "Recall", "", "#34d399")]
    for i, (t, a, b, col) in enumerate(ev):
        x = 66 + i * 98
        p.append(f'<circle cx="{x}" cy="140" r="9" fill="{col}"/><text x="{x}" y="116" fill="{col}" font-size="12.5" font-weight="700" text-anchor="middle">{t}</text><text x="{x}" y="170" fill="#e2e8f0" font-size="10.5" text-anchor="middle">{a}</text><text x="{x}" y="184" fill="#e2e8f0" font-size="10.5" text-anchor="middle">{b}</text>')
    p.append('<text x="213" y="80" fill="#94a3b8" font-size="11" text-anchor="middle">BEFORE</text><text x="703" y="80" fill="#94a3b8" font-size="11" text-anchor="middle">AFTER</text>')
    p.append(_panel(24, 206, 370, 246, "CHILD AIRWAY"))
    p.append('<path d="M96 252 Q170 238 176 276 L176 300 L186 330 L180 356 L186 430 M96 292 Q118 278 142 292 Q152 304 146 322 L154 356 L148 430" fill="none" stroke="#e2e8f0" stroke-width="2.5"/><path d="M98 290 Q122 262 150 290 Q134 300 98 290 Z" fill="#4c0519" stroke="#fb7185" stroke-width="2"/>')
    p.append('<path d="M150 332 L182 332" stroke="#38bdf8" stroke-width="3"/><path d="M152 356 L182 356" stroke="#fbbf24" stroke-width="3" stroke-dasharray="4 3"/>')
    p.append('<path d="M128 278 L214 262 M182 332 L214 316 M182 356 L214 362" stroke="#94a3b8"/>')
    p.append(_lines(218, 260, ["Relatively large tongue:", "obstructs easily"], 10.5, 14, "#fda4af") + _lines(218, 314, ["Vocal cords"], 10.5, 14, "#38bdf8") + _lines(218, 360, ["Narrowest part:", "below the vocal cords"], 10.5, 14, "#fbbf24") + _lines(218, 412, ["Shorter trachea, less", "cartilage in lower airway"], 10.5, 14))
    p.append(_panel(410, 206, 386, 246, "KEY LISTS"))
    p.append(_lines(426, 256, ["STATICS: Scope, Tube, Airway, Tape,", "Introducer, Connector, Suction"], 11.5, 18, "#38bdf8"))
    p.append(_lines(426, 308, ["No thiopental in: respiratory obstruction,", "shock, severe asthma, porphyria"], 11.5, 18, "#fb7185"))
    p.append(_lines(426, 360, ["Bradycardia is serious: output depends", "on heart rate, not stroke volume"], 11.5, 18, "#fbbf24"))
    p.append(_lines(426, 412, ["Day care anesthesia: ASA I and II only"], 11.5, 18, "#34d399"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch23_dental_home():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="SPECIAL HEALTH CARE NEEDS: AAPD HEADINGS AND GUIDANCE LADDER (TPD p255-258)")]
    p.append('<path d="M250 190 L322 140 L394 190 L394 256 L250 256 Z" fill="#13223e" stroke="#fbbf24" stroke-width="2.5"/>')
    p.append('<text x="322" y="212" fill="#fbbf24" font-size="15" font-weight="700" text-anchor="middle">DENTAL HOME</text><text x="322" y="234" fill="#e2e8f0" font-size="10.5" text-anchor="middle">individualized care</text>')
    items = [(30, 60, "Scheduling", "SHCN, longer visit"), (240, 60, "Assessment", "history, caries risk"), (450, 60, "Consultation", "physician"), (30, 172, "Communication", "directly to patient"), (450, 172, "Informed consent", "signed, witnessed"), (30, 284, "Behavior guidance", "see ladder"), (240, 284, "Prevention", "sealants, fluoride"), (450, 284, "Barriers", "community resources")]
    for x, y, a, b in items:
        p.append(_box(x, y, 164, 54, "#38bdf8", [(a, "#38bdf8", True), (b, "#e2e8f0", False)], 11.5))
        cx, cy = x + 82, y + 27
        ex, ey = {30: 250, 240: 322, 450: 394}[x], {60: 160, 172: 210, 284: 256}[y]
        sx = {30: x + 164, 240: cx, 450: x}[x]
        sy = {60: y + 54, 172: cy, 284: y}[y] if x == 240 else cy
        if x == 240 and y == 60:
            ey = 140
        if x != 240 and y == 60:
            ex = 280 if x == 30 else 364
        p.append(f'<line x1="{sx}" y1="{sy}" x2="{ex}" y2="{ey}" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="4 3"/>')
    for i, (a, b, col) in enumerate([("3. Sedation or GA", "if not feasible or effective", "#f43f5e"), ("2. Stabilization", "if guidance not adequate", "#fbbf24"), ("1. Basic guidance", "with parent's assistance", "#34d399")]):
        p.append(_box(636, 60 + i * 100, 164, 62, col, [(a, col, True), (b, "#e2e8f0", False)], 11))
        if i:
            y = 60 + i * 100
            p.append(f'<path d="M718 {y - 4} L718 {y - 26}" stroke="#fbbf24" stroke-width="2"/><path d="M712 {y - 24} L718 {y - 35} L724 {y - 24} Z" fill="#fbbf24"/>')
    p.append(_panel(24, 358, 772, 96, "DENTALLY HANDICAPPED (AAPD 1996): PAIN, INFECTION OR LACK OF FUNCTIONAL DENTITION THAT"))
    for x, t in [(152, "Restricts adequate diet"), (410, "Delays or alters growth"), (668, "Inhibits a major life activity")]:
        p.append(f'<text x="{x}" y="420" fill="#e2e8f0" font-size="13" font-weight="700" text-anchor="middle">{t}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch23_cp_position():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="CHAIR POSITION IN CEREBRAL PALSY; STEPS IN MENTAL RETARDATION (TPD p255-256)")]
    p.append(_panel(24, 50, 500, 400, "CEREBRAL PALSY"))
    p.append('<path d="M112 190 L238 306 L420 306 L420 324 L230 324 L98 204 Z" fill="#1e3a5f" stroke="#38bdf8" stroke-width="2"/><path d="M296 324 L296 384 M250 384 L342 384" stroke="#38bdf8" stroke-width="7" stroke-linecap="round"/>')
    p.append('<path d="M158 208 L252 286 L402 290" fill="none" stroke="#e2e8f0" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/><path d="M158 208 L252 286 L402 290" fill="none" stroke="#13223e" stroke-width="23" stroke-linecap="round" stroke-linejoin="round"/><path d="M178 214 L250 268" stroke="#fb7185" stroke-width="7" stroke-linecap="round"/>')
    p.append('<circle cx="130" cy="176" r="26" fill="#13223e" stroke="#e2e8f0" stroke-width="2.5"/><path d="M104 152 A36 36 0 0 0 100 196" fill="none" stroke="#fbbf24" stroke-width="6" stroke-linecap="round"/><rect x="142" y="154" width="15" height="15" fill="#34d399" transform="rotate(38 149 161)"/>')
    labs = [(40, 104, "Head stabilized", 60, 110, 98, 158, "#fbbf24"), (182, 116, "Rubber dam", 206, 122, 156, 156, "#34d399"), (300, 176, "Arms and legs close to the body", 330, 182, 224, 246, "#fb7185"), (300, 232, "Midline of the chair", 330, 238, 330, 282, "#e2e8f0"), (40, 292, "Back slightly elevated", 100, 280, 150, 244, "#38bdf8")]
    for x, y, t, a, b, c, d, col in labs:
        p.append(f'<text x="{x}" y="{y}" fill="{col}" font-size="11.5" font-weight="700">{t}</text><line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{col}" stroke-width="1.2"/>')
    p.append('<text x="274" y="414" fill="#fda4af" font-size="11.5" text-anchor="middle">Warn before movement, noise or light; introduce stimuli slowly</text><text x="274" y="434" fill="#94a3b8" font-size="11" text-anchor="middle">Or treat in the wheelchair; transfer by two person lift</text>')
    p.append(_panel(540, 50, 256, 400, "MENTAL RETARDATION"))
    p.append(_lines(556, 104, ["1. Brief office tour", "2. Introduce the staff", "3. Bring a favorite toy", "4. Speak slowly, repeat", "5. One instruction at a time", "6. Listen; watch gestures", "7. Parent in the operatory", "8. Praise each success", "9. Short appointment", "10. Easy to difficult", "11. Early in the day"], 12.5, 30))
    p.append('</svg>')
    return "".join(p)


def _svg_ch23_senses():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="AUTISM, VISUAL IMPAIRMENT AND HEARING LOSS: WHICH CHANNEL TO USE (TPD p256-259)")]
    cols = [("AUTISM", "#a78bfa", "ROUTINE AND REWARD", ["Keep surroundings the same", "Positive reinforcement", "Early: sweet foods", "Later: pat or hug"], ["Sudden movements", "Changes in routine"]),
            ("VISUAL IMPAIRMENT", "#38bdf8", "TOUCH, TASTE, SMELL", ["Feel-show-do, Braille", "Describe before each step", "Rubber cup on fingernail", "Keep eyeglasses on"], ["Touching without warning", "Sight references, loud noise"]),
            ("HEARING LOSS", "#34d399", "SIGHT", ["Face him, speak slowly", "Lip reading, sign, writing", "Welcome letter before visit", "Adjust hearing aid first"], ["Shouting", "Leaving without explaining"])]
    for i, (t, col, ch, do, no) in enumerate(cols):
        x = 24 + i * 262
        c = x + 124
        p.append(f'<rect x="{x}" y="50" width="248" height="354" rx="10" fill="#101a33" stroke="{col}" stroke-width="2"/><text x="{c}" y="76" fill="{col}" font-size="14" font-weight="700" text-anchor="middle">{t}</text>')
        if i == 0:
            p.append(f'<path d="M{c - 26} 118 A27 27 0 1 1 {c - 12} 138" fill="none" stroke="{col}" stroke-width="4"/><path d="M{c - 38} 114 L{c - 26} 128 L{c - 17} 112 Z" fill="{col}"/>')
        elif i == 1:
            for r in range(3):
                for q in range(2):
                    fill = col if (r, q) in ((0, 0), (1, 0), (2, 1)) else "none"
                    p.append(f'<circle cx="{c - 11 + q * 22}" cy="{96 + r * 20}" r="7" fill="{fill}" stroke="{col}" stroke-width="2"/>')
        else:
            p.append(f'<path d="M{c - 36} 116 Q{c} 84 {c + 36} 116 Q{c} 148 {c - 36} 116 Z" fill="none" stroke="{col}" stroke-width="3"/><circle cx="{c}" cy="116" r="10" fill="{col}"/>')
        p.append(f'<text x="{c}" y="172" fill="#fbbf24" font-size="12.5" font-weight="700" text-anchor="middle">{ch}</text><text x="{x + 16}" y="202" fill="#34d399" font-size="11.5" font-weight="700">DO</text>')
        p.append(_lines(x + 16, 224, do, 11.5, 22) + f'<text x="{x + 16}" y="328" fill="#f43f5e" font-size="11.5" font-weight="700">AVOID</text>' + _lines(x + 16, 350, no, 11.5, 22))
    p.append('<text x="410" y="438" fill="#fbbf24" font-size="12" text-anchor="middle">Blindness: acuity not above 20/200 in the better eye with lenses, or field no greater than 20 degrees</text></svg>')
    return "".join(p)


def _svg_ch23_adolescent_map():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="ADOLESCENT: DENTAL TIMELINE AND EXAMINATION MAP (TOP p176-181)")]
    f = lambda a: 70 + (a - 11) / 15 * 690
    p.append('<line x1="60" y1="130" x2="770" y2="130" stroke="#94a3b8" stroke-width="3"/>')
    p.append(f'<rect x="{f(17):.0f}" y="122" width="{f(21) - f(17):.0f}" height="16" fill="#38bdf8" opacity="0.75"/><text x="{f(19):.0f}" y="104" fill="#38bdf8" font-size="12" font-weight="700" text-anchor="middle">17-21: third molars erupt</text>')
    for a, rows, col, up in [(12, ["Permanent teeth", "erupted"], "#34d399", True), (13, ["Second molars", "at the latest"], "#34d399", False), (16, ["Roots complete", "except third molars"], "#fbbf24", False), (25, ["Third molar", "roots complete"], "#f43f5e", False)]:
        x = f(a)
        p.append(f'<circle cx="{x:.0f}" cy="130" r="8" fill="{col}"/>')
        y = 76 if up else 156
        p.append(f'<text x="{x:.0f}" y="{112 if up else 156}" fill="{col}" font-size="13" font-weight="700" text-anchor="middle">{a}</text>')
        p.append(_lines(x, y if up else y + 16, rows, 10.5, 14, anchor="middle"))
    p.append(_panel(24, 204, 772, 248, "WHAT THE FINDING SUGGESTS"))
    left = [("Skin: acne", "Antibiotics"), ("Mucosa: erythema", "Smoking, STD"), ("Buccal: hyperkeratosis", "Smokeless tobacco"), ("Tongue: coating, odor", "Smoking, poor hygiene, fungus"), ("Breath: acetone, alcohol", "Dieting, alcohol, diabetes")]
    right = [("Gingiva: inflammation", "Hormones, contraceptive"), ("Teeth: erosion", "Bulimia"), ("Teeth: wear facets", "TMJ disorder, bruxism"), ("Teeth: stains", "Tobacco"), ("Teeth: discoloration", "Pulp damage from trauma")]
    for x, rows in ((44, left), (420, right)):
        for i, (a, b) in enumerate(rows):
            y = 256 + i * 40
            p.append(f'<text x="{x}" y="{y}" fill="#e2e8f0" font-size="12">{a}</text>' + _arrow(x + 146, y - 4, x + 172, y - 4, "#94a3b8") + f'<text x="{x + 182}" y="{y}" fill="#fbbf24" font-size="12" font-weight="700">{b}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch23_identity():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="IDENTITY IN ADOLESCENCE: FIVE PERSONALITY TYPES (TOP p177-182)")]
    ty = [("SELF-DIRECTED", "#34d399", ["Leader, achiever", "Conscientious", "Self-critical", "Strong-willed"]), ("ADAPTIVE", "#38bdf8", ["Friendly, outgoing", "Leads naturally", "Successful", "conformist"]), ("SUBMISSIVE", "#fbbf24", ["Follower", "Avoids conflict", "Seeks approval", "Sense of duty"]), ("DEFIANT", "#f43f5e", ["Openly hostile", "Poor school work", "Bears a grudge", "Negative identity"]), ("UNADJUSTED", "#fb923c", ["Anxious, insecure", "Unhappy", "Needs help", "Identity confusion"])]
    for i, (t, col, rows) in enumerate(ty):
        x = 24 + i * 156
        p.append(f'<rect x="{x}" y="54" width="148" height="148" rx="8" fill="#13223e" stroke="{col}" stroke-width="2"/><text x="{x + 74}" y="80" fill="{col}" font-size="13" font-weight="700" text-anchor="middle">{t}</text>')
        p.append(_lines(x + 74, 108, rows, 11.5, 24, anchor="middle"))
    for x, w, col, t in [(24, 304, "#34d399", "WELL DEVELOPED IDENTITY"), (336, 148, "#fbbf24", "NOT STRONG"), (492, 304, "#f43f5e", "NO STABLE IDENTITY")]:
        p.append(f'<rect x="{x}" y="212" width="{w}" height="24" rx="5" fill="{col}" opacity="0.85"/><text x="{x + w / 2}" y="229" fill="#0b1329" font-size="11.5" font-weight="700" text-anchor="middle">{t}</text>')
    for i, (a, b, c) in enumerate([("EARLY", "Casts off", "childhood role"), ("MIDDLE", "Teenage subculture,", "peer group identity"), ("LATE", "Emergence of", "adult behavior")]):
        x = 24 + i * 262
        p.append(_box(x, 256, 248, 70, "#a78bfa", [(a, "#a78bfa", True), (b, "#e2e8f0", False), (c, "#e2e8f0", False)], 11.5))
        if i < 2:
            p.append(f'<path d="M{x + 249} 286 L{x + 260} 291 L{x + 249} 296 Z" fill="#fbbf24"/>')
    p.append(_panel(24, 344, 772, 108, "ROLE OF THE DENTIST"))
    p.append(_lines(44, 394, ["Firm but kind, not authoritarian", "Parent surrogate, not the parent"], 12.5, 28) + _lines(420, 394, ["Lets him make his own appointments", "Respects him; does not embarrass him"], 12.5, 28))
    p.append('</svg>')
    return "".join(p)


def _svg_ch38_classification():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="CLASSIFICATION OF DENTAL CARIES (TPD p466-468; TOP p186-188)")]
    p.append(_box(320, 50, 180, 36, "#f43f5e", [("DENTAL CARIES", "#fecdd3", True)], 13))
    p.append(_arrow(360, 86, 210, 112))
    p.append(_arrow(460, 86, 610, 112))
    p.append(_panel(20, 112, 380, 362, "TPD: SEVEN BASES", "#38bdf8"))
    p.append(_panel(420, 112, 380, 362, "TOP: FOUR BASES", "#fbbf24"))
    left = [("Occurrence", "Incipient, recurrent, residual"), ("Speed", "Acute, chronic"), ("Location", "Pit and fissure, smooth, root"),
            ("Direction", "Forward, backward"), ("Age", "Early childhood, adolescent, senile"), ("Surfaces", "Simple 1, compound 2, complex over 2"), ("Surface type", "Occlusal, proximal")]
    for i, (a, b) in enumerate(left):
        y = 150 + i * 44
        p.append(f'<rect x="34" y="{y}" width="352" height="36" rx="6" fill="#13223e"/>')
        p.append(f'<text x="46" y="{y + 23}" fill="#7dd3fc" font-size="11.5" font-weight="700">{a}</text>')
        p.append(f'<text x="136" y="{y + 23}" fill="#e2e8f0" font-size="11">{b}</text>')
    right = [("A. Anatomic site", ["Occlusal; smooth (proximal, cervical)", "Root: Billings grades 1 to 4"]),
             ("B. Severity", ["Incipient (white spot); occult (hidden)", "Cavitation"]),
             ("C. Progression", ["Arrested (eburnation); recurrent", "Radiation caries"]),
             ("D. Chronology: 4-8, 11-19, 55-65 years", ["Early childhood; linear enamel", "Teenage; adult"])]
    for i, (a, rows) in enumerate(right):
        y = 150 + i * 78
        p.append(f'<rect x="434" y="{y}" width="352" height="68" rx="6" fill="#13223e"/>')
        p.append(f'<text x="446" y="{y + 20}" fill="#fcd34d" font-size="11.5" font-weight="700">{a}</text>')
        p.append(_lines(446, y + 38, rows, 11, 17))
    p.append('</svg>')
    return "".join(p)


def _svg_ch38_decline():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="WHY CARIES DECLINED: SIGNIFICANCE RATINGS (TPD p487)")]
    rows = [("Fluoride toothpastes", 95, "#34d399"), ("Water fluoridation", 85, "#34d399"), ("Fluoride tablets", 50, "#34d399"),
            ("Better brushing habits", 80, "#38bdf8"), ("Professional plaque removal", 50, "#38bdf8"),
            ("Reduced sugar frequency", 55, "#fbbf24"), ("Improved nutrition", 35, "#fbbf24"), ("Sugar substitutes", 30, "#fbbf24"), ("Reduced sugar amount", 20, "#fbbf24"),
            ("Better dental materials", 40, "#c4b5fd"), ("Pit and fissure sealants", 25, "#c4b5fd")]
    for i, (n, v, col) in enumerate(rows):
        y = 62 + i * 34
        p.append(f'<text x="228" y="{y + 16}" fill="#e2e8f0" font-size="11.5" text-anchor="end">{n}</text>')
        p.append(f'<rect x="240" y="{y}" width="500" height="22" rx="4" fill="#13223e"/>')
        p.append(f'<rect x="240" y="{y}" width="{v * 5}" height="22" rx="4" fill="{col}" fill-opacity="0.8"/>')
        p.append(f'<text x="{250 + v * 5}" y="{y + 16}" fill="#f8fafc" font-size="11.5" font-weight="700">{v}</text>')
    for i, (n, col) in enumerate([("Fluoride", "#34d399"), ("Plaque", "#38bdf8"), ("Diet", "#fbbf24"), ("Miscellaneous", "#c4b5fd")]):
        p.append(f'<rect x="{190 + i * 120}" y="446" width="12" height="12" fill="{col}"/><text x="{208 + i * 120}" y="457" fill="#e2e8f0" font-size="11">{n}</text>')
    p.append('<text x="410" y="484" fill="#94a3b8" font-size="11" text-anchor="middle">Decline also occurred in industrialized countries without water fluoridation (TPD p486)</text></svg>')
    return "".join(p)


def _svg_ch38_theories():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="THEORIES OF DENTAL CARIES (TPD p469-470)")]
    items = [("Legend of the Worm", "About 5000 BC", "Sumerian text"), ("Humoral", "Galen", "Four humors"), ("Vital", "Late 18th century", "From within the tooth"),
             ("Chemical", "Robertson 1835", "Acid, no organisms"), ("Parasitic", "Erdl 1843", "Filamentous parasites"),
             ("Chemoparasitic", "Miller 1889", "Acid plus organisms"), ("Proteolytic", "Gottlieb 1947", "Organic matrix first"), ("Sulfatase", "Pincus 1950", "Sulfuric acid"),
             ("Proteolysis-chelation", "Schatz 1955", "Both together"), ("Phosphorylation", "Complexing", "Loss of phosphate")]
    for i, (a, b, c) in enumerate(items):
        x, y = 20 + (i % 5) * 158, 56 + (i // 5) * 118
        col = "#f43f5e" if a == "Chemoparasitic" else "#38bdf8"
        p.append(_box(x, y, 148, 88, col, [(a, "#fda4af" if col == "#f43f5e" else "#7dd3fc", True), (b, "#fcd34d", False), (c, "#e2e8f0", False)], 11.5))
    p.append(_panel(20, 296, 780, 164, "MILLER'S CHEMOPARASITIC THEORY: TWO STAGES"))
    steps = [("Carbohydrate", "lodged on teeth"), ("Organisms", "ferment to acid"), ("Stage 1", "decalcification"), ("Stage 2", "residue dissolved"), ("Cavity", "proteolytic enzymes")]
    for i, (a, b) in enumerate(steps):
        x = 36 + i * 153
        p.append(_box(x, 340, 128, 62, "#fbbf24", [(a, "#fcd34d", True), (b, "#e2e8f0", False)], 11.5))
        if i < 4:
            p.append(_arrow(x + 129, 371, x + 152, 371))
    p.append('<text x="410" y="436" fill="#94a3b8" font-size="11" text-anchor="middle">Not a single species: multiple microbial activities, acid production and protein degradation</text></svg>')
    return "".join(p)


def _svg_ch38_stephan():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="KEYES CIRCLES AND THE STEPHAN CURVE (TPD p470-473)")]
    for cx, cy, col, t, tx, ty in [(160, 160, "#38bdf8", "HOST (tooth)", 160, 100), (110, 245, "#34d399", "AGENT", 78, 282), (210, 245, "#fbbf24", "SUBSTRATE", 246, 282)]:
        p.append(f'<circle cx="{cx}" cy="{cy}" r="84" fill="{col}" fill-opacity="0.16" stroke="{col}" stroke-width="2"/>')
        p.append(f'<text x="{tx}" y="{ty}" fill="{col}" font-size="12" font-weight="700" text-anchor="middle">{t}</text>')
    p.append('<text x="160" y="222" fill="#fecdd3" font-size="13" font-weight="700" text-anchor="middle">CARIES</text>')
    p.append(_lines(160, 366, ["Keyes and Jordan 1960: three primary factors", "Newbrun 1982: secondary factors", "set the rate of progression"], 11, 18, anchor="middle"))
    x0, y0 = 390, 370
    def yy(ph): return y0 - (ph - 4) * 90
    p.append(f'<line x1="{x0}" y1="{y0}" x2="790" y2="{y0}" stroke="#94a3b8" stroke-width="1.5"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="72" stroke="#94a3b8" stroke-width="1.5"/>')
    for ph in (4, 5, 6, 7):
        p.append(f'<text x="{x0 - 10}" y="{yy(ph) + 4}" fill="#94a3b8" font-size="11" text-anchor="end">{ph}</text>')
    p.append(f'<rect x="{x0}" y="{yy(5.5)}" width="400" height="{y0 - yy(5.5)}" fill="#f43f5e" fill-opacity="0.10"/>')
    p.append(f'<line x1="{x0}" y1="{yy(5.5)}" x2="790" y2="{yy(5.5)}" stroke="#f43f5e" stroke-width="1.8" stroke-dasharray="7 5"/>')
    p.append(f'<path d="M{x0} {yy(6.7)} L{x0 + 60} {yy(6.7)} C{x0 + 78} {yy(6.5)} {x0 + 84} {yy(4.9)} {x0 + 112} {yy(4.8)} C{x0 + 170} {yy(4.85)} {x0 + 215} {yy(5.9)} {x0 + 300} {yy(6.5)} S{x0 + 370} {yy(6.7)} {x0 + 400} {yy(6.7)}" fill="none" stroke="#38bdf8" stroke-width="3"/>')
    p.append(f'<text x="{x0 + 8}" y="{yy(6.7) - 12}" fill="#7dd3fc" font-size="11" font-weight="700">1. Resting pH 6-7</text>')
    p.append(f'<text x="{x0 + 92}" y="{yy(6.15)}" fill="#7dd3fc" font-size="11" font-weight="700">2. Rapid fall</text>')
    p.append(f'<text x="786" y="{yy(5.5) + 16}" fill="#fda4af" font-size="11" font-weight="700" text-anchor="end">3. Critical pH about 5.5</text>')
    p.append(f'<text x="786" y="{yy(6.95)}" fill="#7dd3fc" font-size="11" font-weight="700" text-anchor="end">4. Recovery 30-60 min</text>')
    p.append(f'<text x="{x0 + 250}" y="{yy(4.4)}" fill="#fda4af" font-size="11" text-anchor="middle">Demineralization</text>')
    p.append(f'<text x="{x0 + 200}" y="{y0 + 22}" fill="#94a3b8" font-size="11" text-anchor="middle">Time after a glucose rinse (10 mL, 10 percent, 10 seconds)</text>')
    p.append(f'<text x="{x0 + 200}" y="{y0 + 48}" fill="#94a3b8" font-size="10.5" text-anchor="middle">Schematic shape; Stephan and Miller 1944</text></svg>')
    return "".join(p)


def _svg_ch38_histology():
    p = [_SVG_OPEN.format(w=820, h=510), _TITLE.format(x=410, t="ZONES OF ENAMEL AND DENTINAL CARIES (TPD p473-475)")]
    p.append('<rect x="40" y="60" width="350" height="180" fill="#dbeafe" fill-opacity="0.16" stroke="#93c5fd"/><rect x="40" y="240" width="350" height="200" fill="#fcd34d" fill-opacity="0.13" stroke="#fbbf24"/>')
    p.append('<path d="M85 60 L345 60 L215 236 Z" fill="#7dd3fc" fill-opacity="0.55"/><path d="M103 60 L327 60 L215 212 Z" fill="#78350f"/><path d="M125 60 L305 60 L215 180 Z" fill="#fb7185"/><rect x="85" y="60" width="260" height="16" fill="#e2e8f0"/>')
    p.append('<path d="M110 240 L320 240 L215 430 Z" fill="#fde68a" fill-opacity="0.45"/><path d="M127 240 L303 240 L215 399 Z" fill="#38bdf8" fill-opacity="0.75"/><path d="M147 240 L283 240 L215 363 Z" fill="#a78bfa"/><path d="M166 240 L264 240 L215 328 Z" fill="#f43f5e"/><path d="M186 240 L244 240 L215 290 Z" fill="#450a0a"/>')
    p.append('<text x="48" y="232" fill="#bfdbfe" font-size="11">ENAMEL</text><text x="48" y="430" fill="#fcd34d" font-size="11">DENTIN</text>')
    en = [("Surface zone", "1-10% mineral loss, negative birefringence", "#e2e8f0", 300, 68), ("Body of lesion", "Pores 5% at edge to 25%, positive", "#fb7185", 250, 110),
          ("Dark (positive) zone", "Pores 2-4%, filled with air", "#d97706", 266, 134), ("Translucent zone", "Pores 1% (normal 0.1%), advancing front", "#7dd3fc", 270, 158)]
    for i, (a, b, col, px, py) in enumerate(en):
        y = 74 + i * 42
        p.append(f'<line x1="{px}" y1="{py}" x2="440" y2="{y}" stroke="{col}" stroke-width="1"/><text x="446" y="{y + 1}" fill="{col}" font-size="12" font-weight="700">{a}</text><text x="446" y="{y + 16}" fill="#e2e8f0" font-size="10.5">{b}</text>')
    de = [("1. Decomposed dentin", "Coalesced liquefaction foci", "#fca5a5", 218, 256), ("2. Bacterial invasion", "Ballooned tubules: liquefaction foci", "#f43f5e", 224, 300),
          ("3. Demineralization", "Intertubular matrix affected", "#a78bfa", 224, 336), ("4. Dentinal sclerosis", "Translucent; blocks the advance", "#38bdf8", 224, 374), ("5. Fatty degeneration", "Innermost", "#fde68a", 220, 412)]
    for i, (a, b, col, px, py) in enumerate(de):
        y = 262 + i * 42
        p.append(f'<line x1="{px}" y1="{py}" x2="440" y2="{y}" stroke="{col}" stroke-width="1"/><text x="446" y="{y + 1}" fill="{col}" font-size="12" font-weight="700">{a}</text><text x="446" y="{y + 16}" fill="#e2e8f0" font-size="10.5">{b}</text>')
    p.append('<text x="410" y="488" fill="#94a3b8" font-size="11" text-anchor="middle">Smooth surface lesion: base on the enamel surface, apex toward dentin; spreads laterally at the junction</text></svg>')
    return "".join(p)


def _svg_ch38_saliva():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="HOW SALIVA PROTECTS THE TOOTH (TPD p475-477)")]
    cards = [("CLEARANCE", ["0.3 mL/min unstimulated flow", "Faster than bacterial generation"], "#38bdf8"),
             ("MINERALS AND FLUORIDE", ["Calcium, phosphate: remineralize", "Fluoride 0.01-0.03 ppm"], "#34d399"),
             ("ANTIBACTERIAL", ["Lysozyme, lactoperoxidase", "Lactoferrin, IgA"], "#fbbf24"),
             ("AGGLUTININS", ["Glycoproteins clump bacteria", "Gibbons 1970"], "#c4b5fd"),
             ("STATHERIN AND PRPs", ["Statherin 5,380; 43 amino acids", "Keep saliva supersaturated"], "#fb7185"),
             ("BUFFER", ["Bicarbonate most powerful", "Diffuses into plaque"], "#2dd4bf")]
    for i, (t, rows, col) in enumerate(cards):
        x, y = (20 if i % 2 == 0 else 560), 60 + (i // 2) * 124
        p.append(_arrow(410 + (-58 if i % 2 == 0 else 58), 180 + (i // 2) * 52, (262 if i % 2 == 0 else 558), y + 52, col))
        p.append(_panel(x, y, 240, 104, t, col))
        p.append(_lines(x + 120, y + 56, rows, 11, 20, anchor="middle"))
    p.append('<path d="M410 86 C450 160 484 206 484 258 A74 74 0 0 1 336 258 C336 206 370 160 410 86 Z" fill="#0c4a6e" stroke="#38bdf8" stroke-width="2.5"/>')
    p.append('<text x="410" y="246" fill="#e0f2fe" font-size="15" font-weight="700" text-anchor="middle">SALIVA</text><text x="410" y="266" fill="#bae6fd" font-size="11" text-anchor="middle">six defences</text></svg>')
    return "".join(p)


def _svg_ch38_diet():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="LANDMARK DIET AND CARIES STUDIES (TPD p478-479)")]
    cols = [("HOPEWOOD HOUSE", "#34d399", ["NSW, Australia, 1942", "Children, natural diet", "No refined carbohydrate", "Followed 10 years", "DMF 1.6 versus 10.7", "Caries free 53% versus 0.4%", "Oral hygiene was poor"], "Remove sugar"),
            ("VIPEHOLM", "#fbbf24", ["Lund, Sweden, 1939", "436 patients", "Control and 6 groups", "Sucrose 300 g; bread 345 g", "Chocolate 65 g; caramel 22", "Toffee 8 or 24", "Effect reversed on withdrawal"], "Sticky, between meals"),
            ("TURKU", "#38bdf8", ["Finland, 1975", "125 subjects, own choice", "Sucrose, fructose, xylitol", "Year 1: sucrose = fructose", "Year 2: sucrose rose further", "Xylitol: almost no caries", "White spots remineralized"], "Xylitol wins")]
    for i, (t, col, rows, res) in enumerate(cols):
        x = 20 + i * 264
        p.append(_panel(x, 54, 252, 268, t, col))
        p.append(_lines(x + 126, 104, rows, 11.5, 23, anchor="middle"))
        p.append(f'<rect x="{x + 16}" y="270" width="220" height="38" rx="6" fill="{col}" fill-opacity="0.18" stroke="{col}"/><text x="{x + 126}" y="294" fill="#f8fafc" font-size="13" font-weight="700" text-anchor="middle">{res}</text>')
    p.append(_panel(20, 338, 384, 132, "EXPERIMENTAL CARIES IN MAN", "#f43f5e"))
    p.append(_lines(212, 384, ["Denmark 1970, Britain 1978", "9 daily rinses, 10 mL of 50 percent sucrose", "White spots in 3 weeks", "Reversed by hygiene and 0.2 percent NaF"], 11.5, 21, anchor="middle"))
    p.append(_panel(416, 338, 384, 132, "HEREDITARY FRUCTOSE INTOLERANCE", "#c4b5fd"))
    p.append(_lines(608, 384, ["Froesch 1959, autosomal recessive", "Fructose-1-phosphate aldolase deficient", "Cannot take fruit or cane sugar", "Strikingly reduced caries"], 11.5, 21, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch38_sweeteners():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="SWEETNESS LADDER OF SUGAR SUBSTITUTES (TPD p479-481)")]
    rows = [("Sorbitol", "Half", 40, "Bulk sweetener; diarrhea in large quantities", "#34d399"), ("Xylitol", "Equal", 70, "Bactericidal; less mother-infant transmission", "#34d399"),
            ("Stevia", "100-300 times", 150, "Stevioside; dietary supplement 1995", "#38bdf8"), ("Aspartame", "About 200 times", 160, "Dipeptide methyl ester; most widely used", "#38bdf8"),
            ("Saccharin", "200-500 times", 200, "Oldest; bitter; bladder concern 1970", "#fbbf24"), ("Neotame", "6000-9000 times", 300, "Heat stable; like aspartame", "#f43f5e")]
    for i, (n, s, w, note, col) in enumerate(rows):
        y = 58 + i * 52
        p.append(f'<text x="106" y="{y + 23}" fill="#e2e8f0" font-size="12.5" font-weight="700" text-anchor="end">{n}</text>')
        p.append(f'<rect x="118" y="{y}" width="{w}" height="36" rx="6" fill="{col}" fill-opacity="0.35" stroke="{col}"/>')
        p.append(f'<text x="{128 + w}" y="{y + 16}" fill="{col}" font-size="12" font-weight="700">{s}</text><text x="{128 + w}" y="{y + 32}" fill="#e2e8f0" font-size="10.5">{note}</text>')
    p.append(_panel(20, 380, 780, 82, "NO SWEETNESS FIGURE GIVEN IN THE CHAPTER", "#94a3b8"))
    p.append(_lines(410, 426, ["Sucralose: trichlorinated sucrose, no health concerns reported", "Acesulfame potassium: FDA 1988, dose-dependent cytogenetic toxicity raised"], 11.5, 20, anchor="middle"))
    p.append('<text x="800" y="372" fill="#94a3b8" font-size="10" text-anchor="end">Compared with sucrose; bars not to scale</text></svg>')
    return "".join(p)


def _svg_ch38_vaccine():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="CARIES VACCINE: WHERE ANTIBODY CAN BLOCK (TPD p481-484)")]
    st = [("1. ATTACHMENT", ["Adhesin binds the pellicle", "Antigen I/II, Pac, P1"], "Blocks adhesin-receptor", "#38bdf8"),
          ("2. ACCUMULATION", ["GTF makes insoluble glucan", "Glucan binding proteins"], "Blocks GTF and glucan", "#fbbf24"),
          ("3. ACID", ["Lactic acid in thick plaque", "dissolves hydroxyapatite"], "Blocks glucose uptake", "#f43f5e")]
    for i, (t, rows, blk, col) in enumerate(st):
        x = 20 + i * 270
        p.append(_panel(x, 56, 240, 106, t, col))
        p.append(_lines(x + 120, 108, rows, 11.5, 21, anchor="middle"))
        p.append(f'<path d="M{x + 120} 218 V196 M{x + 120} 196 L{x + 104} 176 M{x + 120} 196 L{x + 136} 176" stroke="#a7f3d0" stroke-width="4" fill="none" stroke-linecap="round"/>')
        p.append(f'<text x="{x + 120}" y="238" fill="#6ee7b7" font-size="12" font-weight="700" text-anchor="middle">{blk}</text>')
        if i < 2:
            p.append(_arrow(x + 242, 109, x + 268, 109))
    p.append(_panel(20, 256, 384, 100, "ACTIVE: ROUTES", "#34d399"))
    p.append(_lines(212, 302, ["Oral (GALT), intranasal (NALT), tonsillar", "Minor salivary gland, rectal", "Goal: salivary S-IgA, 100-300 ug/mL"], 11.5, 19, anchor="middle"))
    p.append(_panel(416, 256, 384, 100, "PASSIVE: READY ANTIBODY", "#c4b5fd"))
    p.append(_lines(608, 302, ["Bovine milk, hen egg yolk IgY", "Monoclonal antibody to antigen I/II", "Tobacco plant S-IgA: at least 4 months"], 11.5, 19, anchor="middle"))
    p.append(_panel(20, 370, 780, 92, "REPLACEMENT THERAPY: STRAIN BCS3-L1", "#f43f5e"))
    p.append(_lines(410, 416, ["Mutacin 1140 kills other mutans strains; effector strain keeps the niche", "Give once, immediately after tooth eruption begins; life-long protection claimed"], 11.5, 21, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch39_tetralogy():
    p = [_SVG_OPEN.format(w=820, h=520), _TITLE.format(x=410, t="CARIES TETRALOGY WITH SECONDARY FACTORS (TOP p194-195)")]
    p.append('<circle cx="410" cy="214" r="166" fill="none" stroke="#2dd4bf" stroke-width="2" stroke-dasharray="8 5"/>')
    p.append('<rect x="276" y="38" width="268" height="22" rx="6" fill="#0b1329"/><text x="410" y="53" fill="#5eead4" font-size="11" font-weight="700" text-anchor="middle">SALIVA: flow rate, pH, buffering, composition</text>')
    for cx, cy, col, t, tx, ty in [(410, 160, "#34d399", "FLORA", 410, 104), (352, 216, "#38bdf8", "TOOTH", 296, 220), (468, 216, "#c4b5fd", "TIME", 524, 220), (410, 272, "#fbbf24", "SUBSTRATE", 410, 334)]:
        p.append(f'<circle cx="{cx}" cy="{cy}" r="84" fill="{col}" fill-opacity="0.15" stroke="{col}" stroke-width="2"/>')
        p.append(f'<text x="{tx}" y="{ty}" fill="{col}" font-size="12" font-weight="700" text-anchor="middle">{t}</text>')
    p.append('<text x="410" y="221" fill="#fecdd3" font-size="13" font-weight="700" text-anchor="middle">CARIES</text>')
    p.append(_panel(16, 110, 200, 190, "TOOTH", "#38bdf8"))
    p.append(_lines(116, 160, ["Age", "Fluorides", "Morphology", "Nutrition", "Trace elements", "Carbonate level"], 11, 22, anchor="middle"))
    p.append(_panel(604, 60, 200, 124, "FLORA", "#34d399"))
    p.append(_lines(704, 108, ["S. mutans", "Oral hygiene", "Fluoride in plaque"], 11, 22, anchor="middle"))
    p.append(_panel(604, 200, 200, 172, "SUBSTRATE", "#fbbf24"))
    p.append(_lines(704, 248, ["Oral clearance", "Oral hygiene", "Detergency of food", "Frequency of eating", "Carbohydrate type, amount"], 11, 23, anchor="middle"))
    for i, (ph, a, b, col) in enumerate([("pH 6.8 - 6.0", "H+ meets phosphate", "in saliva and plaque", "#34d399"), ("pH 5.5 - 5.0 (critical)", "Hydroxyapatite dissolves", "fluorapatite forms", "#fbbf24"), ("pH 4.5 - 3.5", "Both apatites", "dissolve", "#f43f5e")]):
        p.append(_box(20 + i * 264, 420, 252, 80, col, [(ph, col, True), (a, "#e2e8f0", False), (b, "#e2e8f0", False)], 12))
        if i < 2:
            p.append(_arrow(272 + i * 264, 460, 284 + i * 264, 460))
    p.append('<text x="410" y="408" fill="#94a3b8" font-size="11" text-anchor="middle">Demineralization runs left to right, remineralization right to left (McIntyre et al 1998)</text></svg>')
    return "".join(p)


def _svg_ch39_balance():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="HIGH RISK VERSUS LOW RISK CHILD (TOP p200)")]
    p.append('<path d="M410 60 L410 112" stroke="#94a3b8" stroke-width="4"/><path d="M190 98 L630 70" stroke="#fda4af" stroke-width="5" stroke-linecap="round"/><circle cx="410" cy="84" r="8" fill="#f43f5e"/>')
    p.append('<path d="M190 98 V126 M630 70 V126" stroke="#94a3b8" stroke-width="2"/>')
    p.append(_panel(20, 126, 340, 346, "HIGH RISK", "#f43f5e"))
    p.append(_panel(460, 126, 340, 346, "LOW RISK", "#34d399"))
    rows = [("Social", "Low status, caries in siblings", "Aware, motivated"), ("Medical", "Xerostomia, syrups, handicap", "Healthy, normal birth"),
            ("Diet", "Solid sugar over 3, liquid over 5", "Sugar in limits"), ("Fluoride", "Deficient, none used", "Optimum water, toothpaste"),
            ("Hygiene", "Poor, excess plaque", "Fair"), ("Saliva", "Low buffer", "High buffer"), ("S. mutans", "More than 100,000", "Less than 100,000")]
    for i, (n, a, b) in enumerate(rows):
        y = 168 + i * 42
        p.append(f'<rect x="368" y="{y}" width="84" height="30" rx="6" fill="#13223e"/><text x="410" y="{y + 19}" fill="#fcd34d" font-size="11.5" font-weight="700" text-anchor="middle">{n}</text>')
        p.append(f'<text x="190" y="{y + 19}" fill="#e2e8f0" font-size="12" text-anchor="middle">{a}</text><text x="630" y="{y + 19}" fill="#e2e8f0" font-size="12" text-anchor="middle">{b}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch39_microbial():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="CHAIR-SIDE MICROBIAL TESTS (TPD p491-493; TOP p201-202)")]
    p.append(_panel(16, 52, 788, 190, "STRIP MUTANS (DENTOCULT SM): MUTANS STREPTOCOCCI", "#38bdf8"))
    st = [("Discs", "15 min in broth"), ("Chew", "paraffin 1 min"), ("Strip", "turned in mouth"), ("Withdraw", "closed lips"), ("Incubate", "48 h, 35-37 C")]
    for i, (a, b) in enumerate(st):
        p.append(_box(30 + i * 154, 92, 132, 54, "#38bdf8", [(a, "#7dd3fc", True), (b, "#e2e8f0", False)], 11.5))
        if i < 4:
            p.append(_arrow(163 + i * 154, 119, 183 + i * 154, 119))
    for i in range(4):
        x = 180 + i * 120
        p.append(f'<rect x="{x}" y="166" width="84" height="30" rx="5" fill="#e2e8f0"/>')
        for k in range([0, 4, 12, 27][i]):
            p.append(f'<circle cx="{x + 8 + (k % 9) * 8.5}" cy="{173 + (k // 9) * 8}" r="2.4" fill="#1d4ed8"/>')
        p.append(f'<text x="{x + 42}" y="216" fill="#e2e8f0" font-size="11" text-anchor="middle">Class {i}</text>')
    p.append('<text x="674" y="185" fill="#fda4af" font-size="11">Class 3 = 10^6 CFU/mL</text>')
    p.append(_panel(16, 260, 788, 204, "DENTOCULT LB: LACTOBACILLI (LARMAS 1975)", "#fbbf24"))
    for i, (a, b) in enumerate([("Saliva", "undiluted, over slide"), ("Dip slide", "modified Rogosa agar"), ("Incubate", "4 days at 37 C"), ("Compare", "with model chart")]):
        p.append(_box(30 + i * 194, 300, 166, 54, "#fbbf24", [(a, "#fcd34d", True), (b, "#e2e8f0", False)], 11.5))
        if i < 3:
            p.append(_arrow(197 + i * 194, 327, 223 + i * 194, 327))
    for i, (r, t, col) in enumerate([("0-1000", "Little or none", "#34d399"), ("1000-5000", "Slight", "#a3e635"), ("5000-10,000", "Moderate", "#fbbf24"), ("Over 10,000", "Marked", "#f43f5e")]):
        p.append(f'<rect x="{30 + i * 190}" y="378" width="190" height="24" fill="{col}" fill-opacity="0.75"/><text x="{125 + i * 190}" y="395" fill="#0b1329" font-size="12" font-weight="700" text-anchor="middle">{r}</text><text x="{125 + i * 190}" y="422" fill="{col}" font-size="12" text-anchor="middle">{t}</text>')
    p.append('<text x="410" y="448" fill="#94a3b8" font-size="11" text-anchor="middle">Lactobacilli per mL of saliva and caries activity</text></svg>')
    return "".join(p)


def _svg_ch39_colors():
    p = [_SVG_OPEN.format(w=820, h=520), _TITLE.format(x=410, t="READING THE CARIES ACTIVITY TESTS (TPD p493-495)")]
    Y, G, B = "#facc15", "#22c55e", "#3b82f6"
    p.append(_panel(16, 52, 386, 222, "SNYDER: BROMCRESOL GREEN", "#fbbf24"))
    for i, (h, yv, gv) in enumerate([("24 h", "Marked", "Incubate"), ("48 h", "Definite", "Incubate"), ("72 h", "Limited", "Inactive")]):
        x = 44 + i * 118
        p.append(f'<text x="{x + 50}" y="98" fill="#e2e8f0" font-size="12" font-weight="700" text-anchor="middle">{h}</text>')
        for k, (col, v) in enumerate([(Y, yv), (G, gv)]):
            xx = x + 8 + k * 50
            p.append(f'<path d="M{xx} 110 V196 A14 14 0 0 0 {xx + 28} 196 V110" fill="none" stroke="#cbd5e1" stroke-width="2"/><path d="M{xx + 2} 140 V196 A12 12 0 0 0 {xx + 26} 196 V140 Z" fill="{col}"/>')
            p.append(f'<text x="{xx + 14}" y="{230 + k * 20}" fill="{col}" font-size="11" font-weight="700" text-anchor="middle">{v}</text>')
    p.append(_panel(418, 52, 386, 222, "REDUCTASE: DIAZORESORCINOL", "#c4b5fd"))
    for i, (c, n, t, v) in enumerate([("#3b82f6", "Blue", "15 min", "Non"), ("#c084fc", "Orchid", "15 min", "Slight"), ("#ef4444", "Red", "15 min", "Moderate"), ("#ef4444", "Red", "At once", "High"), ("#f8fafc", "White", "At once", "Extreme")]):
        x = 456 + i * 76
        p.append(f'<circle cx="{x}" cy="130" r="24" fill="{c}"/><text x="{x}" y="135" fill="#0b1329" font-size="15" font-weight="700" text-anchor="middle">{i + 1}</text>')
        p.append(_lines(x, 176, [n, t, v], 11, 20, anchor="middle"))
    p.append('<text x="611" y="256" fill="#94a3b8" font-size="11" text-anchor="middle">Score 1 non-conducive to 5 extremely conducive</text>')
    p.append(_panel(16, 290, 788, 106, "SWAB TEST (GRAINGER 1965): pH AFTER 48 HOURS", "#38bdf8"))
    for i, (a, b, col) in enumerate([("4.1", "Marked", "#f43f5e"), ("4.2-4.4", "Active", "#fb923c"), ("4.5-4.6", "Slightly active", "#facc15"), ("Over 4.6", "Inactive", "#34d399")]):
        x = 34 + i * 188
        p.append(f'<rect x="{x}" y="328" width="188" height="24" fill="{col}" fill-opacity="0.8"/><text x="{x + 94}" y="345" fill="#0b1329" font-size="12" font-weight="700" text-anchor="middle">{a}</text><text x="{x + 94}" y="374" fill="{col}" font-size="12" text-anchor="middle">{b}</text>')
    p.append(_panel(16, 410, 788, 94, "DENTOBUFF STRIP: BUFFER CAPACITY, READ WITHIN 5 MINUTES", "#34d399"))
    for i, (c, t) in enumerate([(Y, "Yellow: low"), (G, "Green: intermediate"), (B, "Blue: normal")]):
        x = 110 + i * 240
        p.append(f'<rect x="{x}" y="450" width="36" height="36" rx="5" fill="{c}"/><text x="{x + 48}" y="473" fill="#e2e8f0" font-size="12.5">{t}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch39_cariogram():
    import math
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="CARIOGRAM: FIVE SECTORS (TPD p495-496; TOP p202)")]
    cx, cy, r = 210, 236, 150
    secs = [("Chance to avoid caries", 56, "#16a34a"), ("Diet", 9, "#1e3a8a"), ("Bacteria", 18, "#dc2626"), ("Susceptibility", 9, "#38bdf8"), ("Circumstances", 9, "#facc15")]
    tot = sum(v for _, v, _ in secs)
    a = math.radians(160)
    for n, v, col in secs:
        b = a + 2 * math.pi * v / tot
        big = 1 if v / tot > 0.5 else 0
        p.append(f'<path d="M{cx} {cy} L{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f} A{r} {r} 0 {big} 1 {cx + r * math.cos(b):.1f} {cy + r * math.sin(b):.1f} Z" fill="{col}" stroke="#0b1329" stroke-width="3"/>')
        m = (a + b) / 2
        p.append(f'<text x="{cx + r * 0.68 * math.cos(m):.1f}" y="{cy + r * 0.68 * math.sin(m) + 4:.1f}" fill="{"#0b1329" if col in ("#facc15", "#38bdf8") else "#ffffff"}" font-size="13" font-weight="700" text-anchor="middle">{v}%</text>')
        a = b
    notes = [("#16a34a", "GREEN: chance of avoiding caries", "What is left; bigger is better"), ("#1e3a8a", "DARK BLUE: diet", "Contents and frequency"), ("#dc2626", "RED: bacteria", "Plaque amount and mutans streptococci"),
             ("#38bdf8", "LIGHT BLUE: susceptibility", "Fluoride program, saliva secretion, buffer capacity"), ("#facc15", "YELLOW: circumstances", "Caries experience and related diseases")]
    for i, (c, t, s) in enumerate(notes):
        y = 70 + i * 66
        p.append(f'<rect x="410" y="{y}" width="394" height="56" rx="8" fill="#13223e"/><rect x="410" y="{y}" width="14" height="56" rx="4" fill="{c}" stroke="#94a3b8" stroke-width="0.6"/>')
        p.append(f'<text x="438" y="{y + 23}" fill="#f8fafc" font-size="12.5" font-weight="700">{t}</text><text x="438" y="{y + 42}" fill="#cbd5e1" font-size="11.5">{s}</text>')
    p.append('<text x="410" y="430" fill="#94a3b8" font-size="11" text-anchor="middle">Example values from TPD p496. Krasse laid the foundation; Bratthall 1997 developed the program</text></svg>')
    return "".join(p)


def _svg_ch39_ladder():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="CARIES RISK: CRITERIA AND CARE PATHWAY (TPD p497; AAPD p4-5)")]
    rows = [("HIGH RISK", "#f43f5e", ["Decay within 12 months", "More than one white spot area", "Between-meal sugar 3 or more", "Active decay in the mother"], ["Recall 3 months; radiographs 6 months", "Topical fluoride every 3 months", "38 percent SDF on cavitated lesions", "Restore; interim restorations"]),
            ("MODERATE RISK", "#fbbf24", ["Decay within 24 months", "One white spot area; gingivitis", "Between-meal sugar 1-2", "Irregular dental care"], ["Recall 6 months; radiographs 6-12", "Topical fluoride every 6 months", "Active surveillance of white spots", "Restore cavitated lesions"]),
            ("LOW RISK", "#34d399", ["No decay in 24 months", "No white spots or plaque", "Sugar mainly at mealtimes", "Dental home"], ["Recall 6-12; radiographs 12-24 months", "Fluoridated water and toothpaste", "Diet counseling and sealants", "Surveillance"])]
    p.append('<text x="190" y="66" fill="#94a3b8" font-size="12" font-weight="700" text-anchor="middle">TEXTBOOK CAT CRITERIA</text><text x="636" y="66" fill="#94a3b8" font-size="12" font-weight="700" text-anchor="middle">AAPD PATHWAY</text>')
    for i, (t, col, a, b) in enumerate(rows):
        y = 78 + i * 136
        p.append(f'<rect x="20" y="{y}" width="340" height="122" rx="8" fill="#13223e" stroke="{col}" stroke-width="1.6"/><rect x="466" y="{y}" width="340" height="122" rx="8" fill="#13223e" stroke="{col}" stroke-width="1.6"/>')
        w = t.split(" ")
        p.append(f'<rect x="368" y="{y + 30}" width="90" height="62" rx="8" fill="{col}"/><text x="413" y="{y + 57}" fill="#0b1329" font-size="12" font-weight="700" text-anchor="middle">{w[0]}</text><text x="413" y="{y + 75}" fill="#0b1329" font-size="12" font-weight="700" text-anchor="middle">{w[1]}</text>')
        p.append(_lines(190, y + 30, a, 12, 25, anchor="middle"))
        p.append(_lines(636, y + 30, b, 12, 25, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch40_tree():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="DIAGNOSTIC AIDS IN DENTAL CARIES (TPD p500)")]
    p.append(_box(290, 48, 240, 38, "#f43f5e", [("DIAGNOSTIC AIDS", "#fecdd3", True)], 13))
    p.append(_arrow(350, 86, 200, 112) + _arrow(470, 86, 610, 112))
    p.append(_panel(16, 114, 370, 360, "CONVENTIONAL", "#38bdf8"))
    p.append(_panel(410, 114, 394, 360, "RECENT ADVANCES", "#fbbf24"))
    a = [("Visual", "Eyes, magnifying lens"), ("Tactile", "Probe, floss, separation"), ("Illumination", "Ultraviolet light"), ("Dyes", "Basic fuchsin, Procion"), ("Radiographs", "IOPA, bitewing, xeroradiography")]
    b = [("Illumination", "FOTI, WFOTI, DIFOTI, camera"), ("Endoscopy", "Filtered fluorescence, videoscope"), ("Ultrasonic", "Ultrasound caries detector"), ("Electrical", "Vanguard, caries meter, CarieScan"), ("Radiographic", "Digital, DSR, MRMI, PSP, TACT"), ("Lasers", "DIAGNOdent, Midwest, DELF, D-Carie"), ("Other", "Antibodies, TV camera, infrared")]
    for i, (n, t) in enumerate(a):
        y = 158 + i * 60
        p.append(f'<rect x="30" y="{y}" width="104" height="42" rx="6" fill="#0c4a6e"/><text x="82" y="{y + 26}" fill="#bae6fd" font-size="12" font-weight="700" text-anchor="middle">{n}</text><text x="146" y="{y + 26}" fill="#e2e8f0" font-size="12">{t}</text>')
    for i, (n, t) in enumerate(b):
        y = 156 + i * 44
        p.append(f'<rect x="424" y="{y}" width="104" height="34" rx="6" fill="#713f12"/><text x="476" y="{y + 22}" fill="#fde68a" font-size="12" font-weight="700" text-anchor="middle">{n}</text><text x="540" y="{y + 22}" fill="#e2e8f0" font-size="12">{t}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch40_dsr():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="DIGITAL SUBTRACTION RADIOGRAPHY (TPD p502)")]
    def tooth(x, y, r):
        s = f'<rect x="{x}" y="{y}" width="170" height="150" rx="8" fill="#1e293b" stroke="#94a3b8" stroke-width="1.5"/>'
        s += f'<path d="M{x + 45} {y + 30} Q{x + 85} {y + 14} {x + 125} {y + 30} Q{x + 138} {y + 60} {x + 122} {y + 84} L{x + 112} {y + 138} L{x + 92} {y + 96} L{x + 78} {y + 96} L{x + 58} {y + 138} L{x + 48} {y + 84} Q{x + 32} {y + 60} {x + 45} {y + 30} Z" fill="#cbd5e1"/>'
        s += f'<path d="M{x + 72} {y + 52} H{x + 98} V{y + 76} H{x + 72} Z" fill="#475569"/>'
        return s + (f'<circle cx="{x + 126}" cy="{y + 54}" r="{r}" fill="#0f172a"/>' if r else '')
    p.append(tooth(60, 60, 14) + tooth(326, 60, 7))
    p.append('<text x="278" y="146" fill="#fda4af" font-size="36" font-weight="700" text-anchor="middle">-</text><text x="540" y="146" fill="#fda4af" font-size="32" font-weight="700" text-anchor="middle">=</text>')
    p.append('<rect x="584" y="60" width="170" height="150" rx="8" fill="#64748b" stroke="#94a3b8" stroke-width="1.5"/><circle cx="710" cy="114" r="14" fill="#f43f5e"/><circle cx="710" cy="114" r="7" fill="#64748b"/>')
    for x, t in [(145, "Later image"), (411, "Earlier image"), (669, "Only the change remains")]:
        p.append(f'<text x="{x}" y="232" fill="#e2e8f0" font-size="12.5" font-weight="700" text-anchor="middle">{t}</text>')
    p.append('<text x="410" y="260" fill="#94a3b8" font-size="12" text-anchor="middle">Same projection geometry; aligned spatially and densitometrically by software</text>')
    for i, (v, m, s, col) in enumerate([("BELOW ZERO", "Regression", "Pixel values decrease", "#34d399"), ("ZERO", "No change", "Image without details", "#94a3b8"), ("ABOVE ZERO", "Progression", "Pixel values increase", "#f43f5e")]):
        p.append(_box(40 + i * 254, 284, 232, 78, col, [(v, col, True), (m, "#f8fafc", True), (s, "#cbd5e1", False)], 12.5))
    p.append('<text x="410" y="396" fill="#fcd34d" font-size="12" text-anchor="middle">Weakness: physical noise between the two radiographs gives large errors</text></svg>')
    return "".join(p)


def _svg_ch40_diagnodent():
    p = [_SVG_OPEN.format(w=820, h=520), _TITLE.format(x=410, t="DIAGNODENT READINGS AND DEVICE WAVELENGTHS (TPD p502-505)")]
    p.append(_panel(16, 52, 788, 290, "DIAGNODENT: LASER FLUORESCENCE AT 655 nm", "#f43f5e"))
    p.append('<path d="M60 170 Q80 134 112 158 L130 172 L148 158 Q180 134 200 170 Q212 220 192 250 L176 322 L150 270 L110 270 L84 322 L68 250 Q48 220 60 170 Z" fill="#e2e8f0"/>')
    p.append('<path d="M78 190 Q100 172 130 194 Q160 172 182 190 Q190 220 178 242 L166 272 L150 256 L110 256 L94 272 L82 242 Q70 220 78 190 Z" fill="#fde68a"/><path d="M106 220 Q130 206 154 220 L146 246 H114 Z" fill="#fb7185"/>')
    p.append('<path d="M124 164 L136 164 L133 206 L127 206 Z" fill="#7f1d1d"/><rect x="123" y="92" width="14" height="66" rx="4" fill="#94a3b8"/>')
    p.append('<path d="M128 158 V166" stroke="#ef4444" stroke-width="4"/><path d="M137 112 H236" stroke="#ef4444" stroke-width="2.5"/>')
    p.append(_box(236, 92, 170, 48, "#f43f5e", [("Tip emits 655 nm and", "#e2e8f0", False), ("collects fluorescence", "#e2e8f0", False)], 12))
    p.append(_arrow(408, 116, 444, 116))
    p.append('<rect x="448" y="90" width="112" height="52" rx="6" fill="#111827" stroke="#ef4444"/><text x="504" y="126" fill="#ef4444" font-size="26" font-weight="700" text-anchor="middle">15 | 18</text>')
    p.append('<text x="580" y="112" fill="#cbd5e1" font-size="12">Two LED displays, 0 to 99</text><text x="580" y="130" fill="#cbd5e1" font-size="12">Higher number, more caries</text>')
    for i, (v, a, b, col) in enumerate([("0-4", "None or outer", "half of enamel", "#34d399"), ("4.01-10", "Confined to", "enamel", "#facc15"), ("10.01-18", "Outer half", "of dentin", "#fb923c"), (">18.01", "Inner half", "of dentin", "#f43f5e")]):
        x = 236 + i * 138
        p.append(f'<rect x="{x}" y="180" width="138" height="34" fill="{col}"/><text x="{x + 69}" y="202" fill="#0b1329" font-size="14" font-weight="700" text-anchor="middle">{v}</text>')
        p.append(_lines(x + 69, 238, [a, b], 12, 18, anchor="middle"))
    p.append('<text x="512" y="300" fill="#fda4af" font-size="12" text-anchor="middle">Not accurate for secondary and proximal caries</text>')
    p.append(_panel(16, 356, 788, 148, "WHICH DEVICE USES WHICH LIGHT", "#38bdf8"))
    p.append('<path d="M60 440 H760" stroke="#94a3b8" stroke-width="2"/>')
    X = lambda nm: 60 + (nm - 340) * 700 / 560
    for nm, n, col in [(370, "QLF", "#a78bfa"), (405, "Vista Proof", "#60a5fa"), (655, "DIAGNOdent", "#ef4444")]:
        x = X(nm); up = nm != 405
        p.append(f'<circle cx="{x:.0f}" cy="440" r="7" fill="{col}"/><text x="{x:.0f}" y="{404 if up else 466}" fill="{col}" font-size="12" font-weight="700" text-anchor="middle">{n}</text><text x="{x:.0f}" y="{421 if up else 483}" fill="#e2e8f0" font-size="11.5" text-anchor="middle">{nm} nm</text>')
    p.append(f'<rect x="{X(635):.0f}" y="450" width="{X(880) - X(635):.0f}" height="10" rx="5" fill="#fb7185"/><text x="{X(757):.0f}" y="482" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">Midwest Caries ID 635-880 nm</text></svg>')
    return "".join(p)


def _svg_ch40_meter():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="CARIES METER: LIGHT, IMPEDANCE, DEPTH (TPD p504)")]
    p.append('<path d="M70 170 Q100 112 160 146 L190 166 L220 146 Q280 112 310 170 Q328 250 300 300 L276 430 L232 336 L148 336 L104 430 L80 300 Q52 250 70 170 Z" fill="#e2e8f0"/>')
    p.append('<path d="M96 204 Q136 172 190 208 Q244 172 284 204 Q296 250 278 296 L262 372 L232 316 L148 316 L118 372 L102 296 Q84 250 96 204 Z" fill="#fde68a"/><path d="M142 260 Q190 238 238 260 L226 300 H154 Z" fill="#fb7185"/>')
    p.append('<path d="M180 160 L190 166 L200 160 L198 246 H182 Z" fill="#451a03"/>')
    for y, col in [(160, "#22c55e"), (188, "#facc15"), (222, "#fb923c"), (262, "#ef4444")]:
        p.append(f'<circle cx="190" cy="{y}" r="7" fill="{col}" stroke="#0b1329" stroke-width="1.5"/><path d="M198 {y} L356 {y}" stroke="{col}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    p.append('<path d="M190 152 V70 H300" fill="none" stroke="#94a3b8" stroke-width="3"/><rect x="300" y="52" width="130" height="38" rx="6" fill="#13223e" stroke="#38bdf8"/><text x="365" y="76" fill="#7dd3fc" font-size="12" font-weight="700" text-anchor="middle">Meter</text><path d="M430 70 H500" stroke="#94a3b8" stroke-width="3"/><rect x="500" y="52" width="190" height="38" rx="6" fill="#13223e" stroke="#38bdf8"/><text x="595" y="76" fill="#7dd3fc" font-size="12" font-weight="700" text-anchor="middle">Clip on oral electrode</text>')
    p.append('<text x="178" y="104" fill="#e2e8f0" font-size="12" text-anchor="end">Probe tip in</text><text x="178" y="120" fill="#e2e8f0" font-size="12" text-anchor="end">moist fissure</text>')
    for i, (c, v, s, t, col) in enumerate([("GREEN", "Above 600 K", "No caries", "No treatment", "#22c55e"), ("YELLOW", "250-600 K", "Enamel caries", "Observe", "#facc15"), ("ORANGE", "15-250 K", "Dentinal caries", "Restore", "#fb923c"), ("RED", "Below 15 K", "Pulp involved", "Pulpal treatment", "#ef4444")]):
        y = 134 + i * 74
        p.append(f'<rect x="372" y="{y}" width="430" height="62" rx="8" fill="#13223e" stroke="{col}" stroke-width="1.5"/><rect x="372" y="{y}" width="92" height="62" rx="8" fill="{col}"/><text x="418" y="{y + 36}" fill="#0b1329" font-size="13" font-weight="700" text-anchor="middle">{c}</text>')
        p.append(f'<text x="480" y="{y + 36}" fill="#f8fafc" font-size="13" font-weight="700">{v}</text><text x="590" y="{y + 27}" fill="#e2e8f0" font-size="12.5">{s}</text><text x="590" y="{y + 46}" fill="{col}" font-size="12.5">{t}</text>')
    p.append('<text x="587" y="456" fill="#94a3b8" font-size="12" text-anchor="middle">Deeper lesion, more saliva-filled pores, lower resistance (TOP p206)</text></svg>')
    return "".join(p)


def _svg_ch41_stages():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="STAGES OF EARLY CHILDHOOD CARIES (TPD p510)")]
    def pair(x, st):
        s = f'<path d="M{x} 78 H{x + 172} V110 Q{x + 129} 132 {x + 86} 108 Q{x + 43} 132 {x} 110 Z" fill="#fb7185" fill-opacity="0.75"/>'
        for k in (0, 1):
            a = x + 12 + k * 78
            if st < 3:
                s += f'<path d="M{a} 116 Q{a + 35} 132 {a + 70} 116 L{a + 68} 206 Q{a + 35} 216 {a + 2} 206 Z" fill="#f8fafc"/>'
            if st == 0:
                s += f'<path d="M{a + 3} 122 Q{a + 35} 138 {a + 67} 122 L{a + 66} 136 Q{a + 35} 150 {a + 4} 136 Z" fill="#cbd5e1" stroke="#64748b" stroke-dasharray="3 2"/>'
            if st == 1:
                s += f'<path d="M{a + 3} 122 Q{a + 35} 138 {a + 67} 122 L{a + 64} 150 Q{a + 35} 164 {a + 5} 150 Z" fill="#ca8a04"/>'
            if st == 2:
                s += f'<path d="M{a + 2} 120 Q{a + 35} 136 {a + 68} 120 L{a + 60} 182 Q{a + 35} 194 {a + 10} 182 Z" fill="#78350f"/><circle cx="{a + 35}" cy="152" r="7" fill="#ef4444"/>'
            if st == 3:
                s += f'<path d="M{a + 6} 118 Q{a + 35} 132 {a + 64} 118 L{a + 58} 142 L{a + 44} 132 L{a + 32} 148 L{a + 20} 134 L{a + 10} 144 Z" fill="#451a03"/>'
        return s
    data = [("I. INITIAL", "10-18 months", ["Chalky white", "cervical band", "No pain", "Reversible"], "#38bdf8"), ("II. DAMAGED", "18-24 months", ["Yellowish brown", "May reach dentin", "Pain with cold food", "Maxillary anteriors"], "#facc15"),
            ("III. DEEP", "24-36 months", ["Molars affected", "Frequent pain", "Pulp involved in", "maxillary incisors"], "#fb923c"), ("IV. TRAUMATIC", "36-48 months", ["Fracture on small force", "Incisors nonvital", "Molars have", "pulpal problems"], "#f43f5e")]
    for i, (n, g, l, col) in enumerate(data):
        x = 18 + i * 200
        p.append(pair(x + 6, i))
        p.append(f'<rect x="{x}" y="232" width="184" height="172" rx="8" fill="#13223e" stroke="{col}" stroke-width="1.6"/><text x="{x + 92}" y="256" fill="{col}" font-size="13" font-weight="700" text-anchor="middle">{n}</text><text x="{x + 92}" y="278" fill="#fcd34d" font-size="12.5" font-weight="700" text-anchor="middle">{g}</text>')
        p.append(_lines(x + 92, 304, l, 12, 23, anchor="middle"))
        if i < 3:
            p.append(_arrow(x + 185, 318, x + 199, 318))
    p.append('<text x="410" y="432" fill="#94a3b8" font-size="12" text-anchor="middle">TOP p738 ages: 10-20, 16-24, 20-36 and 30-48 months</text></svg>')
    return "".join(p)


def _svg_ch41_overview():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="HOW EARLY CHILDHOOD CARIES DEVELOPS (TPD p510)")]
    B = lambda x, y, w, t, col, h=44: _box(x, y, w, h, col, [(a, "#e2e8f0", k == 0) for k, a in enumerate(t)], 12)
    p.append(B(24, 56, 220, ["Sugars", "Frequency, oral clearance"], "#fbbf24", 52))
    p.append(_arrow(134, 108, 134, 138))
    p.append(B(24, 140, 220, ["Fermentable carbohydrates"], "#fbbf24"))
    p.append('<text x="262" y="169" fill="#f8fafc" font-size="22" font-weight="700" text-anchor="middle">+</text>')
    p.append(B(280, 140, 220, ["Cariogenic bacteria"], "#f43f5e"))
    for i, t in enumerate(["Acids", "Demineralization", "Tooth surface", "ECC"]):
        y = 212 + i * 68
        p.append(_arrow(390, y - 28, 390, y - 2))
        p.append(B(280, y, 220, [t], "#f43f5e"))
    p.append(B(24, 348, 220, ["Enamel hypoplasia"], "#c4b5fd") + _arrow(244, 370, 278, 370))
    p.append(B(280, 56, 220, ["Crevicular fluid"], "#38bdf8") + _arrow(390, 100, 390, 138, "#38bdf8"))
    for t, y in [("Antibacterial activity", 140), ("Buffering activity", 212)]:
        p.append(B(536, y, 176, [t], "#34d399") + _arrow(536, y + 22, 502, y + 22, "#34d399"))
    p.append(B(536, 280, 176, ["Remineralization activity"], "#34d399") + _arrow(624, 324, 624, 346, "#34d399"))
    p.append(B(536, 348, 176, ["Remineralization"], "#34d399") + _arrow(536, 364, 502, 364, "#34d399") + _arrow(502, 378, 536, 378, "#f43f5e"))
    p.append('<rect x="738" y="140" width="62" height="184" rx="8" fill="#064e3b" stroke="#34d399"/><text x="769" y="232" fill="#a7f3d0" font-size="13" font-weight="700" text-anchor="middle" transform="rotate(90 769 232)">SALIVA</text>')
    for y in (162, 234, 302):
        p.append(f'<path d="M738 {y} H712" stroke="#34d399" stroke-width="2"/>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch41_rings():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="SECONDARY RISK FACTORS OF ECC (TPD p514-515; TOP p212)")]
    for r, col in [(182, "#c4b5fd"), (128, "#fbbf24"), (74, "#38bdf8")]:
        p.append(f'<circle cx="230" cy="250" r="{r}" fill="{col}" fill-opacity="0.12" stroke="{col}" stroke-width="2"/>')
    p.append('<path d="M206 226 Q216 214 230 222 Q244 214 254 226 Q260 246 252 262 L246 284 L236 266 H224 L214 284 L208 262 Q200 246 206 226 Z" fill="#f8fafc"/>')
    for t, y, col in [("SOCIETY", 92, "#c4b5fd"), ("FAMILY", 146, "#fbbf24"), ("HOST", 200, "#38bdf8")]:
        p.append(f'<text x="230" y="{y}" fill="{col}" font-size="12.5" font-weight="700" text-anchor="middle">{t}</text>')
    rows = [("HOST", "#38bdf8", ["sIgA in saliva, IgG in crevicular fluid", "Immature enamel just after eruption", "Hypoplasia; thin primary enamel", "Birth weight under 2500 g; iron deficiency, lead"]),
            ("FAMILY", "#fbbf24", ["Dental knowledge (more was not protective)", "Parental stress and anxiety (Brown)", "Over indulgence; crowded home; less sleep", "Acid fruit drinks"]),
            ("SOCIETY", "#c4b5fd", ["Low socioeconomic status", "Ethnic groups with 70-80 percent ECC", "Cultural norms and child rearing", "Access and cost of care"])]
    for i, (n, col, l) in enumerate(rows):
        y = 58 + i * 130
        p.append(_panel(446, y, 356, 120, n, col))
        p.append(_lines(624, y + 46, l, 12, 20, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch41_timeline():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="PREVENTION OF ECC: BIRTH TO SIX YEARS (TPD p515-517; AAPD p2-3)")]
    p.append('<path d="M50 150 H786" stroke="#38bdf8" stroke-width="4" stroke-linecap="round"/>')
    pts = [(74, "Mother", ["Treat caries,", "lower her count"]), (212, "First tooth", ["Start brushing", "with a smear"]), (350, "12 months", ["Dental home set;", "stop night bottle"]), (488, "2 years", ["No added sugar", "until now"]), (626, "3 years", ["Change to", "pea size"]), (752, "6 years", ["Varnish advice", "to here"])]
    for x, t, l in pts:
        p.append(f'<circle cx="{x}" cy="150" r="9" fill="#f43f5e" stroke="#f8fafc" stroke-width="2"/><text x="{x}" y="128" fill="#fcd34d" font-size="12.5" font-weight="700" text-anchor="middle">{t}</text>')
        p.append(_lines(x, 180, l, 11.5, 17, anchor="middle"))
    p.append('<text x="410" y="90" fill="#94a3b8" font-size="12" text-anchor="middle">Juice: none before 1 year; at most 4 ounces a day from 1 to 3 years</text>')
    p.append(_panel(18, 224, 252, 228, "TOOTHPASTE, 1000 ppm", "#34d399"))
    for x, w, t, s, d in [(82, 44, "Smear", "Under 3 years", "0.1 mg F"), (204, 14, "Pea size", "3-6 years", "0.25 mg F")]:
        p.append(f'<rect x="{x - 36}" y="286" width="72" height="26" rx="6" fill="#e2e8f0"/><ellipse cx="{x}" cy="{297 if w > 20 else 292}" rx="{w / 2 if w > 20 else 11}" ry="{3 if w > 20 else 10}" fill="#38bdf8"/>')
        p.append(_lines(x, 344, [t, s, d], 12, 22, anchor="middle"))
    p.append(_panel(284, 224, 252, 228, "HIGH RISK CHILD", "#f43f5e"))
    p.append(_lines(410, 276, ["Fluoride varnish 5% NaF", "Sealants", "Chlorhexidine varnish", "Xylitol substitutes", "Fluoride supplements", "Dietary counseling"], 12, 26, anchor="middle"))
    p.append(_panel(550, 224, 252, 228, "RAPIDD SCALE", "#c4b5fd"))
    p.append(_lines(676, 276, ["38 items, 5-point scale", "Openness to information", "Valuing dental health", "Convenience, difficulty", "Child permissiveness", "Stage of parental change"], 12, 26, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch41_visits():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="NURSING CARIES: THREE-VISIT PLAN (TOP p213)")]
    cols = [("FIRST VISIT", "Control and find the cause", "#f43f5e", ["Excavate and restore", "Assess pulp therapy", "Drain any abscess", "Radiographs", "Saliva flow and viscosity", "Topical fluoride", "Counsel; diet record"]),
            ("SECOND VISIT", "One week later", "#fbbf24", ["Analyze the diet chart", "Explain with an equation", "Isolate sugar factors", "Recheck restorations", "Activity tests, monthly"]),
            ("THIRD VISIT ON", "Rehabilitate", "#34d399", ["Restore gross decay", "Endodontic treatment", "Extract unrestorable teeth", "Space maintenance", "Crowns"])]
    for i, (t, s, col, l) in enumerate(cols):
        x = 18 + i * 270
        p.append(_panel(x, 56, 244, 290, t, col))
        p.append(f'<text x="{x + 122}" y="102" fill="#fcd34d" font-size="12" font-weight="700" text-anchor="middle">{s}</text>')
        for k, v in enumerate(l):
            y = 132 + k * 30
            p.append(f'<circle cx="{x + 24}" cy="{y - 4}" r="9" fill="{col}"/><text x="{x + 24}" y="{y}" fill="#0b1329" font-size="11" font-weight="700" text-anchor="middle">{k + 1}</text><text x="{x + 42}" y="{y}" fill="#e2e8f0" font-size="12.5">{v}</text>')
        if i < 2:
            p.append(_arrow(x + 246, 200, x + 268, 200))
    p.append('<path d="M680 346 V382 H140 V350" fill="none" stroke="#38bdf8" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M134 356 L140 346 L146 356 Z" fill="#38bdf8"/><text x="410" y="406" fill="#7dd3fc" font-size="13" font-weight="700" text-anchor="middle">Review and recall every 3 months</text></svg>')
    return "".join(p)


def _svg_ch42_patterns():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="NURSING CARIES VERSUS RAMPANT CARIES (TOP p214; TPD p520-521)")]
    names = ["E", "D", "C", "B", "A", "A", "B", "C", "D", "E"]
    def chart(x0, bad_u, bad_l, title, col, notes):
        s = _panel(x0, 52, 386, 380, title, col)
        for r, bad in ((0, bad_u), (1, bad_l)):
            for i, n in enumerate(names):
                x = x0 + 18 + i * 35.4
                w = 32
                y = 112 if r == 0 else 192
                hit = n in bad
                s += f'<rect x="{x:.1f}" y="{y}" width="{w}" height="52" rx="{12 if n in "ED" else 9}" fill="{"#92400e" if hit else "#f8fafc"}" stroke="#64748b"/>'
                s += f'<text x="{x + w / 2:.1f}" y="{y + 31}" fill="{"#fde68a" if hit else "#0b1329"}" font-size="13" font-weight="700" text-anchor="middle">{n}</text>'
        s += f'<text x="{x0 + 193}" y="104" fill="#94a3b8" font-size="11" text-anchor="middle">Upper</text><text x="{x0 + 193}" y="260" fill="#94a3b8" font-size="11" text-anchor="middle">Lower</text>'
        return s + _lines(x0 + 193, 290, notes, 12.5, 24, anchor="middle")
    p.append(chart(16, "ABCDE", "DE", "NURSING CARIES", "#38bdf8", ["Infants and toddlers; primary teeth", "Upper incisors first, then molars", "Lower incisors spared: tongue and saliva", "Cause: improper feeding", "Prevent: educate mothers"]))
    p.append(chart(418, "ABCDE", "ABCDE", "RAMPANT CARIES", "#f43f5e", ["All ages; primary and permanent teeth", "More than 5 new lesions in a year", "Lower incisors affected", "Cause: multifactorial", "Early pulp involvement"]))
    p.append('</svg>')
    return "".join(p)


def _svg_ch42_ladder():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="TREATMENT OF RAMPANT CARIES (TPD p521-522)")]
    B = lambda x, y, w, h, col, t: _box(x, y, w, h, col, [(a, "#e2e8f0" if k else col, k == 0) for k, a in enumerate(t)], 12)
    p.append(B(230, 48, 360, 46, "#38bdf8", ["ASSESS", "Motivation, extent, age, cooperation"]))
    p.append(_arrow(320, 94, 200, 122) + _arrow(500, 94, 620, 122))
    p.append(B(30, 124, 350, 62, "#f43f5e", ["PAIN, ABSCESS, SINUS, SWELLING", "Immediate treatment"]))
    p.append(B(440, 124, 350, 62, "#fbbf24", ["SYMPTOM-FREE", "Provisional restorations"]))
    p.append(_arrow(205, 186, 205, 212) + _arrow(615, 186, 615, 212))
    p.append(_panel(30, 214, 760, 106, "CONTROL PHASE", "#34d399"))
    for i, (a, b, c) in enumerate([("Diet", "3-day record", "Sugar at meals only"), ("Bottle", "Dilute over 2-3 weeks", "Then feeding cup"), ("Hygiene", "Scrub under 8 years", "Bass after 11-12"), ("Fluoride", "APF 1.23%, 4 a year", "Tablet, tray, paste")]):
        x = 126 + i * 190
        p.append(f'<text x="{x}" y="260" fill="#fcd34d" font-size="12.5" font-weight="700" text-anchor="middle">{a}</text>')
        p.append(_lines(x, 282, [b, c], 12, 20, anchor="middle"))
    p.append(_arrow(410, 320, 410, 342))
    for i, t in enumerate([("WHITE SPOT", "Fluoride weekly,", "no restoration"), ("ANTERIOR", "Composite or", "strip crown"), ("POSTERIOR", "Cermet, composite,", "steel crown"), ("PULP", "Pulpotomy, pulpectomy,", "extraction, prosthesis")]):
        p.append(B(30 + i * 193, 344, 180, 76, "#c4b5fd", t))
    p.append(_arrow(410, 420, 410, 442))
    p.append(B(230, 444, 360, 40, "#38bdf8", ["RECALL EVERY 6 MONTHS"]))
    p.append('</svg>')
    return "".join(p)


def _svg_ch43_timeline():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="CHEMOMECHANICAL CARIES REMOVAL: EVOLUTION (TPD p525-531)")]
    p.append('<path d="M40 112 H780" stroke="#38bdf8" stroke-width="4" stroke-linecap="round"/>')
    d = [("1975", "NaOCl 5%", ["Habib et al.", "Toxic to", "healthy tissue"], "#94a3b8"), ("Next", "GK-101", ["N-monochloro-", "glycine", "Very slow"], "#fbbf24"), ("1984", "Caridex", ["GK-101E, amino-", "butyric acid", "Heated, bulky"], "#fb923c"), ("1998", "Carisolv", ["Three amino acids", "Gel, no pump", "Needs training"], "#f472b6"), ("2003", "Papacarie", ["Papain enzyme", "Toluidine blue", "Public health"], "#34d399")]
    for i, (y, n, l, col) in enumerate(d):
        x = 92 + i * 159
        p.append(f'<circle cx="{x}" cy="112" r="10" fill="{col}" stroke="#f8fafc" stroke-width="2"/><text x="{x}" y="88" fill="#fcd34d" font-size="13" font-weight="700" text-anchor="middle">{y}</text>')
        p.append(f'<rect x="{x - 72}" y="138" width="144" height="118" rx="8" fill="#13223e" stroke="{col}" stroke-width="1.6"/><text x="{x}" y="162" fill="{col}" font-size="13.5" font-weight="700" text-anchor="middle">{n}</text>')
        p.append(_lines(x, 188, l, 12, 22, anchor="middle"))
    p.append(_panel(20, 274, 780, 148, "HOW CARIDEX SOFTENS CARIOUS DENTIN (TPD p525-526)", "#fb923c"))
    for i, (a, b) in enumerate([("Degraded collagen", "is chlorinated"), ("Hydroxyproline becomes", "pyrrole-2-carboxylic acid"), ("Altered fibers", "are disrupted"), ("Carious dentin", "is scraped away")]):
        x = 36 + i * 193
        p.append(_box(x, 326, 168, 62, "#fb923c", [(a, "#fed7aa", True), (b, "#e2e8f0", False)], 12))
        if i < 3:
            p.append(_arrow(x + 169, 357, x + 191, 357))
    p.append('</svg>')
    return "".join(p)


def _svg_ch43_carisolv():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="CARISOLV: FROM SYRINGE TO CLEAN CAVITY (TPD p526-531)")]
    def tooth(x, y, st):
        s = f'<path d="M{x} {y + 20} Q{x + 36} {y - 4} {x + 66} {y + 14} Q{x + 96} {y - 4} {x + 132} {y + 20} Q{x + 142} {y + 76} {x + 124} {y + 112} H{x + 8} Q{x - 10} {y + 76} {x} {y + 20} Z" fill="#e2e8f0"/><path d="M{x + 14} {y + 44} Q{x + 66} {y + 22} {x + 118} {y + 44} Q{x + 122} {y + 84} {x + 112} {y + 112} H{x + 20} Q{x + 10} {y + 84} {x + 14} {y + 44} Z" fill="#fde68a"/>'
        c = f'M{x + 42} {y + 8} L{x + 90} {y + 8} L{x + 96} {y + 56} Q{x + 66} {y + 84} {x + 36} {y + 56} Z'
        s += f'<path d="{c}" fill="#0b1329"/>'
        if st in (0, 1):
            s += f'<path d="M{x + 38} {y + 42} H{x + 94} L{x + 96} {y + 56} Q{x + 66} {y + 84} {x + 36} {y + 56} Z" fill="#78350f"/>'
        if st == 0:
            s += f'<path d="M{x + 41} {y + 18} H{x + 91} L{x + 94} {y + 44} H{x + 38} Z" fill="#f472b6" fill-opacity="0.9"/>'
        if st == 1:
            s += f'<path d="M{x + 41} {y + 22} H{x + 91} L{x + 94} {y + 48} H{x + 38} Z" fill="#9d8f99"/><path d="M{x + 112} {y - 34} L{x + 70} {y + 44}" stroke="#94a3b8" stroke-width="6" stroke-linecap="round"/><circle cx="{x + 70}" cy="{y + 46}" r="7" fill="#34d399"/>'
        return s
    for k, (t, col) in enumerate([("NaOCl 0.5%", "#e2e8f0"), ("3 amino acids", "#f472b6")]):
        y = 92 + k * 54
        p.append(f'<rect x="40" y="{y}" width="96" height="22" rx="4" fill="{col}" stroke="#94a3b8"/><path d="M136 {y + 11} H158" stroke="#94a3b8" stroke-width="4"/><path d="M40 {y + 11} H24 M24 {y + 2} V{y + 20}" stroke="#94a3b8" stroke-width="3"/><text x="88" y="{y + 38}" fill="#e2e8f0" font-size="11.5" text-anchor="middle">{t}</text>')
    p.append(_arrow(164, 130, 208, 130))
    for i, st in enumerate([0, 1, 2]):
        x = 226 + i * 200
        p.append(tooth(x, 84, st))
        if i < 2:
            p.append(_arrow(x + 144, 140, x + 188, 140))
    for x, t in [(90, "1. MIX"), (292, "2. SOAK, 30 SECONDS"), (492, "3. SCRAPE"), (692, "4. CLEAN AND HARD")]:
        p.append(f'<text x="{x}" y="228" fill="#fcd34d" font-size="12.5" font-weight="700" text-anchor="middle">{t}</text>')
    for x, t in [(292, "Gel on carious dentin"), (492, "Cloudy gel: continue"), (692, "Gel stays clear: stop")]:
        p.append(f'<text x="{x}" y="248" fill="#cbd5e1" font-size="12" text-anchor="middle">{t}</text>')
    p.append(_panel(20, 266, 380, 218, "MODE OF ACTION (TPD p528)", "#f472b6"))
    p.append(_lines(210, 314, ["Amino acids bind chlorine: chloramines, pH 11", "Three charges reach the whole collagen fiber", "Chlorine less reactive to healthy tissue", "Degraded collagen has an open structure", "It breaks down; sound collagen resists"], 12, 32, anchor="middle"))
    p.append(_panel(420, 266, 380, 218, "HAND INSTRUMENTS (TPD p528-529)", "#38bdf8"))
    for i, (n, a, b) in enumerate([("1", "Star 3, flat 0", "Crown margins"), ("2", "Multistar, star 3", "Basic instrument"), ("3", "Star 2, star 1", "Small cavities"), ("4", "Flat 3, flat 2", "Near the pulp"), ("5", "Flat 1, flat 0", "Dentino-enamel junction")]):
        y = 316 + i * 33
        p.append(f'<circle cx="444" cy="{y - 4}" r="11" fill="#38bdf8"/><text x="444" y="{y}" fill="#0b1329" font-size="12" font-weight="700" text-anchor="middle">{n}</text><text x="466" y="{y}" fill="#f8fafc" font-size="12.5">{a}</text><text x="610" y="{y}" fill="#7dd3fc" font-size="12.5">{b}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch43_papain():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="PAPAIN GEL: CLINICAL STEPS (TPD p532)")]
    st = [("1. PREPARE", ["Radiograph; pumice", "prophylaxis; rinse"], "#38bdf8"), ("2. ISOLATE", ["Isolate the", "target tooth"], "#38bdf8"), ("3. APPLY GEL", ["Work time", "30-40 seconds"], "#60a5fa"),
          ("4. SCRAPE", ["Back of excavator,", "pendulum; never cut"], "#fbbf24"), ("5. CHECK", ["Glassy cavity:", "caries-free"], "#34d399"), ("6. FINISH", ["Chlorhexidine or water,", "dry, restore"], "#34d399")]
    for i, (t, l, col) in enumerate(st):
        x = 20 + (i % 3) * 270
        y = 52 + (i // 3) * 122
        p.append(_panel(x, y, 240, 100, t, col))
        p.append(_lines(x + 120, y + 52, l, 12.5, 22, anchor="middle"))
        if i % 3 < 2:
            p.append(_arrow(x + 242, y + 50, x + 268, y + 50))
    p.append('<path d="M680 152 V163 H140 V172" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M135 166 L140 174 L145 166 Z" fill="#94a3b8"/>')
    p.append(_panel(20, 292, 510, 142, "WHAT THE GEL DOES", "#60a5fa"))
    p.append('<path d="M46 350 H176 V404 Q111 424 46 404 Z" fill="#78350f"/><path d="M46 338 H176 V368 H46 Z" fill="#3b82f6" fill-opacity="0.85"/>')
    for cx, cy, r in [(66, 356, 5), (88, 348, 4), (108, 360, 6), (132, 350, 4), (154, 358, 5), (98, 334, 4), (142, 332, 5)]:
        p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#e0f2fe" stroke-width="1.6"/>')
    p.append(_lines(196, 348, ["Papain breaks partially degraded collagen", "Helps remove the fibrin mantle of caries", "Oxygen is freed: bubbles, gel turns cloudy"], 12.5, 28, anchor="start"))
    p.append(_panel(550, 292, 250, 142, "CONTENTS (TPD p531)", "#34d399"))
    p.append(_lines(675, 340, ["Papain from Carica papaya", "Chloramines", "Toluidine blue", "Salts, thickening vehicle"], 12.5, 24, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch26_fissures():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="FISSURE TYPES (NAGANO 1961) AND FISSURE CARIES (TPD p281-282)")]
    d = [("V", "34%", "M-30 0 L0 56 L30 0", "Wide top, narrow", "bottom", "#34d399"),
         ("U", "14%", "M-17 0 V34 Q-17 56 0 56 Q17 56 17 34 V0", "Same width top", "to bottom", "#34d399"),
         ("I", "19%", "M-4 0 V62 H4 V0", "Extremely", "narrow slit", "#fbbf24"),
         ("IK", "26%", "M-4 0 V34 Q-22 44 -14 60 Q0 74 14 60 Q22 44 4 34 V0", "Narrow slit, larger", "space at bottom", "#fb923c"),
         ("Inverted Y", "7%", "M-5 0 V34 L-24 62 L-15 68 L0 46 L15 68 L24 62 L5 34 V0", "Most prone", "to caries", "#f43f5e")]
    for i, (n, pc, path, a, b, col) in enumerate(d):
        x = 90 + i * 160
        p.append(f'<path d="M{x - 68} 168 V112 Q{x - 60} 70 {x - 34} 70 Q{x - 14} 74 {x - 4} 92 H{x + 4} Q{x + 14} 74 {x + 34} 70 Q{x + 60} 70 {x + 68} 112 V168 Z" fill="#e2e8f0"/>')
        p.append(f'<g transform="translate({x} 84)"><path d="{path}" fill="#0b1329" stroke="{col}" stroke-width="2.5"/></g>')
        p.append(f'<text x="{x}" y="194" fill="{col}" font-size="14" font-weight="700" text-anchor="middle">{n}: {pc}</text>')
        p.append(_lines(x, 214, [a, b], 11.5, 17, anchor="middle"))
    p.append('<text x="410" y="254" fill="#fcd34d" font-size="12.5" text-anchor="middle">V and U: self-cleansing, non-invasive. I and K: caries susceptible, invasive technique (TOP p241)</text>')
    st = [("1. TWO WALL LESIONS", "At the orifice, on opposing inclines", 0), ("2. UNION AT THE BASE", "Two lesions coalesce", 1), ("3. SPREAD ALONG THE DEJ", "Enamel support lost: cavitation", 2)]
    for i, (t, c, k) in enumerate(st):
        x = 20 + i * 266
        cx = x + 124
        p.append(_panel(x, 272, 248, 182, t, "#38bdf8"))
        p.append(f'<rect x="{x + 24}" y="312" width="200" height="82" fill="#e2e8f0"/><rect x="{x + 24}" y="394" width="200" height="26" fill="#fde68a"/>')
        if k == 0:
            p.append(f'<path d="M{cx - 26} 312 L{cx - 4} 312 V350 Z M{cx + 26} 312 L{cx + 4} 312 V350 Z" fill="#92400e"/>')
        if k >= 1:
            p.append(f'<path d="M{cx - 18} 312 H{cx + 18} L{cx + 30} 380 Q{cx} 396 {cx - 30} 380 Z" fill="#92400e"/>')
        if k == 2:
            p.append(f'<path d="M{cx - 56} 394 Q{cx} 372 {cx + 56} 394 L{cx + 24} 416 H{cx - 24} Z" fill="#78350f"/>')
        p.append(f'<path d="M{cx - 4} 312 V368 H{cx + 4} V312 Z" fill="#0b1329"/>')
        if k == 0:
            p.append(f'<text x="{x + 34}" y="386" fill="#334155" font-size="11">Enamel</text><text x="{x + 34}" y="411" fill="#713f12" font-size="11">Dentin</text>')
        p.append(f'<text x="{cx}" y="441" fill="#cbd5e1" font-size="11.5" text-anchor="middle">{c}</text>')
        if i < 2:
            p.append(_arrow(x + 249, 362, x + 265, 362))
    p.append('</svg>')
    return "".join(p)


def _svg_ch26_types():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="CLASSIFICATION OF PIT AND FISSURE SEALANTS (TPD p282-284)")]
    p.append(_box(300, 48, 220, 34, "#f43f5e", [("SEALANTS", "#fecdd3", True)], 13))
    d = [("MONOMER", ["MMA, TEGDM", "BPD, Bis-GMA", "ESPE monomer", "PMU"], "#38bdf8"), ("GENERATION", ["1. UV light", "2. Self cure", "3. Visible light", "4. Fluoride releasing"], "#a78bfa"),
         ("FILLER", ["Unfilled: flows,", "abrades", "Filled: resists wear,", "adjust occlusion"], "#fbbf24"), ("COLOR", ["Clear: Helioseal", "Opaque: Delton", "Colored: Clinpro", "(pink on setting)"], "#f472b6"), ("CURING", ["Auto-", "polymerizing", "Light cure"], "#34d399")]
    p.append('<path d="M410 82 V98 M92 98 H728" stroke="#94a3b8" stroke-width="2" fill="none"/>')
    for i, (t, l, col) in enumerate(d):
        x = 18 + i * 159
        p.append(_arrow(x + 74, 98, x + 74, 114))
        p.append(_panel(x, 116, 148, 130, t, col))
        p.append(_lines(x + 74, 166, l, 12, 21, anchor="middle"))
    p.append(_panel(18, 262, 392, 192, "RATING AGAINST THE IDEAL (TPD p284)", "#fbbf24"))
    for i, (n, v, col) in enumerate([("Ideal", 100, "#34d399"), ("Light cured, filled", 75, "#38bdf8"), ("Light cured, unfilled", 62, "#a78bfa"), ("Self cured", 53, "#fb923c")]):
        y = 304 + i * 36
        p.append(f'<text x="34" y="{y + 15}" fill="#e2e8f0" font-size="12">{n}</text><rect x="164" y="{y}" width="{v * 1.9:.0f}" height="20" rx="4" fill="{col}"/><text x="{170 + v * 1.9:.0f}" y="{y + 15}" fill="#f8fafc" font-size="12" font-weight="700">{v}%</text>')
    p.append(_panel(426, 262, 376, 192, "CURRENT PRODUCTS (TPD p290-292)", "#34d399"))
    for i, (a, b) in enumerate([("Fluoride", "Seal-Rite, FluoroShield, Conceal F"), ("Fluorescing", "Delton Seal-N-Glo, UV pen"), ("Moist bonding", "Embrace WetBond, 12 microns"), ("With ACP", "Aegis, acts at pH 5.9"), ("BPA-free", "UltraSeal XT hydro")]):
        y = 314 + i * 29
        p.append(f'<text x="440" y="{y}" fill="#6ee7b7" font-size="12" font-weight="700">{a}</text><text x="540" y="{y}" fill="#e2e8f0" font-size="12">{b}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch26_selection():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="SHOULD THIS FISSURE BE SEALED? (TOP p242-243)")]
    p.append(_panel(20, 48, 380, 104, "SEAL", "#34d399"))
    p.append(_lines(210, 96, ["Deep or stained fissures, no softness", "Erupted; can be isolated", "No proximal caries"], 12, 20, anchor="middle"))
    p.append(_panel(420, 48, 380, 104, "DO NOT SEAL", "#f43f5e"))
    p.append(_lines(610, 96, ["Caries-free for 4 years or longer", "Tooth cannot be isolated", "Caries on the proximal surface"], 12, 20, anchor="middle"))
    p.append(_box(250, 170, 320, 34, "#fbbf24", [("Doubt about the occlusal surface", "#fde68a", True)], 13))
    p.append(_arrow(410, 204, 410, 220))
    p.append(_box(280, 222, 260, 34, "#38bdf8", [("Bite wing radiograph", "#bae6fd", True)], 13))
    p.append('<path d="M410 256 V270 M144 270 H676" stroke="#94a3b8" stroke-width="2" fill="none"/>')
    d = [("No dentin involvement", ["SEAL", "Recall: integrity,", "retention, caries"], "#34d399"), ("Early dentin suspected", ["OPEN WITH SMALL BURS", "Minimal composite", "plus sealant"], "#fbbf24"), ("Extensive caries", ["RESTORE", "Standard dental", "restoration"], "#f43f5e")]
    for i, (t, l, col) in enumerate(d):
        x = 20 + i * 266
        p.append(_arrow(x + 124, 270, x + 124, 286))
        p.append(_box(x, 288, 248, 34, col, [(t, "#f8fafc", True)], 12.5))
        p.append(_arrow(x + 124, 322, x + 124, 338))
        p.append(_box(x, 340, 248, 72, col, [(l[0], "#fcd34d", True), (l[1], "#e2e8f0", False), (l[2], "#e2e8f0", False)], 12.5))
    p.append(_panel(20, 426, 780, 60, "AGES FOR SEALING (TOP p242)", "#a78bfa"))
    p.append('<text x="410" y="472" fill="#e2e8f0" font-size="12.5" text-anchor="middle">Primary molars 3-4 years; first permanent molar 6-7 years; second permanent molar and premolars 11-13 years</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch26_etching():
    p = [_SVG_OPEN.format(w=820, h=510), _TITLE.format(x=410, t="ACID ETCHING AND SEALANT PLACEMENT (TPD p285-289)")]
    p.append(_panel(20, 48, 390, 262, "ETCHED ENAMEL AND RESIN TAGS", "#38bdf8"))
    p.append('<rect x="40" y="84" width="200" height="40" fill="#60a5fa"/><text x="140" y="109" fill="#0b1329" font-size="13" font-weight="700" text-anchor="middle">Sealant</text>')
    p.append('<rect x="40" y="124" width="200" height="166" fill="#e2e8f0"/>')
    for i in range(8):
        x = 47 + i * 24.5
        p.append(f'<path d="M{x:.1f} 122 L{x + 3:.1f} {212 if i % 2 else 194} H{x + 9:.1f} L{x + 12:.1f} 122 Z" fill="#60a5fa"/>')
    for y, a, b in [(124, "Etched zone", "10 microns"), (158, "Qualitative porous", "20 microns"), (208, "Quantitative porous", "20 microns")]:
        p.append(f'<path d="M240 {y} H258" stroke="#fcd34d" stroke-width="2"/><text x="262" y="{y + 18}" fill="#fcd34d" font-size="12" font-weight="700">{a}</text><text x="262" y="{y + 34}" fill="#e2e8f0" font-size="12">{b}</text>')
    p.append('<path d="M240 258 H258" stroke="#fcd34d" stroke-width="2"/><text x="262" y="280" fill="#94a3b8" font-size="12">Sound enamel</text>')
    p.append(_panel(426, 48, 374, 262, "ETCH PATTERNS (SILVERSTONE 1975)", "#f472b6"))
    for k, (t, a, b) in enumerate([("Type 1", "Prism centers", "hollowed"), ("Type 2", "Peripheries lost,", "cores project"), ("Type 3", "General", "roughening")]):
        x = 440 + k * 121
        p.append(f'<rect x="{x}" y="88" width="106" height="130" rx="6" fill="#cbd5e1"/>')
        for r in range(4):
            for c in range(3):
                cx, cy = x + 20 + c * 33, 106 + r * 31
                if k == 0:
                    p.append(f'<circle cx="{cx}" cy="{cy}" r="12" fill="#f8fafc" stroke="#64748b" stroke-width="3"/><circle cx="{cx}" cy="{cy}" r="7" fill="#0f172a"/>')
                elif k == 1:
                    p.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="#0f172a"/><circle cx="{cx}" cy="{cy}" r="9" fill="#f8fafc"/>')
                else:
                    p.append(f'<path d="M{cx - 12} {cy + 4} l6 -9 l5 7 l6 -8 l6 9" stroke="#334155" stroke-width="2.5" fill="none"/>')
        p.append(f'<text x="{x + 53}" y="244" fill="#fbcfe8" font-size="13" font-weight="700" text-anchor="middle">{t}</text>')
        p.append(_lines(x + 53, 264, [a, b], 11.5, 17, anchor="middle"))
    st = [("ISOLATE", "Rubber dam or", "cotton rolls"), ("ETCH 37%", "Primary 30 s", "Permanent 20 s"), ("WASH", "30 seconds", "air water spray"), ("DRY", "15 seconds", "frosted white"), ("BOND", "Displaces saliva", "better wetting"), ("SEAL, CURE", "Lower: distal", "to mesial")]
    for i, (t, a, b) in enumerate(st):
        x = 20 + i * 132
        p.append(_box(x, 330, 120, 84, "#34d399", [(t, "#6ee7b7", True), (a, "#e2e8f0", False), (b, "#e2e8f0", False)], 12))
        if i < 5:
            p.append(_arrow(x + 120, 372, x + 131, 372))
    p.append(_panel(20, 430, 780, 66, "SALIVA CONTAMINATION", "#f43f5e"))
    p.append('<text x="410" y="480" fill="#fecdd3" font-size="13" text-anchor="middle">1 second of saliva gives a layer that resists 30 seconds of rinsing: re-etch for 10 seconds and repeat</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch26_retention():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="COMPLETE SEALANT RETENTION OVER TIME (TPD p289)")]
    p.append(_panel(20, 48, 500, 372, "COMPLETE RETENTION, PERCENT OF SEALANTS", "#38bdf8"))
    p.append('<path d="M56 90 V376 H506" stroke="#94a3b8" stroke-width="2" fill="none"/>')
    for i, (y, v) in enumerate([(1, 92), (2, 85), (3, 71), (5, 67), (7, 66), (10, 53), (20, 28)]):
        x = 70 + i * 62
        h = v * 2.7
        p.append(f'<rect x="{x}" y="{376 - h:.0f}" width="44" height="{h:.0f}" rx="4" fill="#38bdf8"/><text x="{x + 22}" y="{368 - h:.0f}" fill="#f8fafc" font-size="13" font-weight="700" text-anchor="middle">{v}</text><text x="{x + 22}" y="396" fill="#cbd5e1" font-size="12" text-anchor="middle">{y} yr</text>')
    p.append(_panel(536, 48, 264, 200, "CARIES FREE AT 15 YEARS", "#34d399"))
    for i, (n, v, col) in enumerate([("Sealed once", 68.8, "#34d399"), ("Unsealed", 17, "#f43f5e")]):
        y = 98 + i * 66
        p.append(f'<text x="552" y="{y}" fill="#e2e8f0" font-size="12.5">{n}</text><rect x="552" y="{y + 8}" width="{v * 2.5:.0f}" height="22" rx="4" fill="{col}"/><text x="{560 + v * 2.5:.0f}" y="{y + 24}" fill="#f8fafc" font-size="13" font-weight="700">{v}%</text>')
    p.append('<text x="668" y="234" fill="#94a3b8" font-size="11.5" text-anchor="middle">Simonsen, permanent molars</text>')
    p.append(_panel(536, 262, 264, 158, "NUMBERS TO QUOTE", "#fbbf24"))
    p.append(_lines(668, 310, ["Cost if unsealed: 1.64 times in 10 years", "(TPD p290)", "Fissure caries: 76% less than unsealed", "at 2-3 years (AAPD p5)"], 11.5, 26, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch29_metabolism():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="METABOLISM OF FLUORIDE (TPD p326)")]
    p.append(_box(20, 60, 170, 70, "#38bdf8", [("INTAKE", "#bae6fd", True), ("Water, food, tea", "#e2e8f0", False), ("dental products", "#e2e8f0", False)], 12))
    p.append(_arrow(190, 95, 230, 95))
    p.append(_box(232, 60, 200, 70, "#fbbf24", [("STOMACH", "#fde68a", True), ("Passive diffusion", "#e2e8f0", False), ("faster when acid", "#e2e8f0", False)], 12))
    p.append(_arrow(432, 95, 472, 95))
    p.append(_box(474, 60, 326, 70, "#f43f5e", [("PLASMA", "#fecdd3", True), ("Ionic, not bound to protein", "#e2e8f0", False), ("Half-life 4 to 10 hours", "#fcd34d", True)], 12))
    p.append('<path d="M637 130 V148 M110 148 H700" stroke="#94a3b8" stroke-width="2" fill="none"/>')
    d = [("BONE AND TEETH", ["99 percent in bone"], "#a78bfa"), ("SOFT TISSUE", ["Below plasma level,", "except the kidney"], "#38bdf8"), ("PLACENTA", ["Fetal level 75%", "of the mother"], "#f472b6"), ("SALIVA", ["About 1 micromol/L", "then to plaque"], "#34d399")]
    for i, (t, l, col) in enumerate(d):
        x = 20 + i * 197
        p.append(_arrow(x + 90, 148, x + 90, 166))
        p.append(_box(x, 168, 180, 70, col, [(t, "#f8fafc", True)] + [(a, "#e2e8f0", False) for a in l], 12))
    p.append(_panel(20, 256, 380, 204, "EXCRETION", "#34d399"))
    for i, (a, b) in enumerate([("Kidney, 3 hours", "30 percent"), ("Kidney, 24 hours", "40 to 60 percent"), ("Faeces", "10 percent"), ("Sweat, 1 hour", "10 to 25 percent"), ("Breast milk", "0.01 to 0.05 ppm"), ("Renal clearance", "30 to 50 mL/min")]):
        y = 306 + i * 27
        p.append(f'<text x="40" y="{y}" fill="#e2e8f0" font-size="12.5">{a}</text><text x="380" y="{y}" fill="#6ee7b7" font-size="12.5" font-weight="700" text-anchor="end">{b}</text>')
    p.append(_panel(420, 256, 380, 204, "FLUORIDE IN THE TOOTH (ppm)", "#fbbf24"))
    for i, (n, v, tx, col) in enumerate([("Cementum", 4500, "4500", "#f43f5e"), ("Enamel", 3200, "2200 to 3200", "#38bdf8"), ("Pulp", 650, "100 to 650", "#f472b6"), ("Dentin", 300, "200 to 300", "#fbbf24")]):
        y = 300 + i * 38
        w = v / 4500 * 180
        p.append(f'<text x="438" y="{y + 16}" fill="#e2e8f0" font-size="12.5">{n}</text><rect x="516" y="{y}" width="{w:.0f}" height="22" rx="4" fill="{col}"/><text x="{524 + w:.0f}" y="{y + 16}" fill="#f8fafc" font-size="12" font-weight="700">{tx}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch29_history():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="FLUORIDE TIMELINE AND MILESTONE STUDIES (TPD p327-331; TOP p248-249)")]
    p.append('<path d="M30 116 H796" stroke="#94a3b8" stroke-width="3"/>')
    for i, (y, a, b) in enumerate([("1901", "McKay", "Colorado stains"), ("1916", "McKay, Black", "6,873 people"), ("1931", "Churchill", "13.7 ppm"), ("1934", "Dean", "Shoe Leather"), ("1939", "Dean", "4 Illinois cities"), ("1945", "Grand Rapids", "25 January"), ("1969", "WHO", "1 ppm")]):
        x = 66 + i * 114
        p.append(f'<circle cx="{x}" cy="116" r="8" fill="#fbbf24"/><text x="{x}" y="96" fill="#fcd34d" font-size="14" font-weight="700" text-anchor="middle">{y}</text>')
        p.append(f'<text x="{x}" y="144" fill="#f8fafc" font-size="12" font-weight="700" text-anchor="middle">{a}</text><text x="{x}" y="161" fill="#cbd5e1" font-size="11.5" text-anchor="middle">{b}</text>')
    p.append(_panel(20, 184, 390, 276, "SHOE LEATHER SURVEY: WATER FLUORIDE", "#f472b6"))
    for i, (a, b, c) in enumerate([("1 ppm or less", "No mottling of esthetic significance", "#f8fafc"), ("2 to 3 ppm", "Dull chalky teeth", "#e2e8f0"), ("3 ppm or more", "Mottling widespread", "#d6b88a"), ("4 ppm or more", "Discrete pitting", "#a16207")]):
        y = 224 + i * 48
        p.append(f'<rect x="36" y="{y}" width="30" height="38" rx="8" fill="{c}" stroke="#64748b"/>')
        if i == 3:
            p.append(f'<circle cx="45" cy="{y + 12}" r="3" fill="#292524"/><circle cx="56" cy="{y + 20}" r="3" fill="#292524"/><circle cx="46" cy="{y + 28}" r="3" fill="#292524"/>')
        p.append(f'<text x="80" y="{y + 16}" fill="#fcd34d" font-size="12.5" font-weight="700">{a}</text><text x="80" y="{y + 33}" fill="#e2e8f0" font-size="12">{b}</text>')
    p.append('<text x="215" y="440" fill="#94a3b8" font-size="12" text-anchor="middle">1197 questionnaires, 632 replies, 97 localities</text>')
    p.append(_panel(426, 184, 374, 276, "CARIES REDUCTION, PERCENT", "#38bdf8"))
    for i, (n, v, col) in enumerate([("Tiel: smooth surface", 88, "#34d399"), ("Tiel: pit and fissure", 43, "#fb923c"), ("Hastings: approximal", 69, "#34d399"), ("Hastings: occlusal", 49, "#fb923c"), ("Brantford", 50, "#38bdf8"), ("Evanston", 40, "#38bdf8")]):
        y = 226 + i * 37
        p.append(f'<text x="440" y="{y + 15}" fill="#e2e8f0" font-size="12">{n}</text><rect x="576" y="{y}" width="{v * 1.9:.0f}" height="21" rx="4" fill="{col}"/><text x="{584 + v * 1.9:.0f}" y="{y + 16}" fill="#f8fafc" font-size="12.5" font-weight="700">{v}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch29_mechanism():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="VOID THEORY AND THE HF TRAP (TPD p328-329; TOP p251-252)")]
    p.append(_panel(20, 48, 460, 250, "CALCIUM TRIANGLE SEEN FROM THE SIDE", "#38bdf8"))
    for k, (t, a) in enumerate([("Hydroxyapatite", "OH off the plane"), ("Void", "One OH eliminated"), ("Fluorapatite", "F in the plane")]):
        cx = 98 + k * 152
        for r in range(3):
            y = 108 + r * 56
            p.append(f'<path d="M{cx - 46} {y} H{cx + 46}" stroke="#64748b" stroke-width="2"/><circle cx="{cx - 46}" cy="{y}" r="9" fill="#a78bfa"/><circle cx="{cx + 46}" cy="{y}" r="9" fill="#a78bfa"/>')
            if k == 1 and r == 1:
                p.append(f'<circle cx="{cx}" cy="{y - 9}" r="11" fill="none" stroke="#f43f5e" stroke-width="2" stroke-dasharray="4 3"/>')
            elif k == 2:
                p.append(f'<circle cx="{cx}" cy="{y}" r="11" fill="#34d399"/><text x="{cx}" y="{y + 4}" fill="#052e16" font-size="12" font-weight="700" text-anchor="middle">F</text>')
            else:
                p.append(f'<circle cx="{cx}" cy="{y - 9}" r="11" fill="#fbbf24"/><text x="{cx}" y="{y - 5}" fill="#422006" font-size="10.5" font-weight="700" text-anchor="middle">OH</text>')
        p.append(f'<text x="{cx}" y="258" fill="#fcd34d" font-size="12.5" font-weight="700" text-anchor="middle">{t}</text><text x="{cx}" y="276" fill="#e2e8f0" font-size="12" text-anchor="middle">{a}</text>')
    p.append('<text x="250" y="292" fill="#c4b5fd" font-size="11.5" text-anchor="middle">Purple: calcium</text>')
    p.append(_panel(496, 48, 304, 250, "HF ENTERS THE BACTERIUM", "#f43f5e"))
    p.append('<rect x="516" y="86" width="264" height="64" rx="8" fill="#3b1220"/><text x="648" y="108" fill="#fecdd3" font-size="12.5" font-weight="700" text-anchor="middle">Plaque, pH 4</text><text x="648" y="132" fill="#f8fafc" font-size="13" text-anchor="middle">H + F becomes HF</text>')
    p.append(_arrow(648, 150, 648, 186))
    p.append('<text x="660" y="172" fill="#fcd34d" font-size="12">HF crosses the wall</text>')
    p.append('<rect x="516" y="188" width="264" height="96" rx="40" fill="#12314a" stroke="#38bdf8" stroke-width="3"/><text x="648" y="212" fill="#bae6fd" font-size="12.5" font-weight="700" text-anchor="middle">Inside the cell, pH 7</text><text x="648" y="236" fill="#f8fafc" font-size="13" text-anchor="middle">HF splits: H acidifies the cell</text><text x="648" y="260" fill="#6ee7b7" font-size="13" font-weight="700" text-anchor="middle">F blocks enolase</text>')
    p.append(_panel(20, 314, 780, 168, "NINE MECHANISMS (TABLE 29.1)", "#fbbf24"))
    for i, t in enumerate(["1. Improved crystallinity", "2. Void theory", "3. Lower acid solubility", "4. Enzyme inhibition", "5. Suppressing the flora", "6. Antibacterial action", "7. Lower surface energy", "8. Desorption of protein", "9. Altered tooth shape"]):
        p.append(_box(36 + (i % 3) * 254, 350 + (i // 3) * 42, 240, 34, ["#38bdf8", "#f43f5e", "#34d399"][i // 3], [(t, "#f8fafc", True)], 12.5))
    p.append('</svg>')
    return "".join(p)


def _svg_ch29_water():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="OPTIMUM WATER FLUORIDE AND EQUIPMENT (TPD p331)")]
    p.append(_panel(20, 48, 390, 230, "RICHARDS 1967: WARMER CLIMATE, LESS FLUORIDE", "#f43f5e"))
    p.append('<rect x="56" y="88" width="26" height="150" rx="13" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/><rect x="62" y="120" width="14" height="124" fill="#f43f5e"/><circle cx="69" cy="250" r="18" fill="#f43f5e"/>')
    for i, (a, b, col) in enumerate([("Above 26.7 C", "0.5 to 0.7 ppm", "#f43f5e"), ("18.9 to 26.6 C", "0.8 to 1.0 ppm", "#fbbf24"), ("Below 18.3 C", "1.1 to 1.3 ppm", "#38bdf8")]):
        p.append(_box(108, 86 + i * 60, 284, 50, col, [(a, "#f8fafc", True), (b, "#fcd34d", True)], 13.5))
    p.append(_panel(426, 48, 374, 230, "GALAGAN AND VERMILLION 1957", "#a78bfa"))
    p.append(_box(446, 88, 334, 40, "#a78bfa", [("ppm F = 0.34 / E", "#f8fafc", True)], 17))
    p.append(_box(446, 138, 334, 40, "#a78bfa", [("E = -0.038 + 0.0062 x t", "#f8fafc", True)], 16))
    p.append(_lines(446, 204, ["E: daily water intake of a child, oz per lb", "t: mean maximum daily temperature, F", "Example at 80 F (extra): 0.74 ppm"], 12.5, 24))
    for i, (t, a, b, c, col) in enumerate([("SATURATOR", "4% NaF solution, pumped in", "Clean the gravel bed", "Below 3.8 million L/day", "#38bdf8"), ("DRY FEEDER", "Powder to a dissolving basin", "Pipes block, powder compacts", "3.8 to 19 million L/day", "#fbbf24"), ("SOLUTION FEEDER", "Pump: hydrofluosilicic acid", "Needs acid-proof plastic", "Above 7.6 million L/day", "#34d399")]):
        p.append(_box(20 + i * 265, 296, 250, 98, col, [(t, "#f8fafc", True), (a, "#e2e8f0", False), (b, "#e2e8f0", False), (c, "#fcd34d", True)], 12.5))
    p.append(_box(20, 408, 780, 38, "#f472b6", [("School water: 4.5 times the normal level (TPD p332); 4 to 6 times (TOP p259)", "#fbcfe8", True)], 13))
    p.append('</svg>')
    return "".join(p)


def _svg_ch29_modes():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="MODES OF ADMINISTRATION AND SUPPLEMENT SCHEDULE (TOP p257; TPD p333)")]
    p.append(_panel(20, 48, 250, 200, "SYSTEMIC", "#38bdf8"))
    p.append(_lines(40, 96, ["Water: 1 ppm", "School water: 4.5 times", "Salt: Wespi 1955", "Milk: Ziegler 1956", "Sugar", "Drops, tablets, lozenges"], 13, 25))
    p.append(_panel(285, 48, 250, 200, "TOPICAL, PROFESSIONAL", "#fbbf24"))
    p.append(_lines(305, 96, ["Solution: NaF, SnF2, APF", "Gel", "Varnish", "Foam"], 13, 25))
    p.append(_panel(550, 48, 250, 200, "TOPICAL, SELF", "#34d399"))
    p.append(_lines(570, 96, ["Dentifrice", "Rinse", "Solution", "Floss", "Slow-release devices"], 13, 25))
    p.append(_panel(20, 264, 780, 200, "DAILY SUPPLEMENT (mg F) BY AGE AND WATER FLUORIDE", "#f472b6"))
    rows = [("Water fluoride", "Birth to 6 mo", "6 mo to 3 yr", "3 to 6 yr", "6 to 16 yr"), ("Below 0.3 ppm", "0", "0.25", "0.50", "1.00"), ("0.3 to 0.6 ppm", "0", "0", "0.25", "0.50"), ("Above 0.6 ppm", "0", "0", "0", "0")]
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            hot = r and c and v != "0"
            x, y = 36 + c * 151, 298 + r * 38
            p.append(f'<rect x="{x}" y="{y}" width="146" height="33" rx="5" fill="{"#14532d" if hot else "#1e293b"}"/><text x="{x + 73}" y="{y + 22}" fill="{"#fcd34d" if (r == 0 or c == 0) else "#f8fafc"}" font-size="{12.5 if (r == 0 or c == 0) else 15}" font-weight="700" text-anchor="middle">{v}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch29_topical():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="NaF, SnF2 AND APF COMPARED (TPD p333-336; TOP p262-264)")]
    d = [("SODIUM FLUORIDE", "#38bdf8", ["2 percent", "pH 7", "9200 ppm", "4 weekly visits", "3, 7, 11, 13 years", "Apply once, let dry", "CaF2", "45, then 36%"]),
         ("STANNOUS FLUORIDE", "#fbbf24", ["8 percent", "pH 2.1 to 2.3", "19,360 ppm", "Once a year", "Mix fresh each time", "Reapply 15 to 30 s", "Sn trifluorophosphate", "32%"]),
         ("ACIDULATED PHOSPHATE", "#34d399", ["1.23 percent F", "pH 3.0; gel 4 to 5", "12,300 ppm", "Twice a year", "Solution or tray gel", "Reapply 30 s", "DCPD, fluorapatite", "28%"])]
    for r, t in enumerate(["Strength", "pH", "Fluoride", "Visits", "Note", "In 4 minutes", "Product", "Caries less by"]):
        p.append(f'<text x="24" y="{104 + r * 28}" fill="#fcd34d" font-size="12.5" font-weight="700">{t}</text>')
    for i, (t, col, l) in enumerate(d):
        x = 130 + i * 226
        p.append(_panel(x, 48, 214, 264, t, col))
        p.append(_lines(x + 107, 104, l, 13, 28, anchor="middle"))
    p.append(_panel(20, 328, 780, 138, "CHOKING OFF EFFECT OF SODIUM FLUORIDE", "#f43f5e"))
    p.append('<rect x="50" y="424" width="420" height="30" fill="#e2e8f0"/><text x="260" y="444" fill="#0f172a" font-size="13" font-weight="700" text-anchor="middle">Enamel (hydroxyapatite)</text><rect x="50" y="402" width="420" height="22" fill="#38bdf8"/><text x="260" y="418" fill="#082f49" font-size="13" font-weight="700" text-anchor="middle">Thick CaF2 layer</text>')
    for x in (100, 180, 260, 340, 420):
        p.append(_arrow(x, 374, x, 400, "#f43f5e"))
        p.append(f'<text x="{x}" y="370" fill="#fecdd3" font-size="13" font-weight="700" text-anchor="middle">F</text>')
    p.append(_lines(490, 382, ["The first CaF2 layer blocks more fluoride,", "so NaF is applied once and left to dry.", "All: 4 minutes, nothing by mouth for", "30 minutes."], 13, 21))
    p.append('</svg>')
    return "".join(p)


def _svg_ch29_varnish():
    p = [_SVG_OPEN.format(w=820, h=520), _TITLE.format(x=410, t="FLUORIDE STRENGTH LADDER; VARNISH AND SDF STEPS")]
    p.append(_panel(20, 48, 780, 206, "PROFESSIONAL AGENTS, ppm FLUORIDE", "#38bdf8"))
    for i, (n, v, tx, col) in enumerate([("Fluor Protector varnish", 7000, "7,000", "#a78bfa"), ("NaF 2%; foam 0.92% F", 9200, "9,200", "#38bdf8"), ("APF 1.23% F", 12300, "12,300", "#34d399"), ("SnF2 8%", 19360, "19,360", "#fbbf24"), ("Duraphat varnish", 22600, "22,600", "#fb923c"), ("SDF 38%", 44800, "44,800", "#f43f5e")]):
        y = 84 + i * 27
        w = v / 44800 * 500
        p.append(f'<text x="38" y="{y + 15}" fill="#e2e8f0" font-size="12.5">{n}</text><rect x="196" y="{y}" width="{w:.0f}" height="20" rx="4" fill="{col}"/><text x="{204 + w:.0f}" y="{y + 15}" fill="#f8fafc" font-size="12.5" font-weight="700">{tx}</text>')
    p.append(_panel(20, 270, 382, 234, "VARNISH (TPD p337)", "#fb923c"))
    p.append(_lines(38, 320, ["1. Prophylaxis; dry the teeth", "2. No cotton rolls: varnish sticks", "3. 0.3 to 0.5 mL for the whole mouth", "4. Lower arch first, proximal surfaces first", "5. Mouth open for 4 minutes", "6. No rinsing or drinking for 1 hour", "7. Liquids, semisolids till next morning"], 13, 26))
    p.append(_panel(418, 270, 382, 234, "SDF 38% (AAPD GUIDELINE 2017, p8)", "#f43f5e"))
    p.append(_lines(436, 320, ["1. Consent: the lesion turns black", "2. Plastic dish, bib and glasses", "3. Remove debris; no excavation needed", "4. Protect gingiva; isolate; dry", "5. Dab on the affected surface only", "6. Gentle air for at least 1 minute", "7. Blot excess; isolate up to 3 minutes"], 13, 26))
    p.append('</svg>')
    return "".join(p)


def _svg_ch29_self():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="PASTE AMOUNTS, RINSES AND SLOW-RELEASE DEVICES")]
    p.append(_panel(20, 48, 440, 190, "FLUORIDE PASTE (AAPD, FLUORIDE THERAPY p3-4)", "#34d399"))
    for i, (t, a, w, h) in enumerate([("SMEAR: under 3 years", "0.1 mg F", 34, 8), ("PEA: 3 to 6 years", "0.25 mg F", 22, 22)]):
        y = 92 + i * 72
        p.append(f'<rect x="40" y="{y + 24}" width="150" height="12" rx="6" fill="#38bdf8"/>')
        for k in range(9):
            p.append(f'<rect x="{112 + k * 8}" y="{y + 4}" width="5" height="20" fill="#e2e8f0"/>')
        p.append(f'<rect x="{147 - w / 2}" y="{y + 4 - h}" width="{w}" height="{h}" rx="{h / 2}" fill="#6ee7b7"/>')
        p.append(f'<text x="212" y="{y + 16}" fill="#fcd34d" font-size="13" font-weight="700">{t}</text><text x="212" y="{y + 36}" fill="#e2e8f0" font-size="13">{a}, twice daily, supervised</text>')
    p.append('<text x="240" y="228" fill="#94a3b8" font-size="12" text-anchor="middle">TPD p339 and TOP p267: no fluoride paste below 4 years</text>')
    p.append(_panel(476, 48, 324, 190, "MOUTH RINSES (TOP p267)", "#fbbf24"))
    p.append(_lines(638, 100, ["HOME: 0.05% NaF, 225 ppm", "10 ml daily, 2.3 mg F", "SCHOOL: 0.2% NaF, 900 ppm", "10 ml weekly, 9.0 mg F", "Not for children under 5"], 13, 27, anchor="middle"))
    for i, (t, col, l) in enumerate([("COPOLYMER, COWSAR 1976", "#38bdf8", ["8 x 3 x 2 mm", "HEMA/MMA core and membrane", "0.02 to 1.0 mg F a day", "Up to 180 days"]), ("GLASS, LEEDS", "#a78bfa", ["Dome, kidney, then disk", "13.3 to 21.9% fluoride", "Dissolves slowly in saliva", "Up to 2 years"]), ("HA-EUDRAGIT RS100", "#f472b6", ["18 mg NaF", "Upper incisor, molar buccal", "0.15 mg F a day", "At least 1 month"])]):
        x = 20 + i * 265
        p.append(_panel(x, 254, 250, 220, t, col))
        cx = x + 125
        if i == 0:
            p.append(f'<rect x="{cx - 56}" y="298" width="112" height="42" rx="6" fill="#0ea5e9"/><rect x="{cx - 44}" y="307" width="88" height="24" rx="4" fill="#fcd34d"/><text x="{cx}" y="324" fill="#422006" font-size="12" font-weight="700" text-anchor="middle">NaF core</text>')
        elif i == 1:
            p.append(f'<path d="M{cx - 88} 338 Q{cx - 66} 292 {cx - 44} 338 Z" fill="#c4b5fd"/><path d="M{cx - 26} 316 Q{cx} 290 {cx + 26} 316 Q{cx + 24} 342 {cx + 8} 332 Q{cx} 326 {cx - 8} 332 Q{cx - 24} 342 {cx - 26} 316 Z" fill="#c4b5fd"/><rect x="{cx + 42}" y="298" width="44" height="40" rx="5" fill="none" stroke="#e2e8f0" stroke-width="3"/><circle cx="{cx + 64}" cy="318" r="13" fill="#c4b5fd"/>')
        else:
            p.append(f'<rect x="{cx - 46}" y="302" width="92" height="34" rx="17" fill="#f9a8d4"/>' + "".join(f'<circle cx="{cx - 30 + k * 12}" cy="{312 + (k % 2) * 13}" r="3" fill="#831843"/>' for k in range(6)))
        p.append(_lines(cx, 372, l, 13, 26, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch29_toxicity():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="DEAN'S INDEX AND THE EMERGENCY LADDER (TPD p339-341)")]
    d = [("0", "Normal", "Translucent"), ("0.5", "Questionable", "Few flecks"), ("1", "Very mild", "Up to 25%"), ("2", "Mild", "25 to 50%"), ("3", "Moderate", "All surfaces"), ("4", "Severe", "Pits, brown")]
    spots = [[], [(-12, 14), (10, 26)], [(-16, 14), (8, 10), (14, 30)], [(-16, 14), (8, 10), (14, 30), (-10, 40), (4, 56), (-18, 62)], [], []]
    for i, (s, n, c) in enumerate(d):
        cx = 84 + i * 130
        fill = ["#fdf6e3", "#fdf6e3", "#fdf6e3", "#fdf6e3", "#ffffff", "#d6b88a"][i]
        p.append(f'<path d="M{cx - 34} 60 H{cx + 34} Q{cx + 38} 130 {cx + 24} 152 Q{cx} 166 {cx - 24} 152 Q{cx - 38} 130 {cx - 34} 60 Z" fill="{fill}" stroke="#94a3b8" stroke-width="2"/>')
        for a, b in spots[i]:
            p.append(f'<ellipse cx="{cx + a}" cy="{66 + b}" rx="{4 if i == 1 else 10}" ry="{3 if i == 1 else 7}" fill="#ffffff" stroke="#94a3b8" stroke-width="1"/>')
        if i == 4:
            p.append(f'<path d="M{cx - 28} 84 Q{cx} 76 {cx + 28} 84 M{cx - 28} 104 Q{cx} 96 {cx + 28} 104 M{cx - 26} 124 Q{cx} 116 {cx + 26} 124" stroke="#cbd5e1" stroke-width="3" fill="none"/>')
        if i == 5:
            p.append("".join(f'<circle cx="{cx + a}" cy="{66 + b}" r="5" fill="#5b3410"/>' for a, b in [(-20, 14), (0, 10), (18, 20), (-12, 36), (12, 42), (-20, 58), (4, 64), (20, 70)]))
        p.append(f'<text x="{cx}" y="190" fill="#fcd34d" font-size="17" font-weight="700" text-anchor="middle">{s}</text><text x="{cx}" y="209" fill="#f8fafc" font-size="12.5" font-weight="700" text-anchor="middle">{n}</text><text x="{cx}" y="226" fill="#cbd5e1" font-size="12" text-anchor="middle">{c}</text>')
    for i, (t, col, l) in enumerate([("LESS THAN 5 mg/kg", "#34d399", ["Give milk", "Induce vomiting"]), ("MORE THAN 5 mg/kg", "#fbbf24", ["Milk, induce vomiting", "5% calcium gluconate", "Hospitalize"]), ("MORE THAN 15 mg/kg", "#f43f5e", ["Vomiting, hospitalize", "Cardiac monitoring", "Slow 10% calcium gluconate", "Urine output, shock care"])]):
        h = 100 + i * 30
        x = 20 + i * 265
        p.append(_panel(x, 420 - h, 250, h, t, col))
        p.append(_lines(x + 125, 420 - h + 48, l, 13, 24, anchor="middle"))
    p.append(_box(20, 436, 780, 48, "#38bdf8", [("Safe 8-16; toxic 16-32; lethal 32-64 mg/kg (TPD p339)", "#f8fafc", True), ("AAPD: probably toxic dose 5 mg/kg", "#fcd34d", True)], 13))
    p.append('</svg>')
    return "".join(p)


def _svg_ch29_nalgonda():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="NALGONDA TECHNIQUE, DOMESTIC (NAWALAKHE 1974; TPD p343)")]
    p.append('<path d="M70 130 H330 L312 430 H88 Z" fill="#13223e" stroke="#e2e8f0" stroke-width="3"/><path d="M74 176 H326 L314 394 H86 Z" fill="#1d6fa5"/><path d="M86 394 H314 L312 428 H88 Z" fill="#a16207"/>')
    p.append('<rect x="314" y="370" width="34" height="10" fill="#cbd5e1"/><rect x="340" y="370" width="10" height="24" fill="#cbd5e1"/>')
    p.append('<text x="200" y="280" fill="#e0f2fe" font-size="15" font-weight="700" text-anchor="middle">Clear water</text><text x="200" y="304" fill="#e0f2fe" font-size="13" text-anchor="middle">20 to 25 L container</text><text x="200" y="416" fill="#fef3c7" font-size="13" font-weight="700" text-anchor="middle">Sludge (flocs)</text>')
    p.append('<text x="366" y="414" fill="#fcd34d" font-size="12.5" text-anchor="middle">Tap 3-5 cm</text><text x="366" y="430" fill="#fcd34d" font-size="12.5" text-anchor="middle">above base</text>')
    for i, (t, col) in enumerate([("1. Lime", "#e2e8f0"), ("2. Bleach", "#6ee7b7"), ("3. Alum", "#fcd34d")]):
        x = 116 + i * 86
        p.append(f'<text x="{x}" y="74" fill="{col}" font-size="13" font-weight="700" text-anchor="middle">{t}</text>')
        p.append(_arrow(x, 84, x, 166, col))
    for i, (t, a, col) in enumerate([("LIME OR SODIUM ALUMINATE", "Hastens settling of the precipitate", "#e2e8f0"), ("BLEACHING POWDER", "Disinfects", "#34d399"), ("ALUM SOLUTION, LAST", "Coagulant that removes fluoride", "#fbbf24"), ("STIR 10 MINUTES", "Flocculation", "#38bdf8"), ("SETTLE 1 HOUR", "Sedimentation", "#a78bfa"), ("TAP OR DECANT", "Do not disturb the sediment", "#f472b6")]):
        y = 56 + i * 64
        p.append(_box(440, y, 360, 50, col, [(t, "#f8fafc", True), (a, "#e2e8f0", False)], 13))
        if i < 5:
            p.append(_arrow(620, y + 50, 620, y + 63))
    p.append('<text x="410" y="470" fill="#94a3b8" font-size="13" text-anchor="middle">Target: below 1 mg/L (TOP p270). Modifications: PAC, PAHS, two bucket technique (TPD p344)</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch29_horizon():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="METHODS ON THE HORIZON AND CARIES VACCINE (TOP p274-278)")]
    for i, (t, col, l) in enumerate([("COMBAT THE ORGANISM", "#f43f5e", ["GTF inhibitors", "Mango leaf, neem, tea", "Controlled release devices", "Replacement therapy", "Vaccine"]), ("STRENGTHEN THE TOOTH", "#38bdf8", ["Polymeric coating", "Two-step fluoride uptake", "ACP gum with fluoride paste", "CO2 laser", "Self assembling peptides"]), ("MODIFY THE DIET", "#34d399", ["Lactitol sweets", "Xylitol gum", "Urea gum: highest pH", "Fluoride gum: second", ""])]):
        x = 20 + i * 265
        p.append(_panel(x, 48, 250, 184, t, col))
        p.append(_lines(x + 125, 100, l, 13, 27, anchor="middle"))
    p.append(_panel(20, 248, 382, 206, "ACTIVE: PATIENT MAKES THE ANTIBODY", "#fbbf24"))
    p.append(_lines(211, 298, ["Oral: secretory IgA, safer", "Systemic: IgG by crevicular fluid", "Gingivo-salivary: localized", "Synthetic peptide from GTF", "Cholera toxin subunit, Salmonella", "Liposomes: efficacy doubled in rats"], 13, 25, anchor="middle"))
    p.append(_panel(418, 248, 382, 206, "PASSIVE: ANTIBODY SUPPLIED, TEMPORARY", "#a78bfa"))
    p.append(_lines(609, 298, ["Monoclonal to antigen I/II", "Bovine milk and whey: IgG", "Egg yolk: Hamada 1990", "Transgenic plants: cheap, large scale", "Must be applied repeatedly"], 13, 25, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch24_energy():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="ENERGY NEED OF THE BODY (TPD p262; TOP p234)")]
    p.append(_panel(20, 48, 390, 384, "THREE COMPONENTS", "#38bdf8"))
    for y, h, col, a, b in [(88, 70, "#fbbf24", "Specific dynamic action", "digesting and absorbing food"), (164, 96, "#34d399", "Physical activity", "maintenance, light, moderate, strenuous"), (266, 150, "#38bdf8", "Basal metabolism", "men 1600-1800, women 1200-1450 kcal")]:
        p.append(f'<rect x="40" y="{y}" width="350" height="{h}" rx="6" fill="{col}" opacity="0.9"/>')
        p.append(f'<text x="215" y="{y + h / 2 - 3}" fill="#0b1329" font-size="15" font-weight="700" text-anchor="middle">{a}</text><text x="215" y="{y + h / 2 + 17}" fill="#0b1329" font-size="12.5" text-anchor="middle">{b}</text>')
    p.append(_panel(426, 48, 374, 150, "SPECIFIC DYNAMIC ACTION, PERCENT", "#fbbf24"))
    for i, (n, v) in enumerate([("Fat", 2), ("Carbohydrate", 6), ("Protein", 12)]):
        y = 88 + i * 34
        p.append(f'<text x="442" y="{y + 16}" fill="#e2e8f0" font-size="13">{n}</text><rect x="548" y="{y}" width="{v * 16}" height="22" rx="4" fill="#fbbf24"/><text x="{556 + v * 16}" y="{y + 16}" fill="#f8fafc" font-size="13" font-weight="700">{v}</text>')
    p.append(_panel(426, 212, 374, 220, "DAILY CALORIES (PROTEIN) BY AGE", "#f472b6"))
    for i, (n, v, t) in enumerate([("Toddler", 1500, "1200-1500 (18-20 g)"), ("Preschool", 1500, "1500 (22 g)"), ("School", 1800, "1800 (33 g)"), ("Adolescent", 2500, "2500 (50 g)"), ("Adult", 2800, "2800 (55 g)")]):
        y = 250 + i * 35
        w = v / 21
        p.append(f'<text x="442" y="{y + 16}" fill="#e2e8f0" font-size="13">{n}</text><rect x="520" y="{y}" width="{w:.0f}" height="22" rx="4" fill="#f472b6"/><text x="{526 + w:.0f}" y="{y + 16}" fill="#f8fafc" font-size="12">{t}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch24_vitamins():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="VITAMIN DEFICIENCY AND THE MOUTH (TPD p263)")]
    p.append('<rect x="250" y="330" width="320" height="126" fill="#64748b"/>')
    p.append('<path d="M300 250 C300 330 330 420 366 420 C384 420 382 340 410 340 C438 340 436 420 454 420 C490 420 520 330 520 250 Z" fill="#fde68a"/>')
    p.append('<path d="M296 250 C282 170 300 96 350 104 C380 108 390 124 410 124 C430 124 440 108 470 104 C520 96 538 170 524 250 Z" fill="#f8fafc"/>')
    p.append('<path d="M322 250 C312 190 326 134 356 138 C384 142 392 156 410 156 C428 156 436 142 464 138 C494 134 508 190 498 250 Z" fill="#fde68a"/>')
    p.append('<path d="M348 250 C344 206 354 180 372 184 L410 198 L448 184 C466 180 476 206 472 250 C466 290 460 320 452 344 C440 320 426 306 410 306 C394 306 380 320 368 344 C360 320 354 290 348 250 Z" fill="#fb7185"/>')
    p.append('<path d="M250 246 C276 238 290 246 304 268 L316 330 L250 330 Z" fill="#f43f5e"/><path d="M570 246 C544 238 530 246 516 268 L504 330 L570 330 Z" fill="#f43f5e"/>')
    p.append(_panel(20, 56, 216, 100, "VITAMIN A", "#fbbf24"))
    p.append(_lines(128, 100, ["Enamel disturbed or", "arrested; irregular dentin;", "caries risk up"], 12.5, 18, anchor="middle"))
    p.append(_arrow(236, 120, 300, 150, "#fbbf24"))
    p.append(_panel(20, 176, 216, 100, "VITAMIN C", "#34d399"))
    p.append(_lines(128, 220, ["Scurvy: red, swollen,", "friable gingiva;", "inadequate dentin"], 12.5, 18, anchor="middle"))
    p.append(_arrow(236, 240, 270, 262, "#34d399"))
    p.append(_panel(20, 296, 216, 100, "VITAMIN D", "#38bdf8"))
    p.append(_lines(128, 340, ["Teeth and alveolar bone", "poorly mineralized;", "enamel hypoplasia"], 12.5, 18, anchor="middle"))
    p.append(_arrow(236, 360, 272, 380, "#38bdf8"))
    p.append(_panel(20, 412, 216, 56, "VITAMIN K", "#f472b6"))
    p.append('<text x="128" y="456" fill="#e2e8f0" font-size="12.5" text-anchor="middle">Bleeding, candidiasis</text>')
    p.append(_panel(586, 56, 214, 412, "TONGUE SIGNS", "#a78bfa"))
    for i, (col, a, b, c) in enumerate([("#c026d3", "B2 riboflavin", "Magenta, sore;", "filiform atrophy"), ("#fca5a5", "Niacin", "Tip red, swollen;", "dorsum dry, smooth"), ("#b91c1c", "B12", "Beefy red,", "smooth and glossy")]):
        y = 92 + i * 124
        p.append(f'<path d="M604 {y + 6} H664 V{y + 62} C664 {y + 104} 604 {y + 104} 604 {y + 62} Z" fill="{col}"/>')
        if i == 1:
            p.append(f'<path d="M604 {y + 62} C604 {y + 104} 664 {y + 104} 664 {y + 62} Z" fill="#dc2626"/>')
        if i == 0:
            p.append("".join(f'<circle cx="{614 + (k % 3) * 20}" cy="{y + 22 + (k // 3) * 20}" r="3.5" fill="#fbcfe8"/>' for k in range(9)))
        p.append(f'<text x="674" y="{y + 28}" fill="#ddd6fe" font-size="13.5" font-weight="700">{a}</text><text x="674" y="{y + 50}" fill="#e2e8f0" font-size="12">{b}</text><text x="674" y="{y + 68}" fill="#e2e8f0" font-size="12">{c}</text>')
    p.append('<text x="410" y="86" fill="#cbd5e1" font-size="12.5" text-anchor="middle">Enamel, dentin, pulp, gingiva, bone</text></svg>')
    return "".join(p)


def _svg_ch24_groups():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="FOOD GUIDE FOR CHILDREN AND THE FIVE FOOD GROUPS")]
    p.append(_panel(20, 48, 400, 424, "CHILD'S FOOD GUIDE, SERVINGS (TOP p239)", "#34d399"))
    p.append(_box(150, 92, 140, 62, "#f43f5e", [("Fats, oils, sweets", "#fecdd3", True), ("Use minimally", "#e2e8f0", False)], 13))
    p.append(_box(92, 160, 126, 82, "#38bdf8", [("Milk, cheese,", "#bae6fd", True), ("shrikhand", "#bae6fd", True), ("1 1/2 to 2", "#e2e8f0", False)], 13))
    p.append(_box(222, 160, 126, 82, "#f472b6", [("Meat, fish,", "#fbcfe8", True), ("poultry, egg", "#fbcfe8", True), ("1 to 2", "#e2e8f0", False)], 13))
    p.append(_box(62, 248, 156, 82, "#34d399", [("Vegetables", "#a7f3d0", True), ("1 to 5", "#e2e8f0", False)], 14))
    p.append(_box(222, 248, 156, 82, "#a3e635", [("Fruits", "#d9f99d", True), ("1 to 2", "#e2e8f0", False)], 14))
    p.append(_box(34, 336, 372, 88, "#fbbf24", [("Cereal, wheat, pulses, rice, rava", "#fde68a", True), ("4 to 6", "#e2e8f0", False)], 15))
    p.append('<text x="220" y="454" fill="#cbd5e1" font-size="12.5" text-anchor="middle">Foundation foods give 75-100% of the RDA (TOP p232)</text>')
    p.append(_panel(436, 48, 364, 424, "USDA FIVE GROUPS (TPD p264-267)", "#fbbf24"))
    for i, (n, sv, nu, col) in enumerate([("Vegetable-fruit", "4", "Vitamins A and C, fiber", "#34d399"), ("Bread-cereal", "4", "B vitamins, iron; cheapest", "#fbbf24"), ("Milk-cheese", "3-4", "2/3 calcium, 1/2 riboflavin", "#38bdf8"), ("Meat, fish, beans", "2+", "Protein, iron, B12", "#f472b6"), ("Fats, sweets, alcohol", "0", "Mostly calories", "#f43f5e")]):
        y = 88 + i * 76
        p.append(f'<rect x="450" y="{y}" width="336" height="66" rx="8" fill="#13223e" stroke="{col}" stroke-width="1.6"/><circle cx="486" cy="{y + 33}" r="23" fill="{col}"/><text x="486" y="{y + 38}" fill="#0b1329" font-size="15" font-weight="700" text-anchor="middle">{sv}</text>')
        p.append(f'<text x="522" y="{y + 28}" fill="#f8fafc" font-size="14.5" font-weight="700">{n}</text><text x="522" y="{y + 49}" fill="#cbd5e1" font-size="13">{nu}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch24_pyramid():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="FROM PYRAMID TO PLATE (TPD p267-273)")]
    p.append(_panel(20, 48, 440, 326, "FOOD GUIDE PYRAMID, 1992: SERVINGS", "#fbbf24"))
    p.append('<path d="M240 82 L278 146 H202 Z" fill="#f43f5e"/><path d="M200 150 H238 V214 H162 Z" fill="#38bdf8"/><path d="M242 150 H280 L318 214 H242 Z" fill="#f472b6"/><path d="M160 218 H238 V284 H121 Z" fill="#34d399"/><path d="M242 218 H320 L359 284 H242 Z" fill="#a3e635"/><path d="M119 288 H361 L402 358 H78 Z" fill="#fbbf24"/>')
    for x, y, t in [(208, 180, "Milk"), (272, 180, "Meat"), (190, 250, "Vegetable"), (290, 250, "Fruit"), (240, 318, "Bread, cereal, rice, pasta")]:
        p.append(f'<text x="{x}" y="{y}" fill="#0b1329" font-size="13" font-weight="700" text-anchor="middle">{t}</text>')
    for x, y, t in [(208, 200, "2-3"), (272, 200, "2-3"), (190, 271, "3-5"), (290, 271, "2-4"), (240, 342, "6-11")]:
        p.append(f'<text x="{x}" y="{y}" fill="#0b1329" font-size="14" font-weight="700" text-anchor="middle">{t}</text>')
    p.append('<text x="290" y="106" fill="#fecdd3" font-size="13" font-weight="700">Fats, oils, sweets</text><text x="290" y="124" fill="#e2e8f0" font-size="12.5">use sparingly</text>')
    p.append(_panel(476, 48, 324, 326, "MY PLATE, 2011", "#34d399"))
    p.append('<circle cx="610" cy="234" r="118" fill="#e2e8f0"/>')
    p.append('<path d="M606 230 V122 A112 112 0 0 0 516 176 L516 176 A112 112 0 0 0 502 209 Z" fill="#f43f5e"/>')
    p.append('<path d="M606 236 L501 215 A108 108 0 0 0 606 342 Z" fill="#34d399"/>')
    p.append('<path d="M614 236 V122 A112 112 0 0 1 720 258 Z" fill="#fbbf24"/>')
    p.append('<path d="M614 242 L718 264 A108 108 0 0 1 614 342 Z" fill="#a78bfa"/>')
    for x, y, a, b in [(566, 172, "Fruits", "20%"), (558, 270, "Vegetables", "30%"), (660, 190, "Grains", "30%"), (656, 294, "Protein", "20%")]:
        p.append(f'<text x="{x}" y="{y}" fill="#0b1329" font-size="13.5" font-weight="700" text-anchor="middle">{a}</text><text x="{x}" y="{y + 18}" fill="#0b1329" font-size="13.5" font-weight="700" text-anchor="middle">{b}</text>')
    p.append('<circle cx="754" cy="124" r="36" fill="#38bdf8"/><text x="754" y="129" fill="#0b1329" font-size="13.5" font-weight="700" text-anchor="middle">Dairy</text>')
    p.append('<path d="M50 420 H770" stroke="#94a3b8" stroke-width="3"/>')
    for i, (y, t) in enumerate([("1894", "Atwater"), ("1943", "Basic seven"), ("1957", "Basic four"), ("1974", "Sweden"), ("1979", "Five groups"), ("1992", "Pyramid"), ("2005", "My Pyramid"), ("2011", "My Plate")]):
        x = 62 + i * 99
        p.append(f'<circle cx="{x}" cy="420" r="8" fill="#fb7185"/><text x="{x}" y="402" fill="#fda4af" font-size="14" font-weight="700" text-anchor="middle">{y}</text><text x="{x}" y="446" fill="#e2e8f0" font-size="12.5" text-anchor="middle">{t}</text>')
    p.append('<text x="410" y="480" fill="#fbbf24" font-size="13" text-anchor="middle">Goals: fat 40 to 30%, complex carbohydrate 28 to 48%, cholesterol 300 mg, salt 5 g a day</text></svg>')
    return "".join(p)


def _svg_ch24_drinks():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="DRINKS AND SUGAR BY AGE (AAPD GUIDELINE, DIET p1-3)")]
    ages = [("0-6 mo", 0), ("6-12 mo", 1), ("1-3 yr", 2), ("4-6 yr", 3), ("7-18 yr", 4)]
    for n, i in ages:
        x = 160 + i * 128
        p.append(f'<rect x="{x}" y="50" width="122" height="30" rx="6" fill="#be123c"/><text x="{x + 61}" y="70" fill="#ffffff" font-size="14" font-weight="700" text-anchor="middle">{n}</text>')
    rows = [("Milk", [(0, 2, "Breast milk or formula", "#38bdf8"), (2, 3, "Plain milk (stated for under 5)", "#38bdf8")]),
            ("Water", [(1, 4, "Plain, fluoridated: preferred drink", "#34d399")]),
            ("Fruit juice", [(0, 2, "None", "#f43f5e"), (2, 1, "4 oz", "#fbbf24"), (3, 1, "4-6 oz", "#fbbf24"), (4, 1, "8 oz", "#fbbf24")])]
    for r, (n, bars) in enumerate(rows):
        y = 94 + r * 50
        p.append(f'<text x="28" y="{y + 25}" fill="#fda4af" font-size="14.5" font-weight="700">{n}</text>')
        for a, w, t, col in bars:
            p.append(f'<rect x="{160 + a * 128}" y="{y}" width="{w * 128 - 6}" height="40" rx="6" fill="{col}"/><text x="{160 + a * 128 + (w * 128 - 6) / 2}" y="{y + 25}" fill="#0b1329" font-size="13.5" font-weight="700" text-anchor="middle">{t}</text>')
    p.append('<text x="28" y="269" fill="#fda4af" font-size="14.5" font-weight="700">Added sugar</text>')
    p.append('<rect x="160" y="244" width="314" height="40" rx="6" fill="#f43f5e"/><text x="317" y="269" fill="#0b1329" font-size="13.5" font-weight="700" text-anchor="middle">None under 2 years</text>')
    p.append('<rect x="480" y="244" width="314" height="40" rx="6" fill="#fbbf24"/><text x="637" y="269" fill="#0b1329" font-size="13.5" font-weight="700" text-anchor="middle">Under 25 g a day</text>')
    p.append(_panel(20, 304, 780, 128, "TEASPOONS OF SUGAR", "#f472b6"))
    for i, (n, v, col) in enumerate([("Whole day limit", 6, "#34d399"), ("One 12 oz can of soda", 10, "#f43f5e")]):
        y = 344 + i * 42
        p.append(f'<text x="40" y="{y + 19}" fill="#e2e8f0" font-size="13.5">{n}</text>')
        for k in range(v):
            p.append(f'<rect x="{210 + k * 50}" y="{y}" width="42" height="28" rx="5" fill="{col}"/>')
        p.append(f'<text x="{218 + v * 50}" y="{y + 20}" fill="#f8fafc" font-size="15" font-weight="700">about {v}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch25_ladder():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="LADDER OF CARIOGENICITY AND RULES OF DIET (TOP p232; TPD p274)")]
    st = [("LIQUID, AT MEALS", "least of the four", "#34d399"), ("LIQUID, BETWEEN MEALS", "sweet drinks, frequent", "#fbbf24"), ("STICKY, AT MEALS", "retained on teeth", "#fb923c"), ("STICKY, BETWEEN MEALS", "most cariogenic", "#f43f5e")]
    for i, (a, b, col) in enumerate(st):
        x, y = 24 + i * 100, 322 - i * 76
        p.append(f'<rect x="{x}" y="{y}" width="196" height="66" rx="8" fill="{col}"/><text x="{x + 98}" y="{y + 29}" fill="#0b1329" font-size="13" font-weight="700" text-anchor="middle">{a}</text><text x="{x + 98}" y="{y + 49}" fill="#0b1329" font-size="12.5" text-anchor="middle">{b}</text>')
    p.append(_arrow(60, 300, 226, 84, "#f43f5e"))
    p.append('<text x="30" y="72" fill="#fda4af" font-size="13" font-weight="700">Cariogenicity rises</text>')
    p.append(_lines(278, 354, ["Depends on: retention, acid formation,", "enamel dissolution, buffering"], 12.5, 19))
    p.append(_panel(536, 48, 264, 214, "FOUR RULES (TPD p274)", "#38bdf8"))
    p.append(_lines(552, 102, ["1. Adequate: all food groups", "2. Change as little as possible", "3. Essential nutrients met", "4. Respect likes, dislikes, habits"], 13.5, 38))
    p.append(_panel(536, 276, 264, 156, "INTELLIGENT SUGAR (TOP p238)", "#a78bfa"))
    p.append(_lines(552, 328, ["Sugared food only at mealtime", "Follow with oral hygiene", "Accept a compromise"], 13.5, 34))
    p.append('<text x="270" y="424" fill="#fbbf24" font-size="13" text-anchor="middle">Form and frequency matter more than amount (TPD p278)</text></svg>')
    return "".join(p)


def _svg_ch25_day():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="ONE DAY OF SUGAR AND THE DIET SCORE (TOP p237; TPD p275)")]
    p.append(_panel(20, 48, 780, 190, "SAMPLE DAY: 9 EXPOSURES, 20 MINUTES OF ACID EACH", "#f43f5e"))
    p.append('<path d="M50 180 H772" stroke="#94a3b8" stroke-width="3"/>')
    ev = [("7.30 am", ["Milk, sugar"], 1), ("10.30 am", ["Cookies", "Coke"], 2), ("12.30 pm", ["Doughnut"], 1), ("1.30 pm", ["Pastry", "Cup cake"], 2), ("6.00 pm", ["Candy bar"], 1), ("7.30 pm", ["No sugar"], 0), ("9.00 pm", ["Caramel", "Choc. milk"], 2)]
    for i, (t, l, n) in enumerate(ev):
        x = 84 + i * 108
        for k in range(n):
            p.append(f'<rect x="{x - 20}" y="{154 - k * 26}" width="40" height="22" rx="4" fill="#f43f5e"/><text x="{x}" y="{170 - k * 26}" fill="#ffffff" font-size="12" font-weight="700" text-anchor="middle">20</text>')
        p.append(f'<circle cx="{x}" cy="180" r="5" fill="#fda4af"/><text x="{x}" y="202" fill="#fcd34d" font-size="13" font-weight="700" text-anchor="middle">{t}</text>')
        p.append(f'<text x="{x}" y="{120 if n == 2 else (146 if n == 1 else 168)}" fill="#e2e8f0" font-size="11.5" text-anchor="middle">{", ".join(l)}</text>')
    p.append('<text x="410" y="228" fill="#fecdd3" font-size="13.5" font-weight="700" text-anchor="middle">9 x 20 = 180 minutes of acid in one day</text>')
    p.append(_box(20, 254, 780, 44, "#38bdf8", [("DIET SCORE = [ FOOD SCORE (max 96) + NUTRIENT SCORE ] - SWEET SCORE", "#bae6fd", True)], 15))
    p.append(_panel(20, 312, 380, 152, "SWEET SCORE MULTIPLIERS", "#fbbf24"))
    for i, (n, v, e) in enumerate([("Liquid", 5, "soft drink, ice cream"), ("Solid, sticky", 10, "cake, caramel"), ("Slowly dissolving", 15, "hard candy, mints")]):
        y = 350 + i * 36
        p.append(f'<text x="34" y="{y + 17}" fill="#e2e8f0" font-size="13">{n}</text><rect x="150" y="{y}" width="{v * 7}" height="24" rx="4" fill="#fbbf24"/><text x="{150 + v * 3.5}" y="{y + 17}" fill="#0b1329" font-size="13" font-weight="700" text-anchor="middle">{v}</text><text x="{160 + v * 7}" y="{y + 17}" fill="#cbd5e1" font-size="12">{e}</text>')
    p.append(_panel(416, 312, 384, 152, "WHAT THE SCORE MEANS", "#34d399"))
    for i, (s, r, a, col) in enumerate([("72-96", "Excellent", "none needed", "#34d399"), ("64-72", "Adequate", "educate", "#a3e635"), ("56-64", "Barely adequate", "counsel", "#fbbf24"), ("56 or less", "Not adequate", "modify diet", "#f43f5e")]):
        y = 344 + i * 28
        p.append(f'<rect x="430" y="{y}" width="92" height="23" rx="4" fill="{col}"/><text x="476" y="{y + 16}" fill="#0b1329" font-size="13" font-weight="700" text-anchor="middle">{s}</text><text x="536" y="{y + 16}" fill="#f8fafc" font-size="13">{r}</text><text x="786" y="{y + 16}" fill="#cbd5e1" font-size="13" text-anchor="end">{a}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch25_visit():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="DIET COUNSELING VISIT AND STAGES OF CHANGE (TPD p278-279)")]
    st = [("1. DIARY", "Pursue for", "completion"), ("2. ROUTINE", "What and why", "the child eats"), ("3. CAUSE", "Sugar, bacteria,", "acid"), ("4. SUGAR", "Circle every", "exposure"), ("5. SWEETS", "Form and", "frequency"), ("6. ADEQUACY", "Dental Health", "Diet Score"), ("7. PRESCRIBE", "Patient writes", "diet and menu"), ("8. FOLLOW-UP", "2 weeks, new", "5-day diary")]
    for i, (t, a, b) in enumerate(st):
        r, c = divmod(i, 4)
        x = 34 + (c if r == 0 else 3 - c) * 192
        y = 54 + r * 108
        p.append(_box(x, y, 172, 82, "#f43f5e" if i == 7 else "#38bdf8", [(t, "#bae6fd", True), (a, "#e2e8f0", False), (b, "#e2e8f0", False)], 13.5))
        if c < 3:
            p.append(_arrow(x + 172, y + 41, x + 191, y + 41) if r == 0 else _arrow(x, y + 41, x - 19, y + 41))
    p.append(_arrow(696, 136, 696, 161))
    p.append(_arrow(120, 161, 120, 137, "#f43f5e"))
    p.append('<text x="410" y="266" fill="#fbbf24" font-size="13.5" font-weight="700" text-anchor="middle">No dentistry on the counseling day. Nondirective approach: the patient decides.</text>')
    sg = [("AWARENESS", "problem seen"), ("INTEREST", "maybe I should"), ("INVOLVEMENT", "I will"), ("ACTION", "trial"), ("HABIT", "six months")]
    for i, (a, b) in enumerate(sg):
        x, y = 30 + i * 154, 402 - i * 30
        p.append(f'<rect x="{x}" y="{y}" width="146" height="{470 - y}" rx="6" fill="#13223e" stroke="#34d399" stroke-width="1.8"/><text x="{x + 73}" y="{y + 26}" fill="#6ee7b7" font-size="13.5" font-weight="700" text-anchor="middle">{a}</text><text x="{x + 73}" y="{y + 47}" fill="#e2e8f0" font-size="13" text-anchor="middle">{b}</text>')
    p.append('<text x="40" y="312" fill="#a7f3d0" font-size="13.5" font-weight="700">Five stages of changing a habit</text></svg>')
    return "".join(p)


def _svg_ch27_plaque():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="PLAQUE BY SITE AND METHODS OF CONTROL (TPD p296-297)")]
    p.append(_panel(20, 48, 400, 374, "WHERE PLAQUE SITS", "#f43f5e"))
    p.append('<rect x="36" y="250" width="150" height="150" fill="#fb7185"/><path d="M186 400 V250 C186 226 164 214 150 236 L128 250 Z" fill="#fb7185"/><rect x="36" y="318" width="136" height="82" fill="#94a3b8"/>')
    p.append('<path d="M200 90 C260 84 300 100 300 150 V232 H196 C186 190 184 120 200 90 Z" fill="#f8fafc"/><path d="M196 232 H300 V400 H208 C200 340 198 280 196 232 Z" fill="#fde68a"/>')
    p.append('<path d="M190 130 C184 160 185 180 189 206" stroke="#34d399" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M190 214 L193 232" stroke="#fbbf24" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M197 246 L201 300" stroke="#a78bfa" stroke-width="7" fill="none" stroke-linecap="round"/>')
    for x, y, a, b, col, tx, ty in [(312, 130, "Supragingival", "calculus", "#34d399", 190, 160), (312, 206, "Marginal", "gingivitis", "#fbbf24", 192, 222), (312, 282, "Subgingival", "calculus, tissue loss", "#a78bfa", 199, 276)]:
        p.append(f'<path d="M{x - 4} {y} L{tx} {ty}" stroke="{col}" stroke-width="1.8" stroke-dasharray="5 3"/><text x="{x}" y="{y}" fill="{col}" font-size="13.5" font-weight="700">{a}</text><text x="{x}" y="{y + 18}" fill="#e2e8f0" font-size="12">{b}</text>')
    p.append(_panel(436, 48, 176, 200, "MECHANICAL", "#38bdf8"))
    p.append(_lines(524, 100, ["Dentifrice", "Toothbrush", "Dental floss", "Oral irrigation", "Interdental aids"], 13.5, 29, anchor="middle"))
    p.append(_panel(624, 48, 176, 200, "CHEMICAL", "#a78bfa"))
    p.append(_lines(712, 100, ["Mouthwash", "Chlorhexidine", "Other compounds"], 13.5, 29, anchor="middle"))
    p.append(_panel(436, 264, 364, 158, "TWO-TONE SOLUTION (BLOCK 1975)", "#fbbf24"))
    p.append('<rect x="456" y="306" width="150" height="46" rx="8" fill="#2563eb"/><text x="531" y="334" fill="#ffffff" font-size="14" font-weight="700" text-anchor="middle">OLD, THICK: blue</text><rect x="630" y="306" width="150" height="46" rx="8" fill="#be123c"/><text x="705" y="334" fill="#ffffff" font-size="14" font-weight="700" text-anchor="middle">NEW, THIN: red</text>')
    p.append('<text x="618" y="380" fill="#e2e8f0" font-size="13" text-anchor="middle">FD and C green no. 3 with red no. 3</text><text x="618" y="404" fill="#cbd5e1" font-size="12.5" text-anchor="middle">Easlick: Bismark brown. Skinner: iodine.</text></svg>')
    return "".join(p)


def _svg_ch27_tube():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="INSIDE THE TOOTHPASTE TUBE (TPD p298, p314-315)")]
    d = [("Abrasive", "20-40%", "calcium carbonate", "cleans, polishes", "#f43f5e", 170), ("Humectant", "20-40%", "glycerin, sorbitol", "keeps moist", "#38bdf8", 170), ("Water", "20-40%", "transport", "medium", "#60a5fa", 150), ("Flavor", "1-15%", "peppermint", "masks taste", "#34d399", 116)]
    x = 24
    for n, pc, e, u, col, w in d:
        p.append(f'<rect x="{x}" y="60" width="{w}" height="120" fill="{col}"/><text x="{x + w / 2}" y="92" fill="#0b1329" font-size="15" font-weight="700" text-anchor="middle">{n}</text><text x="{x + w / 2}" y="114" fill="#0b1329" font-size="14" font-weight="700" text-anchor="middle">{pc}</text><text x="{x + w / 2}" y="138" fill="#0b1329" font-size="12.5" text-anchor="middle">{e}</text><text x="{x + w / 2}" y="158" fill="#0b1329" font-size="12.5" text-anchor="middle">{u}</text>')
        x += w + 2
    p.append(f'<path d="M{x} 60 L{x + 58} 94 V146 L{x} 180 Z" fill="#fbbf24"/><rect x="{x + 60}" y="90" width="60" height="60" rx="6" fill="#e2e8f0"/><text x="{x + 90}" y="125" fill="#0b1329" font-size="13" font-weight="700" text-anchor="middle">CAP</text>')
    sm = [("Detergent 1.2%", "sodium lauryl sulphate"), ("Binder 1-2%", "alginates, silica"), ("Sweetener 2-3%", "sorbitol, glycerin"), ("Fluoride 1-2%", "therapeutic agent"), ("Color 2-3%", "attractiveness")]
    p.append('<text x="410" y="206" fill="#fbbf24" font-size="13" font-weight="700" text-anchor="middle">Small parts (yellow shoulder); preservatives also present</text>')
    for i, (a, b) in enumerate(sm):
        p.append(_box(20 + i * 157, 218, 149, 58, "#fbbf24", [(a, "#fde68a", True), (b, "#e2e8f0", False)], 12.5))
    for i, (a, b, c, col, r) in enumerate([("INFANT", "No paste", "cloth or gauze", "#f43f5e", 0), ("PRESCHOOL", "Pea-sized", "parent dispenses", "#fbbf24", 11), ("SCHOOL AGE", "Fluoride paste", "at each brushing", "#34d399", 18)]):
        x = 20 + i * 263
        p.append(_panel(x, 296, 254, 116, a, col))
        p.append(f'<rect x="{x + 18}" y="362" width="66" height="14" rx="3" fill="#cbd5e1"/><rect x="{x + 22}" y="348" width="40" height="14" fill="#64748b"/>')
        if r:
            p.append(f'<ellipse cx="{x + 42}" cy="{346 - r / 3}" rx="{r}" ry="{r / 2}" fill="#6ee7b7"/>')
        p.append(f'<text x="{x + 170}" y="354" fill="#f8fafc" font-size="14.5" font-weight="700" text-anchor="middle">{b}</text><text x="{x + 170}" y="378" fill="#cbd5e1" font-size="13" text-anchor="middle">{c}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch27_brush():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="TOOTHBRUSH: PARTS, ADA VALUES, SIZE AND HISTORY (TPD p299-301)")]
    p.append('<rect x="40" y="112" width="190" height="24" rx="10" fill="#38bdf8"/><path d="M228 116 C270 116 290 122 330 122 V132 C290 132 270 134 228 134 Z" fill="#60a5fa"/><path d="M328 114 H740 C764 114 764 142 740 142 H328 Z" fill="#a78bfa"/>')
    for i in range(10):
        p.append(f'<rect x="{50 + i * 17}" y="70" width="11" height="42" rx="2" fill="#f8fafc"/>')
    for x, w, t in [(40, 188, "HEAD: tufts of bristles"), (232, 94, "SHANK"), (332, 424, "HANDLE")]:
        p.append(f'<path d="M{x} 152 V160 H{x + w} V152" stroke="#fcd34d" stroke-width="2" fill="none"/><text x="{x + w / 2}" y="180" fill="#fcd34d" font-size="13.5" font-weight="700" text-anchor="middle">{t}</text>')
    p.append(_panel(20, 200, 380, 168, "ADA SPECIFICATIONS", "#38bdf8"))
    for i, (a, b) in enumerate([("Length", "1-1.25 inch"), ("Width", "5/16-3/8 inch"), ("Rows; tufts per row", "2-4; 5-12"), ("Bristles per tuft", "80-85"), ("Soft; hard bristle", "0.007; 0.014 inch")]):
        p.append(f'<text x="38" y="{250 + i * 25}" fill="#cbd5e1" font-size="13.5">{a}</text><text x="384" y="{250 + i * 25}" fill="#f8fafc" font-size="13.5" font-weight="700" text-anchor="end">{b}</text>')
    p.append(_panel(416, 200, 384, 168, "HEAD SIZE BY AGE", "#34d399"))
    for i, (a, mm) in enumerate([("0-2 yr", 15), ("2-6 yr", 19), ("6-12 yr", 22), ("Over 12", 25)]):
        x = 466 + i * 94
        p.append(f'<circle cx="{x}" cy="282" r="{mm * 1.6:.0f}" fill="#34d399"/><text x="{x}" y="287" fill="#0b1329" font-size="13.5" font-weight="700" text-anchor="middle">{mm} mm</text><text x="{x}" y="350" fill="#e2e8f0" font-size="13" text-anchor="middle">{a}</text>')
    p.append('<path d="M50 418 H770" stroke="#94a3b8" stroke-width="3"/>')
    for i, (y, t) in enumerate([("1780", "Addis"), ("1857", "Wadsworth patent"), ("1938", "DuPont nylon"), ("1954", "Woog electric"), ("1980", "Reach"), ("1987", "Interplak")]):
        x = 80 + i * 132
        p.append(f'<circle cx="{x}" cy="418" r="8" fill="#fb7185"/><text x="{x}" y="402" fill="#fda4af" font-size="14" font-weight="700" text-anchor="middle">{y}</text><text x="{x}" y="446" fill="#e2e8f0" font-size="13" text-anchor="middle">{t}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch27_techniques():
    p = [_SVG_OPEN.format(w=820, h=600), _TITLE.format(x=410, t="TOOTHBRUSHING TECHNIQUES AND JENKINS CONCEPT (TPD p302, p306)")]
    d = [("SCRUB", "Horizontal; back and forth", "Small children", 0, "h", "#34d399"), ("BASS", "45 degrees into sulcus", "Older children", 45, "v", "#34d399"), ("CHARTERS", "45 degrees coronal; circles", "Hard; interproximal", -45, "c", "#38bdf8"), ("FONES", "Perpendicular; teeth closed", "Rotary; may traumatize", 0, "c", "#fbbf24"), ("ROLL", "Apical, then roll over tooth", "Sulcus not cleaned", 70, "r", "#fbbf24"), ("STILLMAN'S", "Oblique, ends stationary", "Best stimulation", 60, "v", "#38bdf8")]
    for i, (n, a, b, ang, mo, col) in enumerate(d):
        x, y = 20 + (i % 3) * 263, 48 + (i // 3) * 190
        p.append(_panel(x, y, 254, 180, n, col))
        cx, cy = x + 98, y + 96
        p.append(f'<path d="M{cx - 60} {y + 36} C{cx - 20} {y + 32} {cx} {y + 46} {cx} {y + 70} V{y + 98} H{cx - 60} Z" fill="#f8fafc"/><path d="M{cx - 60} {y + 98} H{cx} V{y + 134} H{cx - 60} Z" fill="#fde68a"/><path d="M{cx + 2} {y + 134} V{y + 106} C{cx + 4} {y + 88} {cx + 26} {y + 96} {cx + 30} {y + 134} Z" fill="#fb7185"/>')
        ty = y + (96 if n in ("SCRUB", "BASS", "STILLMAN'S", "ROLL") else (84 if n == "CHARTERS" else 76))
        tx = cx + 4
        p.append(f'<g transform="rotate({-ang if ang else 0} {tx} {ty})">' + "".join(f'<line x1="{tx}" y1="{ty - 9 + k * 4.5}" x2="{tx + 40}" y2="{ty - 9 + k * 4.5}" stroke="#38bdf8" stroke-width="2.4"/>' for k in range(5)) + f'<rect x="{tx + 40}" y="{ty - 14}" width="11" height="28" rx="4" fill="#a78bfa"/></g>')
        ax, ay = x + 206, y + 84
        if mo == "h":
            p.append(_arrow(ax, ay, ax + 34, ay, "#fcd34d") + _arrow(ax, ay, ax - 28, ay, "#fcd34d"))
        elif mo == "v":
            p.append(f'<path d="M{ax - 14} {ay} l6 -9 l7 18 l7 -18 l7 18 l6 -9" stroke="#fcd34d" stroke-width="2.6" fill="none"/>')
        elif mo == "c":
            p.append(f'<circle cx="{ax + 4}" cy="{ay}" r="14" fill="none" stroke="#fcd34d" stroke-width="2.6"/><path d="M{ax + 18} {ay + 7} l-7 -8 h13 Z" fill="#fcd34d"/>')
        else:
            p.append(f'<path d="M{ax - 6} {ay + 22} C{ax + 26} {ay + 14} {ax + 26} {ay - 16} {ax - 2} {ay - 22}" stroke="#fcd34d" stroke-width="2.6" fill="none"/><path d="M{ax - 10} {ay - 24} l11 -6 l-1 13 Z" fill="#fcd34d"/>')
        p.append(f'<text x="{x + 127}" y="{y + 154}" fill="#e2e8f0" font-size="12.5" text-anchor="middle">{a}</text><text x="{x + 127}" y="{y + 172}" fill="{col}" font-size="12.5" font-weight="700" text-anchor="middle">{b}</text>')
    p.append(_panel(20, 430, 780, 156, "JENKINS: BRUSH BEFORE THE MEAL", "#f43f5e"))
    p.append('<path d="M70 466 V566 H470" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M70 530 H470" stroke="#38bdf8" stroke-width="2" stroke-dasharray="6 4"/>')
    p.append('<path d="M70 478 H120 L170 488 L230 480 H470" stroke="#34d399" stroke-width="3" fill="none"/><path d="M70 480 H120 L180 552 H230 L290 530 L450 478" stroke="#f43f5e" stroke-width="3" fill="none"/>')
    p.append('<text x="30" y="484" fill="#cbd5e1" font-size="12">pH 7</text><text x="30" y="556" fill="#cbd5e1" font-size="12">pH 5</text><text x="476" y="534" fill="#7dd3fc" font-size="12.5">enamel dissolves below</text>')
    p.append('<text x="500" y="476" fill="#6ee7b7" font-size="13" font-weight="700">Brushed before sugar: small dip</text><text x="500" y="500" fill="#fda4af" font-size="13" font-weight="700">Brushed after sugar: deep fall</text><text x="476" y="566" fill="#cbd5e1" font-size="12.5">Saliva left in place remineralizes</text></svg>')
    return "".join(p)


def _svg_ch27_floss():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="FLOSSING AND INTERDENTAL AIDS (TPD p306-311)")]
    p.append(_panel(20, 48, 360, 270, "FLOSS IN A C-SHAPE", "#38bdf8"))
    p.append('<path d="M40 250 C60 200 90 214 100 250 C130 210 160 200 196 236 C230 200 270 210 296 250 C310 214 340 206 360 250 V304 H40 Z" fill="#fb7185"/>')
    p.append('<path d="M70 96 C110 84 180 90 192 120 C200 150 186 220 172 262 H104 C80 220 58 130 70 96 Z" fill="#f8fafc"/><path d="M322 96 C282 84 212 90 200 120 C192 150 206 220 222 262 H290 C314 220 334 130 322 96 Z" fill="#f8fafc"/>')
    p.append('<path d="M196 232 L176 262 H218 Z" fill="#fb7185"/>')
    p.append('<path d="M120 246 C150 262 178 252 190 206 C196 178 196 150 196 78" stroke="#fbbf24" stroke-width="4.5" fill="none"/>')
    p.append(_arrow(214, 240, 214, 190, "#34d399"))
    p.append('<text x="200" y="280" fill="#ffffff" font-size="13" font-weight="700" text-anchor="middle">2 to 3 mm below papilla tip</text><text x="200" y="297" fill="#ffffff" font-size="13" text-anchor="middle">slide up and down; never snap</text>')
    p.append(_panel(396, 48, 404, 270, "WHICH AID?", "#34d399"))
    for i, (a, b, col) in enumerate([("Floss", "tight contact, normal papilla", "#fbbf24"), ("Interproximal brush", "wide space, concave surface", "#34d399"), ("End-tufted brush", "gumline, crowns, crowding, braces", "#38bdf8"), ("Wooden tip", "embrasure, facial side only", "#fb923c"), ("Irrigation", "appliances, fixed prostheses", "#a78bfa")]):
        y = 84 + i * 45
        p.append(f'<rect x="410" y="{y}" width="376" height="38" rx="7" fill="#13223e" stroke="{col}" stroke-width="1.6"/><text x="422" y="{y + 24}" fill="{col}" font-size="13.5" font-weight="700">{a}</text><text x="774" y="{y + 24}" fill="#e2e8f0" font-size="12.5" text-anchor="end">{b}</text>')
    p.append(_panel(20, 334, 780, 120, "INTERPROXIMAL BRUSH SIZE AND WIRE IN MM (ISO 16409:2006)", "#f472b6"))
    for i, (n, s, w, col, tc) in enumerate([("Pink", "0", "0.4", "#f472b6", "#0b1329"), ("Orange", "1", "0.45", "#fb923c", "#0b1329"), ("Red", "2", "0.5", "#dc2626", "#ffffff"), ("Blue", "3", "0.6", "#2563eb", "#ffffff"), ("Yellow", "4", "0.7", "#facc15", "#0b1329"), ("Green", "5", "0.8", "#16a34a", "#ffffff"), ("Purple", "6", "1.1", "#7c3aed", "#ffffff"), ("Gray", "7", "1.3", "#94a3b8", "#0b1329"), ("Black", "7", "1.5", "#000000", "#ffffff")]):
        x = 34 + i * 84
        p.append(f'<rect x="{x}" y="368" width="76" height="46" rx="7" fill="{col}" stroke="#cbd5e1"/><text x="{x + 38}" y="397" fill="{tc}" font-size="17" font-weight="700" text-anchor="middle">{s}</text><text x="{x + 38}" y="436" fill="#e2e8f0" font-size="12.5" text-anchor="middle">{n} {w}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch27_chx():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="HOW CHLORHEXIDINE WORKS (TPD p312)")]
    p.append(_panel(20, 48, 470, 300, "ACTION ON THE BACTERIAL CELL", "#38bdf8"))
    p.append('<ellipse cx="290" cy="212" rx="170" ry="104" fill="#13223e" stroke="#34d399" stroke-width="8"/><ellipse cx="290" cy="212" rx="148" ry="84" fill="none" stroke="#fbbf24" stroke-width="4" stroke-dasharray="40 10"/>')
    for x, y in [(290, 112), (400, 136), (454, 212), (400, 292), (290, 316), (180, 292)]:
        p.append(f'<text x="{x}" y="{y + 1}" fill="#ffffff" font-size="20" font-weight="700" text-anchor="middle">-</text>')
    for x, y, tx, ty in [(58, 140, 138, 172), (58, 212, 118, 212), (58, 284, 138, 254)]:
        p.append(f'<circle cx="{x}" cy="{y}" r="17" fill="#f43f5e"/><text x="{x}" y="{y + 7}" fill="#ffffff" font-size="20" font-weight="700" text-anchor="middle">+</text>' + _arrow(x + 19, y, tx, ty, "#fda4af"))
    p.append('<text x="290" y="180" fill="#fcd34d" font-size="13.5" font-weight="700" text-anchor="middle">Inner membrane: binds phospholipids</text><text x="290" y="202" fill="#e2e8f0" font-size="13" text-anchor="middle">becomes more permeable</text>')
    for x in (240, 290, 340):
        p.append(f'<circle cx="{x}" cy="240" r="13" fill="#a78bfa"/><text x="{x}" y="245" fill="#0b1329" font-size="12.5" font-weight="700" text-anchor="middle">K+</text>')
    p.append(_arrow(340, 254, 378, 330, "#a78bfa"))
    p.append('<text x="392" y="336" fill="#c4b5fd" font-size="13" font-weight="700">K+ leaks out</text><text x="36" y="332" fill="#fda4af" font-size="13">Cationic drug</text>')
    p.append(_panel(506, 48, 294, 300, "STOPS PLAQUE IN THREE WAYS", "#34d399"))
    for i, (a, b, c) in enumerate([("1. Pellicle", "blocks acidic groups on", "salivary glycoprotein"), ("2. Adsorption", "binds the bacterial surface", "in sublethal amounts"), ("3. Formation", "precipitates agglutination", "factors, displaces calcium")]):
        y = 104 + i * 82
        p.append(f'<text x="522" y="{y}" fill="#6ee7b7" font-size="14.5" font-weight="700">{a}</text><text x="522" y="{y + 21}" fill="#e2e8f0" font-size="13.5">{b}</text><text x="522" y="{y + 40}" fill="#e2e8f0" font-size="13.5">{c}</text>')
    p.append(_panel(20, 362, 780, 84, "SUBSTANTIVITY AFTER ONE RINSE", "#fbbf24"))
    p.append('<rect x="36" y="398" width="230" height="32" rx="6" fill="#fbbf24"/><text x="151" y="419" fill="#0b1329" font-size="13.5" font-weight="700" text-anchor="middle">Saliva: up to 5 hours</text><rect x="276" y="398" width="508" height="32" rx="6" fill="#34d399"/><text x="530" y="419" fill="#0b1329" font-size="13.5" font-weight="700" text-anchor="middle">Oral surfaces: over 12 hours</text></svg>')
    return "".join(p)


def _svg_ch27_ages():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="HANDING OVER THE BRUSH (TPD p314-315)")]
    p.append('<path d="M20 60 H800 V110 L20 250 Z" fill="#be123c" opacity="0.85"/><path d="M20 254 L800 114 V254 Z" fill="#38bdf8" opacity="0.85"/>')
    p.append('<text x="150" y="132" fill="#ffffff" font-size="17" font-weight="700">PARENT CLEANS</text><text x="560" y="226" fill="#0b1329" font-size="17" font-weight="700">CHILD CLEANS</text>')
    d = [("INFANT", ["Damp cloth, gauze", "once a day", "No paste"], "#f43f5e"), ("TODDLER", ["Soft brush, floss", "Pea-sized paste", "by the parent"], "#fb923c"), ("EARLY SCHOOL", ["Child tries, parent", "finishes at night", "Disclosing agent"], "#fbbf24"), ("PREADOLESCENT", ["Skill by", "10 or 11 years", "Supervise"], "#34d399"), ("ADOLESCENT", ["Skill present", "Motivation", "may be lacking"], "#38bdf8")]
    for i, (a, l, col) in enumerate(d):
        x = 20 + i * 157
        p.append(_panel(x, 266, 152, 104, a, col))
        p.append(_lines(x + 76, 314, l, 13, 20, anchor="middle"))
    p.append(_panel(20, 382, 780, 86, "KNEE TO KNEE FOR THE TODDLER", "#a78bfa"))
    p.append('<circle cx="60" cy="420" r="11" fill="#fda4af"/><path d="M60 431 V458 H100" stroke="#fda4af" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="196" cy="420" r="11" fill="#7dd3fc"/><path d="M196 431 V458 H156" stroke="#7dd3fc" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="92" cy="444" r="8" fill="#fcd34d"/><path d="M102 446 H168" stroke="#fcd34d" stroke-width="9" stroke-linecap="round"/>')
    p.append('<text x="240" y="430" fill="#e2e8f0" font-size="14">Parents face each other; the child lies supine on their knees.</text><text x="240" y="452" fill="#e2e8f0" font-size="14">One parent brushes, the other stabilizes.</text></svg>')
    return "".join(p)


def _svg_ch28_positions():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="CAREGIVER SUPPORT AND HOME CARE POSITIONS (TPD p318, p321)")]
    p.append(_panel(20, 48, 780, 214, "FIVE LEVELS OF SUPPORT: DEPENDENCE RISES", "#38bdf8"))
    d = [("Independent", ["No assistance"], "#34d399"), ("Partial", ["Verbal prompt or", "hand over hand"], "#38bdf8"), ("Dependent", ["Staff brushes; no", "behavior problem"], "#fbbf24"), ("Dependent", ["Head, lip and", "jaw control"], "#fb923c"), ("Dependent", ["More than one", "staff person"], "#f43f5e")]
    for i, (a, l, col) in enumerate(d):
        x, h = 34 + i * 151, 34 + i * 18
        p.append(f'<rect x="{x}" y="{252 - h}" width="146" height="{h}" fill="{col}" opacity="0.9"/><text x="{x + 73}" y="{252 - h + 28}" fill="#0b1329" font-size="17" font-weight="700" text-anchor="middle">{i + 1}</text>')
        y = 252 - h - 8 - 17 * len(l)
        p.append(f'<text x="{x + 73}" y="{y}" fill="{col}" font-size="13.5" font-weight="700" text-anchor="middle">{a}</text>')
        for k, t in enumerate(l):
            p.append(f'<text x="{x + 73}" y="{y + 17 * (k + 1)}" fill="#e2e8f0" font-size="12.5" text-anchor="middle">{t}</text>')
    q = [("WHEELCHAIR", ["Lock wheels first,", "tilt back into", "your lap"], "#f43f5e"), ("BED OR SOFA", ["Head in your lap,", "arm supports head", "and shoulders"], "#fbbf24"), ("LYING ON FLOOR", ["Head on pillow,", "kneel behind,", "arm holds still"], "#34d399"), ("BEANBAG CHAIR", ["Cannot sit straight;", "no fear", "of falling"], "#38bdf8"), ("SITTING ON FLOOR", ["Head on your knees;", "legs over arms", "if uncooperative"], "#a78bfa")]
    for i, (a, l, col) in enumerate(q):
        x = 20 + i * 157
        p.append(_panel(x, 278, 152, 206, a, col))
        c, s = "#fcd34d", "#7dd3fc"
        if i == 0:
            g = f'<circle cx="{x + 66}" cy="394" r="19" fill="none" stroke="#cbd5e1" stroke-width="4"/><path d="M{x + 92} 374 H{x + 60} L{x + 44} 334" stroke="#cbd5e1" stroke-width="4" fill="none"/><circle cx="{x + 47}" cy="328" r="10" fill="{c}"/><path d="M{x + 53} 340 L{x + 66} 368 H{x + 98} V396" stroke="{c}" stroke-width="8" fill="none"/><circle cx="{x + 22}" cy="318" r="10" fill="{s}"/><path d="M{x + 22} 330 V410" stroke="{s}" stroke-width="8"/>'
        elif i in (1, 3):
            base = f'<rect x="{x + 14}" y="388" width="124" height="22" rx="4" fill="#64748b"/>' if i == 1 else f'<path d="M{x + 40} 410 C{x + 34} 372 {x + 70} 366 {x + 90} 384 C{x + 126} 380 {x + 146} 396 {x + 138} 410 Z" fill="#64748b"/>'
            g = base + f'<circle cx="{x + 28}" cy="338" r="10" fill="{s}"/><path d="M{x + 28} 350 V382 H{x + 50}" stroke="{s}" stroke-width="8" fill="none"/><circle cx="{x + 54}" cy="368" r="10" fill="{c}"/><path d="M{x + 66} 372 L{x + 132} 382" stroke="{c}" stroke-width="9"/>'
        elif i == 2:
            g = f'<path d="M{x + 12} 410 H{x + 140}" stroke="#64748b" stroke-width="4"/><rect x="{x + 46}" y="396" width="26" height="11" rx="5" fill="#e2e8f0"/><circle cx="{x + 60}" cy="387" r="10" fill="{c}"/><path d="M{x + 72} 396 H{x + 136}" stroke="{c}" stroke-width="9"/><circle cx="{x + 28}" cy="344" r="10" fill="{s}"/><path d="M{x + 28} 356 V390 L{x + 14} 404 M{x + 28} 366 L{x + 52} 380" stroke="{s}" stroke-width="7" fill="none"/>'
        else:
            g = f'<path d="M{x + 12} 410 H{x + 140}" stroke="#64748b" stroke-width="4"/><path d="M{x + 24} 374 H{x + 52} V408 M{x + 26} 374 V408" stroke="#cbd5e1" stroke-width="4" fill="none"/><circle cx="{x + 36}" cy="326" r="10" fill="{s}"/><path d="M{x + 36} 338 V366 H{x + 66} V404" stroke="{s}" stroke-width="8" fill="none"/><circle cx="{x + 82}" cy="360" r="10" fill="{c}"/><path d="M{x + 82} 372 V402 H{x + 126}" stroke="{c}" stroke-width="8" fill="none"/>'
        p.append(g + _lines(x + 76, 432, l, 12.5, 18, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch28_brushes():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="MATCH THE HANDLE TO THE HAND (TPD p318-321)")]
    d = [("CANNOT GRASP", "Velcro strap, palm pocket", "#f43f5e"), ("LIMITED HAND CLOSURE", "Thick grip: ball, sponge, tubing", "#fbbf24"), ("CANNOT MANIPULATE", "Two or three heads, or powered", "#34d399"), ("LIMITED ARM REACH", "Long, strong handle", "#38bdf8")]
    for i, (a, b, col) in enumerate(d):
        x, y = 20 + (i % 2) * 396, 48 + (i // 2) * 146
        p.append(_panel(x, y, 384, 136, a, col))
        hx, hy = x + 34, y + 74
        ln = 316 if i == 3 else 210
        p.append(f'<rect x="{hx}" y="{hy}" width="{ln}" height="11" rx="5" fill="#a78bfa"/>')
        if i == 2:
            p.append(f'<rect x="{hx - 6}" y="{hy - 26}" width="66" height="7" fill="#a78bfa"/><rect x="{hx - 6}" y="{hy + 30}" width="66" height="7" fill="#a78bfa"/><path d="M{hx + 60} {hy - 22} L{hx + 78} {hy + 5} L{hx + 60} {hy + 33}" stroke="#a78bfa" stroke-width="6" fill="none"/>')
            for k in range(7):
                p.append(f'<path d="M{hx + k * 9} {hy - 19} v12 M{hx + k * 9} {hy + 30} v-12 M{hx + k * 9} {hy} v-6" stroke="#f8fafc" stroke-width="4"/>')
        else:
            for k in range(6):
                p.append(f'<rect x="{hx + 3 + k * 10}" y="{hy - 20}" width="7" height="20" fill="#f8fafc"/>')
        if i == 0:
            p.append(f'<rect x="{hx + 118}" y="{hy - 22}" width="70" height="54" rx="16" fill="#fda4af"/><rect x="{hx + 134}" y="{hy - 26}" width="30" height="62" rx="5" fill="#be123c"/><text x="{hx + 204}" y="{hy - 8}" fill="#fda4af" font-size="13" font-weight="700">strap on hand</text>')
        if i == 1:
            p.append(f'<circle cx="{hx + 176}" cy="{hy + 5}" r="29" fill="#fbbf24"/><text x="{hx + 214}" y="{hy + 10}" fill="#fde68a" font-size="13" font-weight="700">rubber ball</text>')
        p.append(f'<text x="{x + 192}" y="{y + 126}" fill="#e2e8f0" font-size="13.5" text-anchor="middle">{b}</text>')
    for i, (a, l, col) in enumerate([("PASTE", ["Foam hides teeth, causes gagging", "Moisten brush with water instead"], "#fb923c"), ("CHLORHEXIDINE", ["Spray or swab when the child", "cannot rinse and expectorate"], "#a78bfa"), ("FLUORIDE GEL", ["By toothbrush after brushing", "Trays: usually contraindicated"], "#f472b6")]):
        x = 20 + i * 263
        p.append(_panel(x, 344, 254, 92, a, col))
        p.append(_lines(x + 127, 394, l, 13, 22, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch03_infant():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="INFANT ORAL HEALTH: FROM BIRTH TO RISK-BASED CARE (TOP p217-219)")]
    p.append('<path d="M60 92 H760" stroke="#94a3b8" stroke-width="4"/>')
    for x, a, l, col in [(110, "BIRTH", ["6 to 8 hours: microbes", "Streptococcus stays"], "#38bdf8"), (310, "FIRST TOOTH", ["Pioneer bacteria, then", "secondary invaders"], "#fbbf24"), (510, "WITHIN 6 MONTHS", ["First dental visit", "Nowak 1997"], "#34d399"), (710, "RECALL", ["3 months: high risk", "6 months: low risk"], "#f43f5e")]:
        p.append(f'<circle cx="{x}" cy="92" r="13" fill="{col}"/><text x="{x}" y="68" fill="{col}" font-size="14" font-weight="700" text-anchor="middle">{a}</text>')
        p.append(_lines(x, 126, l, 13, 19, anchor="middle"))
    for i, (a, l, col) in enumerate([("1. HISTORY", ["Prenatal, birth,", "postnatal; mother's", "education"], "#38bdf8"), ("2. EXAMINATION", ["General first,", "then oral"], "#a78bfa"), ("3. RISK", ["Diet, plaque,", "feeding practices"], "#fbbf24"), ("4. THERAPY", ["Restorative or", "prophylactic"], "#34d399")]):
        x = 20 + i * 198
        p.append(_panel(x, 164, 184, 104, a, col))
        p.append(_lines(x + 92, 212, l, 13, 20, anchor="middle"))
        if i < 3:
            p.append(_arrow(x + 185, 216, x + 196, 216, "#e2e8f0"))
    p.append(_panel(20, 284, 500, 172, "HIGH RISK", "#f43f5e"))
    p.append(_lines(36, 332, ["Prophylaxis, full rehabilitation", "Chlorhexidine gel, sealants", "Fluoride, preferably varnish", "Diet modification", "Recall every 3 months"], 13, 24, anchor="start"))
    p.append(_lines(282, 332, ["Home: disclosing agents", "Home fluoride, self gel", "Paste, above 4 years", "Saliva substitutes", "Anticariogenic gum"], 13, 24, anchor="start"))
    p.append(_panel(534, 284, 266, 172, "LOW RISK", "#34d399"))
    p.append(_lines(667, 332, ["Annual topical fluoride", "Dental health education", "Recall at 6 months", "Home: fluoride dentifrice"], 13, 24, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch03_feeding():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="BREAST, BOTTLE AND WEANING (TOP p219-223)")]
    p.append(_panel(20, 48, 384, 212, "BREAST FEEDING", "#34d399"))
    p.append(_lines(36, 98, ["Muscles and tongue stimulated: normal jaw growth", "Milk on demand; infant controls intake", "Complete nutrients, easily digested", "Colostrum: IgA and maternal macrophages", "Fewer ear and respiratory infections, habits", "BUT at will, all night: nursing caries"], 13, 27, anchor="start"))
    p.append(_panel(416, 48, 384, 212, "BOTTLE FEEDING", "#f43f5e"))
    p.append(_lines(432, 98, ["Muscles do little work", "Continuous flow; overfeeding, weight gain", "Fat harder to digest; vitamins not sufficient", "No colostrum", "Lying down: tongue pushed forward", "Asleep with sweet bottle: nursing caries"], 13, 27, anchor="start"))
    p.append(_panel(20, 276, 440, 200, "STOP THE SLEEP-TIME BOTTLE IN 3 WEEKS", "#38bdf8"))
    for i, (a, b, f) in enumerate([("WEEK 1", "1/3 water", 1 / 3), ("WEEK 2", "2/3 water", 2 / 3), ("WEEK 3", "only water", 1)]):
        x = 62 + i * 140
        h = 82
        p.append(f'<path d="M{x + 24} 322 C{x + 24} 306 {x + 46} 306 {x + 46} 322 Z" fill="#fcd34d"/><rect x="{x + 14}" y="322" width="42" height="9" fill="#94a3b8"/><rect x="{x + 6}" y="332" width="58" height="{h}" fill="#f8fafc"/><rect x="{x + 6}" y="{332 + h * (1 - f):.0f}" width="58" height="{h * f:.0f}" fill="#38bdf8"/><rect x="{x + 6}" y="332" width="58" height="{h}" rx="6" fill="none" stroke="#e2e8f0" stroke-width="3"/>')
        p.append(f'<text x="{x + 35}" y="438" fill="#7dd3fc" font-size="13.5" font-weight="700" text-anchor="middle">{a}</text><text x="{x + 35}" y="458" fill="#e2e8f0" font-size="13" text-anchor="middle">{b}</text>')
    p.append(_panel(474, 276, 326, 200, "WEANING AND PACIFIERS", "#fbbf24"))
    p.append(_lines(490, 326, ["Semi-solids by 5 to 6 months", "Vegetables before fruits", "Low nonmilk extrinsic sugar", "Cup as soon as possible", "Pacifier: never dip in honey or sugar", "Pacifier: malocclusion, infection"], 13.5, 26, anchor="start"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch03_gumpad():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="CLEANING THE GUM PAD AND THE HEALTH TEAM (TOP p222-223)")]
    p.append(_panel(20, 48, 400, 386, "LOWER GUM PAD", "#fb7185"))
    p.append('<path d="M70 270 C70 130 360 130 360 270 L314 270 C314 186 116 186 116 270 Z" fill="#fb7185"/><path d="M84 268 C88 148 342 148 346 268" stroke="#fda4af" stroke-width="5" fill="none"/><path d="M130 270 C134 204 296 204 300 270 C284 290 146 290 130 270 Z" fill="#be123c"/>')
    for x, y in [(98, 218), (134, 184), (180, 167), (228, 165), (276, 178), (320, 208)]:
        p.append(f'<path d="M{x} {y - 9} V{y + 9}" stroke="#be123c" stroke-width="2"/>')
    p.append('<g transform="rotate(28 300 140)"><rect x="284" y="60" width="32" height="96" rx="15" fill="#fcd9bd"/><path d="M279 112 H321 V152 C321 172 279 172 279 152 Z" fill="#f8fafc" stroke="#94a3b8"/><path d="M279 126 H321 M279 140 H321 M293 112 V164 M307 112 V164" stroke="#cbd5e1" stroke-width="1.4"/></g>')
    p.append('<text x="66" y="118" fill="#e2e8f0" font-size="13">gauze on finger</text>' + _arrow(172, 114, 262, 132, "#e2e8f0"))
    p.append(_lines(220, 318, ["Start: first week of birth", "Gauze 2 x 2 inch, finger cot or wipe", "Twice a day: morning and last night feed", "2 to 3 minutes, gentle pressure", "Head in your lap, feet away"], 14, 25, anchor="middle"))
    p.append(_panel(434, 48, 366, 386, "WHO HELPS THE INFANT?", "#38bdf8"))
    for i, (a, b, col) in enumerate([("Dentist", "demonstrates, supervises, guides", "#34d399"), ("Pediatrician", "first provider; informs, refers", "#38bdf8"), ("Nurse, midwife", "newborn screening advice", "#fbbf24"), ("Obstetrician", "prenatal class", "#fb923c"), ("Neonatologist", "cleft and congenital defects", "#a78bfa"), ("Mother", "her own oral health matters", "#f472b6")]):
        y = 88 + i * 56
        p.append(f'<rect x="450" y="{y}" width="334" height="48" rx="8" fill="#13223e" stroke="{col}" stroke-width="1.6"/><text x="464" y="{y + 20}" fill="{col}" font-size="14" font-weight="700">{a}</text><text x="464" y="{y + 39}" fill="#e2e8f0" font-size="13">{b}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch03_parent():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="PARENT COUNSELLING (TOP p225-227)")]
    p.append(_panel(20, 48, 384, 220, "DO", "#34d399"))
    p.append(_lines(76, 100, ["Bring the child to see the office", "Keep moderate attitudes at home", "Say casually: you are invited", "Hand the child over to the dentist", "Show courage yourself"], 14, 34, anchor="start"))
    p.append(_panel(416, 48, 384, 220, "DO NOT", "#f43f5e"))
    p.append(_lines(472, 100, ["Voice your own fears", "Threaten with dentistry", "Shame, scold or ridicule", "Promise what the dentist will do", "Bribe the child"], 14, 34, anchor="start"))
    for i in range(5):
        y = 95 + i * 34
        p.append(f'<path d="M42 {y} l7 8 l13 -16" stroke="#34d399" stroke-width="4" fill="none"/><path d="M438 {y - 7} l15 15 M453 {y - 7} l-15 15" stroke="#f43f5e" stroke-width="4"/>')
    p.append('<text x="410" y="294" fill="#fcd34d" font-size="14.5" font-weight="700" text-anchor="middle">SIX AREAS TO TEACH FOR INFANTS AND TODDLERS (Table 6.3)</text>')
    for i, (a, l, col) in enumerate([("DEVELOPMENT", ["Eruption,", "teething facts"], "#38bdf8"), ("FLUORIDE", ["Assess status;", "clinic use at 3 yr"], "#34d399"), ("HYGIENE", ["Cloth, soft brush,", "regular visits"], "#fbbf24"), ("HABITS", ["Pacifier,", "thumb sucking"], "#fb923c"), ("DIET", ["Bottle use,", "sugar frequency"], "#f472b6"), ("INJURY", ["Child proofing,", "quick referral"], "#a78bfa")]):
        x = 20 + i * 131
        p.append(_panel(x, 308, 125, 92, a, col))
        p.append(_lines(x + 62, 358, l, 12.5, 20, anchor="middle"))
    p.append('<text x="410" y="430" fill="#e2e8f0" font-size="14" text-anchor="middle">For a good child patient, first educate the parents.</text></svg>')
    return "".join(p)


def _svg_ch03_age():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="PARENT EDUCATION FROM 3 YEARS TO ADOLESCENCE (TOP p226-230)")]
    cols = [("3 TO 6 YEARS", "#fbbf24"), ("6 TO 12 YEARS", "#34d399"), ("ADOLESCENT", "#38bdf8")]
    rows = [("Brushing", ["Parent, at bedtime", "Supervised; skill by 10", "Self; compliance fails"]), ("Fluoride paste", ["Once a day, pea-sized", "Twice a day", "Thrice a day"]), ("Clinic", ["Gel and visits from 3 yr", "Sealants", "Topical, for braces too"]), ("Diet", ["Limit sugar exposures", "Watch school snacks", "Control if caries is high"]), ("Watch for", ["Rampant decay", "First permanent molar", "Smokeless tobacco"])]
    for i, (t, col) in enumerate(cols):
        x = 138 + i * 222
        p.append(f'<rect x="{x}" y="48" width="216" height="34" rx="7" fill="{col}"/><text x="{x + 108}" y="70" fill="#0b1329" font-size="14.5" font-weight="700" text-anchor="middle">{t}</text>')
    for r, (a, c) in enumerate(rows):
        y = 90 + r * 50
        p.append(f'<text x="24" y="{y + 27}" fill="#fcd34d" font-size="14" font-weight="700">{a}</text>')
        for i, t in enumerate(c):
            x = 138 + i * 222
            p.append(f'<rect x="{x}" y="{y}" width="216" height="43" rx="7" fill="#13223e" stroke="{cols[i][1]}" stroke-width="1.3"/><text x="{x + 108}" y="{y + 27}" fill="#e2e8f0" font-size="13.5" text-anchor="middle">{t}</text>')
    p.append(_panel(20, 350, 780, 106, "DENTAL INJURY", "#f43f5e"))
    for i, (a, b) in enumerate([("12 to 30 months", "peak for primary teeth"), ("Mouth guard", "for contact sports"), ("Avulsed tooth", "store in milk or saline"), ("Dentist at once", "delay worsens outcome")]):
        x = 117 + i * 195
        p.append(f'<text x="{x}" y="406" fill="#fda4af" font-size="14.5" font-weight="700" text-anchor="middle">{a}</text><text x="{x}" y="430" fill="#e2e8f0" font-size="13" text-anchor="middle">{b}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch44_teeth():
    p = [_SVG_OPEN.format(w=820, h=520), _TITLE.format(x=410, t="PRIMARY VERSUS PERMANENT MOLAR (TPD p537-538; TOP p281-283)")]
    p.append(_panel(20, 48, 385, 456, "PRIMARY MOLAR", "#f43f5e") + _panel(415, 48, 385, 456, "PERMANENT MOLAR", "#38bdf8"))
    # primary: bulbous crown, narrow table, constricted neck, high furcation, flared roots
    p.append('<path d="M168 112 Q190 104 212 114 Q236 104 258 112 Q300 150 300 186 Q298 214 272 226 L300 300 Q316 350 304 396 Q286 372 268 320 L238 256 L188 256 L158 320 Q140 372 122 396 Q110 350 126 300 L154 226 Q128 214 126 186 Q126 150 168 112 Z" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>')
    p.append('<path d="M174 121 Q190 114 212 123 Q236 114 252 121 Q288 154 289 186 Q287 206 268 218 L292 300 Q304 344 300 372 Q286 350 274 316 L242 247 L184 247 L152 316 Q140 350 126 372 Q122 344 134 300 L158 218 Q139 206 137 186 Q138 154 174 121 Z" fill="#fbbf24" opacity="0.75"/>')
    p.append('<path d="M166 150 L176 176 Q212 164 246 178 L258 156 L262 196 Q266 220 270 246 L290 340 L262 280 L240 236 L186 236 L164 280 L136 340 L156 246 Q160 220 164 196 Z" fill="#be123c" stroke="#fda4af" stroke-width="1.5"/>')
    p.append('<path d="M200 238 V256 M226 238 V256" stroke="#fecdd3" stroke-width="3"/>')
    p.append('<path d="M128 204 L142 196 M130 212 L146 205 M298 204 L284 196 M296 212 L280 205" stroke="#0f172a" stroke-width="2.5"/>')
    # permanent: wide table, less neck, low furcation, short trunk pulp
    p.append('<path d="M534 118 Q560 102 586 116 Q608 126 630 116 Q656 102 682 118 Q706 160 698 200 Q692 226 684 240 L686 330 Q682 386 664 398 Q646 372 636 318 L580 318 Q570 372 552 398 Q534 386 530 330 L532 240 Q524 226 518 200 Q510 160 534 118 Z" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>')
    p.append('<path d="M548 142 Q566 130 586 140 Q608 150 630 140 Q650 130 668 142 Q684 172 680 204 Q676 226 674 242 L676 330 Q672 366 662 380 Q650 356 644 308 L572 308 Q566 356 554 380 Q544 366 540 330 L542 242 Q540 226 536 204 Q532 172 548 142 Z" fill="#fbbf24" opacity="0.75"/>')
    p.append('<path d="M574 196 L584 208 Q608 202 632 208 L642 196 L648 250 L658 358 L640 296 L576 296 L558 358 L568 250 Z" fill="#be123c" stroke="#fda4af" stroke-width="1.5"/>')
    p.append('<path d="M520 214 L538 222 M524 226 L540 233 M696 214 L678 222 M692 226 L676 233" stroke="#0f172a" stroke-width="2.5"/>')
    lab = "#e2e8f0"

    def tag(x1, y1, x2, y2, rows, anchor):
        dx = 5 if anchor == "start" else -5
        return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#94a3b8" stroke-width="1.4"/>' + _lines(x2 + dx, y2 + 4, rows, 12.5, 15, lab, anchor)
    p.append(tag(292, 160, 318, 130, ["Enamel", "1 mm"], "start") + tag(262, 170, 318, 176, ["High pulp", "horn"], "start") + tag(292, 200, 318, 222, ["Rods slope", "occlusally"], "start") + tag(226, 250, 318, 276, ["Accessory", "canals here"], "start"))
    p.append(tag(156, 226, 106, 232, ["Marked", "neck"], "end") + tag(128, 180, 106, 172, ["Broad", "contact"], "end"))
    p.append(tag(692, 160, 712, 130, ["Enamel", "2 to 3 mm"], "start") + tag(642, 200, 712, 178, ["Low pulp", "horn"], "start") + tag(690, 222, 712, 230, ["Rods slope", "gingivally"], "start") + tag(634, 316, 712, 300, ["Low", "furcation"], "start") + tag(516, 170, 502, 160, ["Contact", "point"], "end") + tag(554, 390, 502, 372, ["Accessory", "canals at", "apex"], "end"))
    p.append(_lines(212, 428, ["Long, slender, flared roots; high furcation", "Large pulp; poor localization of infection", "Reparative dentin more extensive"], 13, 22, "#fecdd3", "middle"))
    p.append(_lines(608, 428, ["Short, robust roots; larger trunk", "Small pulp; better localization of infection", "Calcific scarring"], 13, 22, "#bae6fd", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch44_classes():
    p = [_SVG_OPEN.format(w=820, h=520), _TITLE.format(x=410, t="CAVITY CLASSES AND THE SITE-SIZE GRID (TPD p536-538; TOP p285-286)")]
    d = [("CLASS I", "Pit and fissure", "m"), ("CLASS II", "Proximal, posterior", "m"), ("CLASS III", "Proximal, angle intact", "a"), ("CLASS IV", "Incisal angle involved", "a"), ("CLASS V", "Gingival third", "a"), ("CLASS VI (Simon)", "Incisal edge or cusp tip", "a")]
    for i, (a, b, k) in enumerate(d):
        x, y = 20 + (i % 3) * 263, 48 + (i // 3) * 142
        p.append(_panel(x, y, 254, 134, a, "#f43f5e"))
        cx = x + 127
        if k == "m":
            p.append(f'<rect x="{cx - 42}" y="{y + 34}" width="84" height="70" rx="20" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/><path d="M{cx - 24} {y + 69} H{cx + 24} M{cx - 10} {y + 50} V{y + 88} M{cx + 12} {y + 50} V{y + 88}" stroke="#94a3b8" stroke-width="2"/>')
            p.append(f'<path d="M{cx - 24} {y + 69} H{cx + 24} M{cx} {y + 58} V{y + 80}" stroke="#7f1d1d" stroke-width="9" stroke-linecap="round"/>' if i == 0 else f'<path d="M{cx + 42} {y + 52} H{cx + 26} V{y + 86} H{cx + 42} Z" fill="#7f1d1d"/>')
        else:
            p.append(f'<path d="M{cx - 30} {y + 102} Q{cx - 22} {y + 108} {cx} {y + 106} Q{cx + 22} {y + 108} {cx + 30} {y + 102} L{cx + 24} {y + 48} Q{cx} {y + 24} {cx - 24} {y + 48} Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>')
            m = {2: f'<ellipse cx="{cx + 25}" cy="{y + 74}" rx="6" ry="11" fill="#7f1d1d"/>', 3: f'<path d="M{cx + 30} {y + 102} L{cx + 27} {y + 78} L{cx + 8} {y + 106} Q{cx + 22} {y + 107} {cx + 30} {y + 102} Z" fill="#7f1d1d"/>', 4: f'<ellipse cx="{cx}" cy="{y + 50}" rx="17" ry="7" fill="#7f1d1d"/>', 5: f'<rect x="{cx - 24}" y="{y + 99}" width="48" height="8" rx="4" fill="#7f1d1d"/>'}
            p.append(m[i])
        p.append(f'<text x="{cx}" y="{y + 126}" fill="#e2e8f0" font-size="13" text-anchor="middle">{b}</text>')
    p.append(_panel(20, 336, 780, 170, "MOUNT AND HUME 1998: SITE x SIZE", "#38bdf8"))
    for c, h in enumerate(["Size 1 Minimal", "Size 2 Moderate", "Size 3 Enlarged", "Size 4 Extensive"]):
        p.append(f'<text x="{300 + c * 138}" y="384" fill="#7dd3fc" font-size="13" font-weight="700" text-anchor="middle">{h}</text>')
    cols = ["#14532d", "#854d0e", "#9a3412", "#7f1d1d"]
    for r, s in enumerate(["Site 1 Pit, fissure", "Site 2 Contact area", "Site 3 Cervical"]):
        yy = 394 + r * 35
        p.append(f'<text x="40" y="{yy + 21}" fill="#e2e8f0" font-size="13.5" font-weight="700">{s}</text>')
        for c in range(4):
            p.append(f'<rect x="{236 + c * 138}" y="{yy}" width="128" height="30" rx="5" fill="{cols[c]}"/><text x="{300 + c * 138}" y="{yy + 21}" fill="#f8fafc" font-size="15" font-weight="700" text-anchor="middle">{r + 1}.{c + 1}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch44_principles():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="NINE STEPS OF TOOTH PREPARATION (TPD p539; TOP p289)")]
    p.append(_panel(20, 48, 285, 436, "INITIAL PREPARATION", "#38bdf8") + _panel(320, 48, 285, 436, "FINAL PREPARATION", "#34d399") + _panel(620, 48, 180, 436, "PULP HEAT LIMIT", "#f43f5e"))
    a = [("1. Outline form", "and initial depth"), ("2. Primary resistance", "tooth and filling do not break"), ("3. Primary retention", "filling does not come out"), ("4. Convenience", "see, reach, operate")]
    b = [("5. Remove infected dentin", "and old material"), ("6. Pulp protection", "if indicated"), ("7. Secondary resistance", "and retention: locks, grooves"), ("8. Finish external walls", "seal, smooth, strong"), ("9. Clean, inspect, seal", "remove debris, dry, check")]
    for i, (t, u) in enumerate(a):
        y = 88 + i * 100
        p.append(_box(36, y, 253, 62, "#38bdf8", [(t, "#7dd3fc", True), (u, "#e2e8f0", False)], 14))
        if i < 3:
            p.append(_arrow(162, y + 62, 162, y + 98))
    for i, (t, u) in enumerate(b):
        y = 86 + i * 79
        p.append(_box(336, y, 253, 56, "#34d399", [(t, "#6ee7b7", True), (u, "#e2e8f0", False)], 14))
        if i < 4:
            p.append(_arrow(462, y + 56, 462, y + 78))
    p.append(_arrow(290, 420, 334, 116))
    p.append('<rect x="650" y="90" width="28" height="300" rx="14" fill="#1e293b" stroke="#cbd5e1" stroke-width="2"/><rect x="656" y="130" width="16" height="256" fill="#f43f5e"/><circle cx="664" cy="402" r="24" fill="#f43f5e" stroke="#cbd5e1" stroke-width="2"/>')
    p.append('<path d="M680 150 H700 M680 240 H700" stroke="#fbbf24" stroke-width="3"/>')
    p.append(_lines(704, 146, ["Above 55 C", "necrosis"], 14, 18, "#fca5a5") + _lines(704, 236, ["Above 46 C", "stasis,", "thrombosis"], 14, 18, "#fde68a"))
    p.append(_lines(710, 450, ["Keep 2 mm dentin", "Water spray"], 14, 20, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch44_class2():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="CLASS II CAVITY IN A PRIMARY MOLAR (TPD p540; TOP p295-296)")]
    p.append(_panel(20, 48, 480, 426, "MESIODISTAL SECTION") + _panel(515, 48, 285, 426, "OCCLUSAL OUTLINE BY TOOTH", "#38bdf8"))
    p.append('<path d="M130 130 Q170 112 214 130 Q258 112 306 130 Q364 190 350 250 Q338 282 316 292 L330 400 L296 400 L262 324 L176 324 L142 400 L108 400 L122 292 Q98 282 88 250 Q76 190 130 130 Z" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>')
    p.append('<path d="M140 148 Q172 132 214 148 Q258 132 298 148 Q342 196 332 246 Q322 270 304 282 L316 392 L300 392 L268 312 L170 312 L138 392 L122 392 L134 282 Q114 270 106 246 Q96 196 140 148 Z" fill="#fbbf24" opacity="0.8"/>')
    p.append('<path d="M142 206 L156 234 Q214 218 272 236 L288 190 L296 270 L306 370 L272 300 L166 300 L132 370 L142 270 Z" fill="#be123c" stroke="#fda4af" stroke-width="1.5"/>')
    p.append('<clipPath id="c44tooth"><path d="M130 130 Q170 112 214 130 Q258 112 306 130 Q364 190 350 250 Q338 282 316 292 L122 292 Q98 282 88 250 Q76 190 130 130 Z"/></clipPath><path clip-path="url(#c44tooth)" d="M190 100 L190 158 L286 158 Q300 160 308 176 Q322 200 318 236 L370 240 L370 100 Z" fill="#0b1329" stroke="#34d399" stroke-width="3"/>')

    def tag(x1, y1, x2, y2, rows, anchor="start"):
        dx = 5 if anchor == "start" else -5
        return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#94a3b8" stroke-width="1.5"/>' + _lines(x2 + dx, y2 + 4, rows, 13, 16, "#e2e8f0", anchor)
    p.append(tag(302, 164, 372, 100, ["Rounded", "axiopulpal angle"]) + tag(318, 204, 372, 160, ["Axial wall", "follows contour"]) + tag(338, 238, 372, 224, ["Gingival seat:", "NO bevel"]) + tag(290, 206, 372, 286, ["Mesial pulp horn", "1.6 mm away in", "lower first molar"]))
    p.append(_lines(260, 430, ["Floor 0.5 mm into dentin; total depth 1.5 to 2.0 mm", "Isthmus: 1/2 (TPD) or not more than 1/3 (TOP) intercuspal width"], 13.5, 22, "#fde68a", "middle"))
    t = [("First primary molar", "half way across", "M592 {a} H650 M592 {b} V{c}"), ("Lower second primary molar", "all pits and fissures", ""), ("Upper second primary molar", "nearest pit; spare oblique ridge", "")]
    for i, (a, b, _) in enumerate(t):
        y = 84 + i * 130
        p.append(f'<rect x="585" y="{y}" width="145" height="76" rx="22" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>')
        w = [72, 122, 58][i]
        p.append(f'<path d="M730 {y + 16} H706 V{y + 28} H{730 - w} Q{722 - w} {y + 38} {730 - w} {y + 48} H706 V{y + 60} H730 Z" fill="#0b1329" stroke="#34d399" stroke-width="2.5"/>')
        if i == 2:
            p.append(f'<path d="M604 {y + 66} L658 {y + 10}" stroke="#f43f5e" stroke-width="5"/>')
        p.append(f'<text x="657" y="{y + 94}" fill="#7dd3fc" font-size="13.5" font-weight="700" text-anchor="middle">{a}</text><text x="657" y="{y + 111}" fill="#e2e8f0" font-size="13" text-anchor="middle">{b}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch44_dam():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="RUBBER DAM CLAMP AND HOLE POSITIONS (TPD p543-549; TOP p294)")]
    p.append(_panel(20, 48, 330, 270, "WINGED CLAMP") + _panel(365, 48, 213, 270, "MAXILLARY ARCH", "#38bdf8") + _panel(588, 48, 212, 270, "MANDIBULAR ARCH", "#34d399"))
    p.append('<path d="M112 210 Q72 96 185 92 Q298 96 258 210" fill="none" stroke="#cbd5e1" stroke-width="15"/>')
    for s in (1, -1):
        g = 185
        p.append(f'<path d="M{g - s * 82} 204 L{g - s * 112} 216 L{g - s * 112} 250 L{g - s * 78} 262 L{g - s * 30} 268 L{g - s * 44} 236 L{g - s * 30} 206 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="2"/><circle cx="{g - s * 78}" cy="234" r="7" fill="#0b1329"/>')
    p.append('<path d="M185 84 L238 74" stroke="#94a3b8" stroke-width="1.5"/>' + _lines(242, 78, ["Bow"], 14, 16, "#fde68a"))
    p.append(_lines(44, 286, ["Wing"], 14, 16, "#fde68a") + '<path d="M62 272 L78 250 M107 272 L107 243 M185 280 L160 262 M185 280 L210 262" stroke="#94a3b8" stroke-width="1.5"/>' + _lines(92, 286, ["Hole"], 14, 16, "#fde68a") + _lines(185, 296, ["2 jaws, 4 prongs"], 14, 16, "#fde68a", "middle") + _lines(262, 286, ["Floss here"], 13, 16, "#7dd3fc"))
    for x0, up, lab, col in ((382, True, "3.5 cm (1.25 in)", "#38bdf8"), (604, False, "4.5 cm (1.75 in)", "#34d399")):
        p.append(f'<rect x="{x0}" y="100" width="180" height="180" fill="#065f46" stroke="#6ee7b7" stroke-width="2"/><text x="{x0 + 90}" y="94" fill="#e2e8f0" font-size="13" text-anchor="middle">nose side</text>')
        cy = 176 if up else 194
        p.append(f'<line x1="{x0 + 90}" y1="100" x2="{x0 + 90}" y2="{cy}" stroke="#fbbf24" stroke-width="2.5"/>')
        sg = -1 if up else 1
        names = ("e", "d", "c") if up else ("c", "d", "e")
        for k, n in enumerate(names):
            hx, hy, r = x0 + 90 + k * 20, cy + sg * k * 24, (9 - 2 * k)
            p.append(f'<circle cx="{hx}" cy="{hy}" r="{r}" fill="#0b1329" stroke="#f8fafc" stroke-width="1.5"/><text x="{hx + 14}" y="{hy + 5}" fill="#f8fafc" font-size="14" font-weight="700">{n}</text>')
        p.append(f'<text x="{x0 + 6}" y="{128 if up else 124}" fill="#fde68a" font-size="12">{lab.split(" (")[0]}</text><text x="{x0 + 10}" y="{230 if up else 172}" fill="#fecdd3" font-size="13">40 degrees</text>')
        p.append(f'<text x="{x0 + 90}" y="304" fill="#e2e8f0" font-size="13" text-anchor="middle">{lab}</text>')
    q = [("A. TOGETHER", ["Clamp through dam,", "both on the tooth"], "#f43f5e"), ("B. DAM FIRST", ["Dam over tooth,", "then clamp"], "#fbbf24"), ("C. CLAMP FIRST", ["Clamp, check, lubricate,", "stretch dam over it"], "#38bdf8"), ("SPLIT DAM", ["2 holes 5 mm apart,", "join, clamp neighbour, seal"], "#a78bfa")]
    for i, (a, l, col) in enumerate(q):
        x = 20 + i * 197
        p.append(_panel(x, 332, 189, 92, a, col) + _lines(x + 94, 382, l, 13, 20, anchor="middle"))
    p.append(_lines(410, 452, ["Thin 0.15   Medium 0.20   Heavy 0.25   Extra heavy 0.30   Special heavy 0.35 mm", "Shiny side to the tissues, dull side occlusal; medium for endodontics"], 14, 24, "#fde68a", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch44_wedge():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="MATRIX BAND AND WEDGE (TPD p540-542)")]
    p.append(_panel(20, 48, 385, 300, "BAND WITH WEDGE", "#34d399") + _panel(415, 48, 385, 300, "BAND WITHOUT WEDGE", "#f43f5e"))
    for x0, ok in ((20, True), (415, False)):
        p.append(f'<path d="M{x0 + 40} 120 Q{x0 + 110} 100 {x0 + 184} 120 Q{x0 + 194} 170 {x0 + 160} 236 L{x0 + 156} 330 H{x0 + 60} L{x0 + 52} 236 Q{x0 + 20} 170 {x0 + 40} 120 Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>')
        p.append(f'<path d="M{x0 + 202} 120 Q{x0 + 276} 100 {x0 + 346} 120 Q{x0 + 364} 170 {x0 + 334} 236 L{x0 + 326} 330 H{x0 + 230} L{x0 + 224} 236 Q{x0 + 188} 170 {x0 + 202} 120 Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>')
        edge = f'Q{x0 + 194} 170 {x0 + 166} 226' if ok else f'Q{x0 + 194} 170 {x0 + 184} 236 L{x0 + 168} 246'
        p.append(f'<path d="M{x0 + 100} 109 L{x0 + 100} 146 L{x0 + 146} 146 Q{x0 + 152} 190 {x0 + 142} 226 L{x0 + 166} 226 {edge[len("Q"):] and ""}' + (f'Q{x0 + 194} 170 {x0 + 184} 120 Z" ' if ok else f'L{x0 + 168} 246 L{x0 + 184} 234 Q{x0 + 194} 170 {x0 + 184} 120 Z" ') + 'fill="#64748b" stroke="#cbd5e1" stroke-width="1.5"/>')
        p.append(f'<path d="M{x0 + 186} 106 Q{x0 + 196} 170 {x0 + (166 if ok else 187)} {236 if ok else 252}" fill="none" stroke="#fbbf24" stroke-width="4"/>')
        if ok:
            p.append(f'<path d="M{x0 + 193} 190 L{x0 + 224} 250 L{x0 + 162} 250 Z" fill="#a16207" stroke="#fde68a" stroke-width="2"/>')
    p.append(_lines(219, 296, ["Wedge"], 14, 16, "#fde68a", "middle") + '<path d="M212 278 V252" stroke="#fbbf24" stroke-width="2"/>')
    p.append(_lines(114, 200, ["Restoration", "sealed"], 13.5, 18, "#0f172a", "middle"))
    p.append(_lines(509, 200, ["Restoration", "overhangs"], 13.5, 18, "#0f172a", "middle"))
    p.append('<path d="M560 268 L590 246" stroke="#f43f5e" stroke-width="2.5"/><text x="545" y="284" fill="#be123c" font-size="14" font-weight="700" text-anchor="middle">overhang</text>')
    q = [("1. BASE ANGLE", ["matches tangents of teeth:", "rigid support"]), ("2. BASE WIDTH", ["slightly more than the", "interdental space: stability"]), ("3. HEIGHT", ["decides the", "contact point"]), ("4. SIDE CONCAVITY", ["decides the", "proximal contour"])]
    for i, (a, l) in enumerate(q):
        x = 20 + i * 197
        p.append(_panel(x, 362, 189, 92, a, "#fbbf24") + _lines(x + 94, 410, l, 13, 20, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch44_air():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="AIR ABRASION: NOZZLE, DISTANCE AND PRESSURE (TPD p549-551)")]
    p.append(_panel(20, 48, 500, 386, "AT THE TOOTH") + _panel(535, 48, 265, 386, "PRESSURE (psi)", "#38bdf8"))
    p.append('<path d="M120 300 Q170 270 230 296 Q290 270 340 300 Q360 350 336 420 H126 Q100 350 120 300 Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/><path d="M212 292 Q230 330 256 288 Z" fill="#7f1d1d"/>')
    p.append('<path d="M376 116 L398 138 L292 244 L270 222 Z" fill="#64748b" stroke="#cbd5e1" stroke-width="2"/><path d="M270 222 L292 244 L276 252 L262 238 Z" fill="#cbd5e1"/>')
    for i, (x, y) in enumerate(((262, 250), (256, 260), (264, 262), (248, 266), (254, 274), (244, 278), (238, 290), (248, 290), (232, 302))):
        p.append(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#fbbf24"/>')
    p.append('<path d="M60 210 L84 194 L176 270 L160 290 Z" fill="#1d4ed8" stroke="#93c5fd" stroke-width="2"/>')
    p.append(_lines(40, 176, ["High volume suction"], 14, 16, "#93c5fd") + _lines(330, 238, ["45 degree angle", "1 to 2 mm away", "keep it moving"], 14, 20, "#fde68a") + _lines(60, 104, ["Aluminium oxide", "27 or 50 micrometres"], 14, 20, "#fde68a") + '<path d="M206 118 L250 254" stroke="#94a3b8" stroke-width="1.5"/>')
    p.append(_lines(230, 370, ["Class I to V, sealants, repair", "Bonded restoration follows"], 14, 22, "#0f172a", "middle"))
    p.append('<rect x="575" y="92" width="36" height="320" rx="8" fill="#1e293b" stroke="#cbd5e1" stroke-width="2"/>')
    for v, t, col in ((160, "upper limit", "#f43f5e"), (135, "power plus booster", "#a78bfa"), (100, "CUTTING", "#34d399"), (80, "SURFACE ETCHING", "#fbbf24"), (40, "lower limit", "#38bdf8")):
        y = 404 - (v - 40) * 2.5
        p.append(f'<path d="M578 {y} H622" stroke="{col}" stroke-width="5"/><text x="628" y="{y + 5}" fill="{col}" font-size="14" font-weight="700">{v}: {t}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch45_amalgam():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="AMALGAMATION AND EARLY STRENGTH (TPD p553-554; TOP p311-312)")]
    fr = [("1. TRITURATE", "#94a3b8"), ("2. DISSOLVE AND CRYSTALLIZE", "#38bdf8"), ("3. SET MASS", "#34d399")]
    for i, (t, c) in enumerate(fr):
        x = 20 + i * 263
        p.append(_panel(x, 48, 254, 236, t, c) + f'<rect x="{x + 22}" y="86" width="210" height="130" rx="10" fill="#cbd5e1" opacity="{0.95 if i == 0 else 0.55 if i == 1 else 0.15}"/>')
        for k, (a, b, r) in enumerate(((66, 122, 24), (126, 170, 28), (190, 118, 23), (194, 184, 18), (62, 184, 18))):
            rr = r - i * 5
            p.append(f'<circle cx="{x + a}" cy="{b}" r="{rr}" fill="#475569" stroke="{"#f59e0b" if i == 0 else "#e2e8f0"}" stroke-width="{5 if i == 0 else 1.5}"/>')
        if i:
            for k, (a, b) in enumerate(((96, 104), (150, 128), (92, 150), (160, 200), (40, 150), (214, 150), (96, 202), (222, 100))):
                p.append(f'<rect x="{x + a - 6}" y="{b - 6}" width="{8 + i * 4}" height="{8 + i * 4}" fill="#38bdf8" transform="rotate(30 {x + a} {b})"/>')
            for a, b in ((120, 116), (34, 110), (222, 206), (70, 152)):
                p.append(f'<path d="M{x + a} {b - 9} L{x + a + 9} {b + 7} L{x + a - 9} {b + 7} Z" fill="#f43f5e"/>')
        l = [["Oxide film (gold ring)", "must be rubbed off"], ["Blue: gamma 1 (Ag2Hg3), first", "Red: gamma 2 (Sn7Hg), later"], ["Unreacted cores", "35 to 50 percent"]][i]
        p.append(_lines(x + 127, 242, l, 13.5, 20, anchor="middle"))
    p.append(_panel(20, 298, 385, 178, "COMPRESSIVE STRENGTH AT 1 HOUR (MPa)", "#fbbf24"))
    p.append('<rect x="190" y="342" width="180" height="34" rx="4" fill="#34d399"/><rect x="190" y="396" width="33" height="34" rx="4" fill="#f43f5e"/>')
    p.append(_lines(180, 364, ["High-copper"], 14, 16, anchor="end") + _lines(180, 418, ["Lathe-cut"], 14, 16, anchor="end") + _lines(280, 364, ["more than 250"], 14, 16, "#0b1329", "middle") + _lines(234, 418, ["45"], 15, 16, "#fda4af"))
    p.append(_lines(212, 460, ["High early strength resists early fracture"], 13, 16, "#fde68a", "middle"))
    p.append(_panel(415, 298, 385, 178, "CHAIRSIDE NUMBERS", "#a78bfa") + _lines(436, 346, ["Mercury: lathe-cut 50 percent, spherical 42 percent", "Test mix: drop from 30 cm", "Condense within 4 minutes", "Zinc plus moisture: delayed expansion", "Avoid ultrasonic condensation: vapour"], 14, 26))
    p.append('</svg>')
    return "".join(p)


def _svg_ch45_bonded():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="BONDED AMALGAM AND MERCURY HYGIENE (TPD p554-555)")]
    p.append(_panel(20, 48, 385, 386, "BONDED AMALGAM IN SECTION"))
    p.append('<path d="M62 130 Q120 108 210 130 Q300 108 358 130 Q384 200 352 270 L340 330 H80 L68 270 Q36 200 62 130 Z" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/><path d="M84 152 Q140 134 210 152 Q280 134 336 152 Q356 204 330 262 L320 330 H100 L90 262 Q64 204 84 152 Z" fill="#fbbf24" opacity="0.8"/><path d="M160 330 V276 L176 246 L210 260 L244 246 L260 276 V330 Z" fill="#be123c"/>')
    p.append('<path d="M138 119 L142 220 H278 L282 119 Q240 120 210 130 Q180 120 138 119 Z" fill="#64748b"/><path d="M140 196 L141 226 H279 L280 196 L272 212 H148 Z" fill="#e0f2fe" stroke="#38bdf8" stroke-width="1.5"/><path d="M138 119 L140 152 M282 119 L280 152" stroke="#f43f5e" stroke-width="5"/>')
    p.append(_lines(210, 176, ["Amalgam"], 15, 16, "#f8fafc", "middle"))
    p.append('<path d="M150 218 L96 354 M282 136 L318 354" stroke="#94a3b8" stroke-width="1.5"/>' + _lines(110, 370, ["Glass ionomer base,", "set 6 minutes"], 13.5, 18, "#7dd3fc", "middle") + _lines(312, 370, ["Etched margin, 40 percent", "phosphoric acid, 20 s"], 13.5, 18, "#fda4af", "middle"))
    p.append(_lines(212, 420, ["Less leakage, less cuspal flexure, less tooth cut"], 13.5, 18, "#fde68a", "middle"))
    p.append(_panel(415, 48, 385, 386, "MERCURY RULES", "#38bdf8"))
    q = [("LIMIT", "50 micrograms per m3 per day"), ("AIR", "ventilate the operatory"), ("SCRAP", "sealed jar with water"), ("NO HEAT", "never burn or heat sterilize"), ("SKIN", "wash with soap and water"), ("FLOOR", "limit carpeting")]
    for i, (a, b) in enumerate(q):
        y = 86 + i * 57
        p.append(f'<rect x="432" y="{y}" width="352" height="47" rx="8" fill="#13223e" stroke="#38bdf8" stroke-width="1.4"/><text x="448" y="{y + 30}" fill="#7dd3fc" font-size="14" font-weight="700">{a}</text><text x="532" y="{y + 30}" fill="#e2e8f0" font-size="14">{b}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch45_fillers():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="COMPOSITE FILLER FAMILIES (TPD p556-558; TOP p306)")]
    d = [("MACROFILLED", "strong, radiopaque", "rough, wears", "#f43f5e"), ("MICROFILLED", "smoothest, esthetic", "weak, low filler", "#fbbf24"), ("HYBRID", "strong and polishable", "still shrinks", "#34d399"), ("FLOWABLE", "wets every gap", "high shrinkage", "#38bdf8")]
    for i, (a, g, b, c) in enumerate(d):
        x = 20 + i * 198
        p.append(_panel(x, 48, 188, 246, a, c) + f'<rect x="{x + 24}" y="84" width="140" height="130" rx="6" fill="#fef3c7"/>')
        big = [(56, 112, 19), (112, 118, 21), (72, 168, 22), (130, 176, 19)]
        if i in (0, 2):
            for a1, b1, r in big:
                r = r if i == 0 else r - 6
                p.append(f'<path d="M{x + a1 - r} {b1} L{x + a1 - r // 3} {b1 - r} L{x + a1 + r} {b1 - r // 3} L{x + a1 + r // 2} {b1 + r} L{x + a1 - r // 2} {b1 + r - 3} Z" fill="#64748b"/>')
        if i:
            st = {1: 13, 2: 17, 3: 28}[i]
            for yy in range(94, 212, st):
                for xx in range(34, 162, st):
                    if i == 2 and any((xx - a1) ** 2 + (yy - b1) ** 2 < (r - 2) ** 2 for a1, b1, r in big):
                        continue
                    p.append(f'<circle cx="{x + xx}" cy="{yy}" r="{2.6 if i < 3 else 4.5}" fill="#475569"/>')
        p.append(f'<text x="{x + 94}" y="244" fill="#6ee7b7" font-size="14" text-anchor="middle">+ {g}</text><text x="{x + 94}" y="270" fill="#fda4af" font-size="14" text-anchor="middle">- {b}</text>')
    p.append(_panel(20, 308, 780, 148, "FROM GLASS IONOMER TO COMPOSITE", "#a78bfa"))
    q = [("GLASS IONOMER", "acid base", "#38bdf8"), ("RESIN MODIFIED", "acid base + light", "#22d3ee"), ("COMPOMER", "light, water later", "#a78bfa"), ("GIOMER", "pre-reacted glass", "#f472b6"), ("COMPOSITE", "resin only", "#fbbf24")]
    for i, (a, b, c) in enumerate(q):
        x = 34 + i * 153
        p.append(_box(x, 350, 134, 54, c, [(a, c, True), (b, "#e2e8f0", False)], 13))
        if i < 4:
            p.append(_arrow(x + 134, 377, x + 152, 377))
    p.append(_lines(410, 436, ["Fluoride release falls to the right; strength, esthetics and need for bonding rise"], 14, 16, "#fde68a", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch45_curing():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="INCREMENTS, LIGHT AND BONDING (TPD p557; TOP p303-309)")]
    p.append(_panel(20, 48, 440, 418, "PLACE IN INCREMENTS"))
    p.append('<path d="M70 190 Q150 168 238 190 Q326 168 406 190 L392 400 H84 Z" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/><path d="M94 212 Q160 194 238 212 Q316 194 382 212 L372 400 H104 Z" fill="#fbbf24" opacity="0.8"/>')
    p.append('<path d="M150 180 V340 H326 V180 Q284 178 238 190 Q192 178 150 180 Z" fill="#0b1329"/><path d="M150 340 V270 L260 340 Z" fill="#93c5fd" stroke="#1d4ed8"/><path d="M326 340 V270 L260 340 Z" fill="#60a5fa" stroke="#1d4ed8"/><path d="M150 270 L260 340 L326 270 V232 L150 206 Z" fill="#bfdbfe" stroke="#1d4ed8"/>')
    p.append(_lines(172, 326, ["1"], 17, 16, "#0b1329") + _lines(302, 326, ["2"], 17, 16, "#0b1329") + _lines(238, 274, ["3"], 17, 16, "#0b1329", "middle"))
    p.append('<rect x="218" y="80" width="44" height="80" rx="8" fill="#475569" stroke="#cbd5e1" stroke-width="2"/><path d="M222 162 L206 220 H274 L258 162 Z" fill="#38bdf8" opacity="0.4"/>')
    p.append(_lines(276, 98, ["400 to 500 nm", "within 1 mm, at 90 degrees", "never beyond 4 mm"], 13.5, 19, "#7dd3fc") + _lines(36, 98, ["600 mW/cm2 at source", "400 mW/cm2 reaches", "first increment"], 13.5, 19, "#fde68a"))
    p.append(_lines(238, 428, ["Each 1 to 2 mm thick; cure towards the tooth, not away", "Depth: microfilled 2 to 3 mm, hybrid 4 to 5 mm"], 13.5, 21, "#e2e8f0", "middle"))
    p.append(_panel(475, 48, 325, 204, "CONDITION: GLASS IONOMER", "#34d399") + _panel(475, 262, 325, 204, "ETCH: COMPOSITE", "#f43f5e"))
    p.append('<rect x="496" y="172" width="120" height="58" fill="#fbbf24"/><path d="M516 172 V230 M546 172 V230 M576 172 V230 M604 172 V230" stroke="#92400e" stroke-width="5"/><rect x="496" y="86" width="120" height="60" fill="#e0f2fe"/><rect x="496" y="146" width="120" height="26" fill="#34d399"/>' + _lines(556, 121, ["Cement"], 13.5, 16, "#0b1329", "middle") + _lines(556, 164, ["ion layer"], 13, 16, "#0b1329", "middle"))
    p.append(_lines(630, 106, ["10 percent", "polyacrylic acid", "10 seconds", "Wash, dry lightly", "Ion exchange"], 14, 24))
    p.append('<rect x="496" y="300" width="120" height="64" fill="#93c5fd"/><path d="M496 364 H616 V444 H496 Z" fill="#f8fafc"/>')
    for k in range(6):
        p.append(f'<path d="M{502 + k * 20} 362 V390 H{510 + k * 20} V362 Z" fill="#93c5fd"/>')
    p.append(_lines(556, 336, ["Resin tags"], 13.5, 16, "#0b1329", "middle") + _lines(556, 424, ["Enamel"], 13.5, 16, "#0b1329", "middle"))
    p.append(_lines(630, 320, ["37 percent", "phosphoric acid", "20 to 30", "micrometres deep", "Micromechanical"], 14, 24))
    p.append('</svg>')
    return "".join(p)


def _svg_ch45_caoh():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="CALCIUM HYDROXIDE: ZONES AND ACTION (TPD p559-560; TOP p313)")]
    p.append(_panel(20, 48, 400, 386, "UNDER THE DRESSING, 4 TO 9 DAYS"))
    z = [("Calcium hydroxide, pH 12.5 to 12.8", "#f8fafc", "#0b1329", 44), ("1. Coagulation necrosis", "#7f1d1d", "#fecaca", 58), ("2. Deep staining, osteodentin", "#a16207", "#fef3c7", 58), ("3. Odontoblast layer", "#fbbf24", "#0b1329", 34), ("Near normal pulp, slightly hyperemic", "#be123c", "#ffe4e6", 104)]
    y = 88
    for t, f, c, h in z:
        p.append(f'<rect x="50" y="{y}" width="340" height="{h}" fill="{f}" stroke="#0b1329"/><text x="220" y="{y + h / 2 + 5}" fill="{c}" font-size="15" font-weight="700" text-anchor="middle">{t}</text>')
        y += h
    p.append(_lines(220, 410, ["Bridge forms where necrotic meets vital tissue"], 14, 16, "#fde68a", "middle"))
    p.append(_panel(432, 48, 368, 256, "ACTION ON TISSUE", "#34d399"))
    st = ["High pH", "Alkaline phosphatase active", "Phosphate set free", "Calcium from BLOOD joins", "Hydroxyapatite"]
    for i, t in enumerate(st):
        yy = 84 + i * 44
        p.append(_box(476, yy, 280, 30, "#34d399", [(t, "#e2e8f0", True)], 14))
        if i < 4:
            p.append(_arrow(616, yy + 30, 616, yy + 43))
    p.append(_panel(432, 316, 368, 118, "WEEPING CANAL", "#38bdf8") + _lines(616, 362, ["Culture negative: antibiotics do not help", "Acidic tissue becomes basic", "Exudate stops, then obturate"], 14, 24, anchor="middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch45_gicset():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="GLASS IONOMER: SETTING REACTION (TPD p561-563; TOP p301-303)")]
    p.append(_panel(20, 48, 385, 262, "ACID ATTACKS THE GLASS") + _panel(415, 48, 385, 262, "SET CEMENT", "#34d399"))
    p.append('<path d="M90 170 L130 110 L200 100 L240 150 L228 220 L160 246 L104 226 Z" fill="#64748b" stroke="#cbd5e1" stroke-width="3"/>' + _lines(166, 168, ["Calcium", "fluoroalumino-", "silicate glass"], 13.5, 18, "#f8fafc", "middle"))
    for i, (t, x, y, c) in enumerate((("Ca", 292, 112, "#38bdf8"), ("Al", 322, 160, "#fbbf24"), ("Na", 292, 208, "#a78bfa"), ("F", 322, 250, "#34d399"))):
        p.append(_arrow(238, 150 + i * 18, x - 20, y, c) + f'<circle cx="{x}" cy="{y}" r="18" fill="{c}"/><text x="{x}" y="{y + 5}" fill="#0b1329" font-size="14" font-weight="700" text-anchor="middle">{t}</text>')
    p.append(_arrow(56, 100, 100, 146, "#f43f5e") + _lines(40, 92, ["H+ from polyacid"], 13.5, 16, "#fda4af") + _lines(212, 294, ["Hydrogen goes in, metal ions and fluoride come out"], 13.5, 16, "#fde68a", "middle"))
    p.append('<rect x="436" y="84" width="343" height="164" rx="8" fill="#1e3a5f"/>')
    for x, y in ((496, 134), (590, 180), (690, 128), (736, 206), (482, 212)):
        p.append(f'<circle cx="{x}" cy="{y}" r="29" fill="#94a3b8"/><path d="M{x - 17} {y - 5} L{x - 4} {y - 18} L{x + 16} {y - 9} L{x + 12} {y + 14} L{x - 12} {y + 15} Z" fill="#475569"/>')
    for x, y in ((544, 108), (640, 220), (640, 110), (546, 228), (764, 150)):
        p.append(f'<circle cx="{x}" cy="{y}" r="8" fill="#34d399"/>')
    p.append(_lines(607, 272, ["Glass cores in silica gel, held by Ca and Al polysalts", "Green dots: free fluoride, ready for release"], 13.5, 21, "#e2e8f0", "middle"))
    p.append(_panel(20, 322, 780, 154, "WHICH CHAIN FORMS WHEN", "#fbbf24"))
    p.append(_arrow(50, 440, 776, 440) + '<rect x="60" y="364" width="300" height="56" rx="8" fill="#38bdf8"/><rect x="300" y="364" width="466" height="56" rx="8" fill="#fbbf24" opacity="0.92"/>')
    p.append(_lines(178, 388, ["CALCIUM first", "fragile, water soluble"], 14, 19, "#0b1329", "middle") + _lines(540, 388, ["ALUMINIUM later", "strong, insoluble, main body"], 14, 19, "#0b1329", "middle") + _lines(60, 462, ["Protect with resin coat"], 13.5, 16, "#7dd3fc") + _lines(766, 462, ["time"], 13.5, 16, "#e2e8f0", "end"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch45_ion():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="ION EXCHANGE AND THE FLUORIDE RESERVOIR (TOP p303-305)")]
    p.append(_panel(20, 48, 385, 386, "ION EXCHANGE LAYER"))
    p.append('<rect x="46" y="84" width="332" height="96" fill="#e0f2fe"/><rect x="46" y="180" width="332" height="50" fill="#34d399"/><rect x="46" y="230" width="332" height="96" fill="#fbbf24"/>')
    p.append(_lines(212, 112, ["GLASS IONOMER"], 15, 16, "#0b1329", "middle") + _lines(212, 211, ["NEW ION ENRICHED LAYER"], 15, 16, "#052e16", "middle") + _lines(212, 306, ["TOOTH"], 15, 16, "#451a03", "middle"))
    p.append(_arrow(110, 128, 110, 176, "#1d4ed8") + _arrow(300, 280, 300, 234, "#b91c1c") + _lines(124, 148, ["acid, Al, F"], 14, 16, "#1d4ed8") + _lines(290, 268, ["Ca, PO4"], 14, 16, "#7f1d1d", "end"))
    p.append(_lines(212, 356, ["Stronger against acid than tooth or cement", "Failure is cohesive, never at the interface", "Condition 10 s, wash, dry lightly"], 14, 24, "#fde68a", "middle"))
    p.append(_panel(415, 48, 385, 386, "FLUORIDE RELEASE", "#38bdf8"))
    p.append('<path d="M460 90 V330 H784" stroke="#cbd5e1" stroke-width="2.5" fill="none"/><path d="M462 104 C480 230 520 282 580 288 L660 290 L668 200 C680 270 700 288 780 290" stroke="#38bdf8" stroke-width="4" fill="none"/><path d="M460 290 H784" stroke="#34d399" stroke-width="2" stroke-dasharray="6,5"/>')
    p.append(_lines(490, 112, ["Generous at first"], 14, 16, "#7dd3fc") + _lines(480, 316, ["about 1 month"], 13.5, 16, "#e2e8f0") + _lines(776, 316, ["steady, 10 ppm"], 13.5, 16, "#6ee7b7", "end") + _arrow(668, 156, 668, 196, "#fbbf24") + _lines(668, 146, ["Topical fluoride recharges"], 13.5, 16, "#fde68a", "middle"))
    p.append(_lines(607, 366, ["Resin coat guards Type II.1 for 1 to 24 hours", "Not for dry mouth patients", "Compomer: low release, not a reservoir"], 14, 24, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _ch46_molar(x, y, s=1.0, cut="", uid="a"):
    """Original molar crown section, 200 x 210 units, with a pulp and an inserted lesion or filling."""
    e = "M20 40 Q56 16 100 40 Q144 16 180 40 Q200 96 178 150 L168 205 H32 L22 150 Q0 96 20 40 Z"
    d = "M38 60 Q66 42 100 60 Q134 42 162 60 Q176 100 158 150 L150 205 H50 L42 150 Q24 100 38 60 Z"
    p = "M66 205 V150 L74 116 L100 140 L126 116 L134 150 V205 Z"
    return (f'<g transform="translate({x},{y}) scale({s})"><clipPath id="c46{uid}"><path d="{e}"/></clipPath><path d="{e}" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2.5"/>'
            f'<path d="{d}" fill="#fbbf24" opacity="0.85"/><path d="{p}" fill="#be123c"/><g clip-path="url(#c46{uid})">{cut}</g></g>')


def _svg_ch46_principles():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="MINIMAL INTERVENTION: FOUR PRINCIPLES (TPD p566-567)")]
    st = [("1. CONTROL", "reduce cariogenic flora", "chlorhexidine", "#f43f5e"), ("2. REMINERALIZE", "early lesions", "white spots heal", "#fbbf24"), ("3. MINIMAL SURGERY", "only if cavitated", "lesion decides shape", "#38bdf8"), ("4. REPAIR", "do not replace", "save the crown", "#34d399")]
    p.append(_panel(20, 48, 780, 176, "CLIMB IN THIS ORDER"))
    for i, (a, b, c, col) in enumerate(st):
        p.append(_box(38 + i * 190, 142 - i * 18, 174, 68, col, [(a, col, True), (b, "#e2e8f0", False), (c, "#cbd5e1", False)], 13.5))
    p.append(_panel(20, 236, 385, 200, "OLD: STANDARD CAVITY") + _panel(415, 236, 385, 200, "NEW: LESION DECIDES", "#34d399"))
    p.append(_ch46_molar(36, 272, 0.74, '<path d="M48 10 H152 V104 H48 Z" fill="#64748b"/>', "o"))
    p.append(_ch46_molar(431, 272, 0.74, '<path d="M88 10 H112 V72 Q100 84 88 72 Z" fill="#38bdf8"/>', "n"))
    p.append(_lines(202, 296, ["Sound tooth cut for", "geometric perfection", "Inert filling", "Disease still active"], 14, 27))
    p.append(_lines(597, 296, ["Only the lesion is cut", "Adhesive filling", "Ion exchange", "Disease controlled first"], 14, 27))
    p.append('</svg>')
    return "".join(p)


def _svg_ch46_sites():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="SITES AND SIZES: MOUNT AND HUME (TPD p567-568)")]
    p.append(_panel(20, 48, 780, 206, "THREE SITES"))
    p.append(_ch46_molar(150, 80, 0.8, "", "s1") + _ch46_molar(312, 80, 0.8, "", "s2"))
    p.append('<circle cx="230" cy="110" r="12" fill="#38bdf8"/><circle cx="311" cy="152" r="12" fill="#f43f5e"/><circle cx="172" cy="220" r="12" fill="#34d399"/>')
    for x, y, t in ((230, 115, "1"), (311, 157, "2"), (172, 225, "3")):
        p.append(f'<text x="{x}" y="{y}" fill="#0b1329" font-size="15" font-weight="700" text-anchor="middle">{t}</text>')
    p.append(_lines(508, 116, ["Site 1: pits and fissures"], 15, 20, "#7dd3fc") + _lines(508, 154, ["Site 2: contact areas"], 15, 20, "#fda4af") + _lines(508, 192, ["Site 3: cervical, exposed root"], 15, 20, "#6ee7b7"))
    p.append(_panel(20, 266, 780, 210, "FIVE SIZES (occlusal examples)", "#fbbf24"))
    cut = ['<path d="M92 24 L100 44 L108 24" fill="none" stroke="#e11d48" stroke-width="6"/>', '<path d="M92 20 H108 L112 72 Q100 82 88 72 Z" fill="#7c2d12"/>', '<path d="M78 10 H122 L130 80 Q100 96 70 80 Z" fill="#7c2d12"/>', '<path d="M56 6 H146 L152 92 Q100 108 50 92 Z" fill="#7c2d12"/><path d="M152 92 L178 134" stroke="#0b1329" stroke-width="5"/>', '<path d="M50 0 H200 V108 Q120 116 50 92 Z" fill="#7c2d12"/>']
    tx = [("0", "No cavity", "Seal, heal"), ("1", "Smallest", "Defect only"), ("2", "Moderate", "Laminate if loaded"), ("3", "Cusp may split", "Protect crown"), ("4", "Cusp lost", "Extensive")]
    for i, c in enumerate(cut):
        x = 48 + i * 154
        p.append(_ch46_molar(x, 296, 0.52, c, "z" + str(i)))
        p.append(_lines(x + 52, 424, ["Size " + tx[i][0]], 15, 16, "#fde68a", "middle") + _lines(x + 52, 444, [tx[i][1], tx[i][2]], 13, 18, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch46_proximal():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="THREE CONSERVATIVE PROXIMAL CAVITIES (TPD p569-570; TOP p318-320)")]
    d = [("TUNNEL", "#38bdf8", '<path d="M124 22 L150 26 L196 96 L186 116 L158 104 Z" fill="#38bdf8"/>', ["Ridge kept intact", "2 to 2.5 mm below ridge", "Enter from the fossa", "Glass ionomer"]),
         ("SLOT OR MINIBOX", "#fbbf24", '<path d="M150 10 H210 V122 H158 Q150 80 150 10 Z" fill="#38bdf8"/>', ["Through the ridge", "Deciduous teeth", "Leave the axial wall", "Glass ionomer or laminate"]),
         ("PROXIMAL APPROACH", "#34d399", '<path d="M206 74 H172 Q158 92 170 114 H206 Z" fill="#38bdf8"/>', ["Ridge not touched", "Adjacent tooth cut or missing", "Leave demineralized ring", "Radiopaque material"])]
    for i, (t, c, cut, l) in enumerate(d):
        x = 20 + i * 263
        p.append(_panel(x, 48, 254, 378, t, c) + _ch46_molar(x + 18, 100, 0.95, cut, "p" + str(i)))
        p.append(_lines(x + 127, 334, l, 14, 24, anchor="middle"))
    p.append(_arrow(142, 80, 164, 118, "#fde68a") + _arrow(462, 80, 462, 116, "#fde68a") + _arrow(794, 189, 748, 189, "#fde68a"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch46_prr():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="PREVENTIVE RESIN RESTORATION AND LAMINATION (TOP p313-318)")]
    g = [("GROUP A", "Round bur 1/2 or less", "Unfilled resin", 10, 34, "#38bdf8"), ("GROUP B", "Size 2 round bur", "Resin with some filler", 18, 56, "#fbbf24"), ("GROUP C", "Larger bur and bevel", "Unfilled, then filled", 30, 78, "#34d399")]
    for i, (t, a, b, w, h, c) in enumerate(g):
        y = 48 + i * 131
        p.append(_panel(20, y, 400, 124, t, c))
        bev = f"L{170 + w} 68 L{170 + w + 12} 58" if i == 2 else f"L{170 + w} 58"
        bl = f"M{170 - w - 12} 58 L{170 - w} 68" if i == 2 else f"M{170 - w} 58"
        yy = y - 24
        p.append(f'<g transform="translate(-58,{yy})"><rect x="92" y="58" width="156" height="42" fill="#f8fafc"/><rect x="92" y="100" width="156" height="36" fill="#fbbf24" opacity="0.85"/>')
        ht = 58 + min(h, 66)
        p.append(f'<path d="{bl} L{170 - w * 0.8} {ht} Q170 {ht + 10} {170 + w * 0.8} {ht} {bev} Z" fill="{c}" stroke="#0b1329" stroke-width="1.5"/></g>')
        p.append(_lines(212, y + 58, [a, b], 14, 26))
    p.append(_panel(432, 48, 368, 388, "LAMINATED RESTORATION", "#a78bfa"))
    p.append(_ch46_molar(502, 82, 1.1, '<path d="M60 0 H140 V62 H60 Z" fill="#93c5fd" stroke="#1d4ed8" stroke-width="2"/><path d="M60 62 H140 V104 H60 Z" fill="#34d399" stroke="#065f46" stroke-width="2"/>', "l"))
    p.append(_lines(612, 136, ["Composite"], 13.5, 16, "#0b1329", "middle") + _lines(612, 178, ["GIC"], 14, 16, "#0b1329", "middle"))
    p.append(_lines(616, 334, ["Composite replaces enamel, at least 2 mm", "Glass ionomer replaces dentin", "Etch both: 37 percent acid, 15 s", "Increments 3 mm or less, 40 s each"], 14, 25, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch46_deep():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="DEEP CARIES: FOUR OPTIONS (AAPD Restorative p2-3)")]
    f = '<path d="M62 0 H138 V{b} H62 Z" fill="{c}"/>'
    k = '<path d="M62 {a} H138 V108 Q100 120 62 108 Z" fill="#7c2d12"/>'
    d = [("COMPLETE", "#f43f5e", f.format(b=112, c="#38bdf8"), ["All caries removed", "One visit", "Most pulp", "exposures"]),
         ("STEPWISE", "#fbbf24", k.format(a=84) + f.format(b=84, c="#e2e8f0"), ["2 steps", "Temporary first", "Success at 5 years", "56 percent"]),
         ("PARTIAL", "#34d399", k.format(a=84) + f.format(b=84, c="#38bdf8"), ["1 step", "Final at once", "Success at 5 years", "80 percent"]),
         ("NO REMOVAL", "#a78bfa", k.format(a=40) + f.format(b=40, c="#38bdf8"), ["Primary molars", "3 to 10 years", "Works only if the", "seal is kept"])]
    for i, (t, c, cut, l) in enumerate(d):
        x = 20 + i * 198
        p.append(_panel(x, 48, 188, 320, t, c) + _ch46_molar(x + 18, 82, 0.76, cut, "d" + str(i)) + _lines(x + 94, 272, l, 14, 23, anchor="middle"))
    p.append('<rect x="70" y="384" width="18" height="18" fill="#7c2d12" stroke="#cbd5e1"/><rect x="262" y="384" width="18" height="18" fill="#e2e8f0"/><rect x="474" y="384" width="18" height="18" fill="#38bdf8"/>')
    p.append(_lines(96, 398, ["Caries left behind"], 14, 16) + _lines(288, 398, ["Temporary filling"], 14, 16) + _lines(500, 398, ["Final restoration"], 14, 16) + _lines(410, 426, ["Leave caries only over a normal pulp or in reversible pulpitis"], 14, 16, "#fde68a", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch47_positions():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="ART: POSITIONS AND INSTRUMENTS (TPD p572-574)")]
    p.append(_panel(20, 48, 385, 262, "SEEN FROM ABOVE, RIGHT-HANDED OPERATOR"))
    p.append('<circle cx="212" cy="196" r="82" fill="#13223e" stroke="#475569" stroke-width="2"/><path d="M212 196 L141 155 A82 82 0 0 1 253 125 Z" fill="#fbbf24" opacity="0.45"/>')
    p.append('<rect x="186" y="206" width="52" height="66" rx="16" fill="#38bdf8"/><circle cx="212" cy="190" r="20" fill="#fcd9b6"/><circle cx="198" cy="98" r="15" fill="#fbbf24"/><circle cx="312" cy="190" r="15" fill="#34d399"/>')
    for x, y, t in ((150, 146, "10"), (261, 120, "1"), (212, 294, "6")):
        p.append(f'<text x="{x - 6 if t == "10" else x}" y="{y}" fill="#e2e8f0" font-size="14" font-weight="700" text-anchor="middle">{t}</text>')
    p.append(_lines(178, 96, ["Operator behind", "the head"], 13.5, 17, "#fde68a", "end") + _lines(334, 188, ["Assistant,", "left side"], 13.5, 17, "#6ee7b7") + _lines(34, 220, ["Eye to tooth", "30 to 35 cm"], 13.5, 18, "#7dd3fc") + _lines(300, 254, ["Head 10 to 15", "cm higher"], 13.5, 18, "#6ee7b7"))
    p.append(_panel(415, 48, 385, 262, "HEAD TILT", "#38bdf8"))
    r = [("Upper right posterior", "behind", "back", "mirror"), ("Upper left posterior", "behind", "back", "direct (palatal)"), ("Lower left posterior", "right rear", "forward", "direct"), ("Lower right posterior", "right rear", "forward", "direct"), ("Upper anterior", "behind", "back", "mirror (lingual)"), ("Lower anterior", "behind", "forward", "direct")]
    for x, t in ((430, "Region"), (576, "Operator"), (648, "Tilt"), (704, "Vision")):
        p.append(_lines(x, 94, [t], 13, 16, "#7dd3fc"))
    for i, (a, b, c, d) in enumerate(r):
        y = 122 + i * 31
        col = "#fde68a" if c == "back" else "#6ee7b7"
        p.append(f'<path d="M428 {y - 19} H788" stroke="#24344f"/>' + _lines(430, y, [a], 13, 16) + _lines(576, y, [b], 13, 16) + _lines(648, y, [c], 13, 16, col) + _lines(704, y, [d], 12.5, 16))
    p.append(_panel(20, 322, 780, 154, "THE TRAY", "#34d399"))
    q = [("HATCHET", "opens enamel"), ("EXCAVATOR", "removes soft dentin"), ("CARVER", "blunt: insert"), ("JELLY", "keeps cement dry"), ("STRIP, WEDGE", "shape proximal wall")]
    sh = ['<path d="M-46 0 H20 L34 -14 V8 L20 6 H-46 Z" fill="#cbd5e1"/>', '<path d="M-46 -3 H18 V3 H-46 Z" fill="#cbd5e1"/><ellipse cx="30" cy="0" rx="14" ry="9" fill="#cbd5e1"/>', '<path d="M-34 -4 H30 L48 0 L30 5 H-34 Z" fill="#cbd5e1"/><circle cx="-36" cy="0" r="9" fill="#cbd5e1"/>', '<rect x="-20" y="-15" width="40" height="30" rx="5" fill="#fde68a"/>', '<rect x="-44" y="-10" width="50" height="20" fill="#7dd3fc"/><path d="M14 10 L46 10 L46 -8 Z" fill="#d97706"/>']
    for i, (a, b) in enumerate(q):
        x = 98 + i * 156
        p.append(f'<g transform="translate({x},378)">{sh[i]}</g>' + _lines(x, 420, [a], 14, 16, "#6ee7b7", "middle") + _lines(x, 440, [b], 13, 16, "#e2e8f0", "middle"))
    p.append(_lines(410, 458, ["sharp: shape"], 13, 16, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch47_steps():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="ART IN SIX FRAMES (TPD p575; TOP p315)")]
    car = '<path d="M78 0 H122 V34 L140 66 Q100 100 60 66 L78 34 Z" fill="#7c2d12"/>'
    hole = '<path d="M66 0 H134 V34 L142 66 Q100 96 58 66 L66 34 Z" fill="#0b1329"/>'
    soft = '<path d="M58 62 Q100 92 142 62 L142 66 Q100 100 58 66 Z" fill="#a16207"/>'
    gic = '<path d="M66 0 H134 V34 L142 66 Q100 96 58 66 L66 34 Z" fill="#e0f2fe"/>'
    d = [("1. OPEN", "Hatchet widens the entrance", car, '<path d="M176 88 L146 124 L136 118 L166 82 Z" fill="#cbd5e1"/>'),
         ("2. EXCAVATE", "Walls clean, floor left alone", hole + soft, '<path d="M182 84 L142 142" stroke="#cbd5e1" stroke-width="6"/><ellipse cx="139" cy="146" rx="10" ry="7" fill="#cbd5e1"/>'),
         ("3. CONDITION", "Wet pellet with cement liquid", hole + soft + '<circle cx="100" cy="52" r="17" fill="#7dd3fc"/>', ''),
         ("4. FILL", "Thick mix, slightly overfilled", gic, '<path d="M96 112 Q127 92 158 112 Q127 126 96 112 Z" fill="#e0f2fe"/>'),
         ("5. PRESS", "Gloved finger with jelly", gic, '<path d="M104 76 V98 Q104 114 127 114 Q150 114 150 98 V76 Z" fill="#a78bfa"/><path d="M106 110 Q127 124 148 110" stroke="#fde68a" stroke-width="4" fill="none"/>'),
         ("6. COAT", "Jelly or varnish; no biting 30 min", gic, '<path d="M94 110 Q112 108 127 116 Q142 108 160 110" stroke="#fde68a" stroke-width="6" fill="none"/>')]
    for i, (t, l, cut, over) in enumerate(d):
        x = 20 + (i % 3) * 263
        y = 48 + (i // 3) * 200
        c = ["#38bdf8", "#fbbf24", "#34d399"][i % 3]
        p.append(_panel(x, y, 254, 192, t, c) + f'<g transform="translate({x + 25},{y + 14}) scale(0.8)">' + _ch46_molar(62, 48, 0.65, cut, "art" + str(i)) + f'<g transform="translate(0,-48)">{over}</g></g>')
        p.append(_lines(x + 127, y + 180, [l], 13.5, 16, "#e2e8f0", "middle"))
    p.append(_lines(410, 470, ["Average life two years; small and medium one surface cavities only"], 14, 16, "#fde68a", "middle"))
    p.append('</svg>')
    return "".join(p)


_SSC_FORMS = {
    "straight": "M10 100 V30 Q10 8 32 14 Q60 28 88 14 Q110 8 110 30 V100 Z",
    "festooned": "M10 92 V30 Q10 8 32 14 Q60 28 88 14 Q110 8 110 30 V92 Q60 116 10 92 Z",
    "contoured": "M16 94 Q-4 62 12 28 Q16 8 34 14 Q60 28 86 14 Q104 8 108 28 Q124 62 104 94 Q60 114 16 94 Z",
}


def _ssc(x, y, s=1.0, kind="contoured", extra=""):
    """Original steel crown form, 120 x 116 units, with a light streak and an optional overlay."""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="{_SSC_FORMS[kind]}" fill="#94a3b8" stroke="#f1f5f9" stroke-width="2.5"/>'
            f'<path d="M26 34 V78" stroke="#f8fafc" stroke-width="6" stroke-linecap="round" opacity="0.6"/>{extra}</g>')


def _svg_ch48_types():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="STAINLESS STEEL CROWNS: TYPES AND ALLOYS (TPD p580-581; TOP p323)")]
    r = [("UNTRIMMED", "straight", "Straight wall, flat edge", "Most work", "Rocky Mountain", "#f43f5e"),
         ("PRETRIMMED", "festooned", "Straight wall, festooned edge", "Contour, trim a little", "Unitek, Denovo", "#fbbf24"),
         ("PRECONTOURED", "contoured", "Curved wall, festooned edge", "Least work", "Ni-Chro Ion, Unitek", "#34d399")]
    for i, (a, k, b, c, d, col) in enumerate(r):
        x = 20 + i * 263
        p.append(_panel(x, 48, 254, 236, a, col) + _ssc(x + 67, 86, 1.0, k))
        p.append(_lines(x + 127, 226, [b, c], 14, 20, "#e2e8f0", "middle") + _lines(x + 127, 268, [d], 14, 18, "#7dd3fc", "middle"))
    p.append(_panel(20, 294, 780, 172, "COMPOSITION"))
    bars = [("18-8 STEEL", 346, [(67, "Iron 67%", "#64748b", "#ffffff"), (18, "Cr 17-19%", "#0ea5e9", "#04131f"), (11, "Ni 10-13%", "#fbbf24", "#1f1300"), (4, "", "#f43f5e", "#ffffff")]),
            ("INCONEL 600", 404, [(76, "Nickel 76% (TPD), 72% (TOP)", "#fbbf24", "#1f1300"), (15, "Cr 14-15%", "#0ea5e9", "#04131f"), (9, "Iron", "#64748b", "#ffffff")])]
    for n, y, seg in bars:
        p.append(_lines(36, y + 22, [n], 14, 16, "#fda4af"))
        x = 150.0
        for w, t, c, tc in seg:
            ww = w * 6.3
            p.append(f'<rect x="{x:.1f}" y="{y}" width="{ww:.1f}" height="34" fill="{c}" stroke="#0b1329" stroke-width="2"/>' + _lines(round(x + ww / 2, 1), y + 22, [t], 13, 16, tc, "middle"))
            x += ww
    p.append(_lines(780, 396, ["Minor elements 4%"], 13, 16, "#fda4af", "end"))
    p.append(_lines(410, 458, ["Harder: more difficult to contour. Bars are drawn to approximate scale."], 13.5, 16, "#cbd5e1", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch48_decision():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="CROWN OR NO CROWN? (TPD p579-580; TOP p324)")]
    p.append(_panel(20, 48, 385, 418, "FOUR GATES", "#fbbf24"))
    g = [("Can the tooth be restored?", "No"), ("Firm, not close to exfoliation?", "No"), ("Half or more of the root present?", "No"), ("Free of nickel allergy?", "No")]
    for i, (a, b) in enumerate(g):
        y = 88 + i * 74
        p.append(_box(36, y, 252, 48, "#fbbf24", [(a, "#fde68a", True)], 14))
        p.append(_arrow(288, y + 24, 322, y + 24, "#f43f5e") + _lines(304, y + 16, [b], 13, 16, "#fda4af", "middle"))
        p.append(_arrow(162, y + 48, 162, y + 74, "#34d399") + _lines(174, y + 66, ["Yes"], 13, 16, "#6ee7b7"))
    p.append('<rect x="322" y="88" width="68" height="270" rx="8" fill="#13223e" stroke="#f43f5e" stroke-width="1.6"/>' + _lines(356, 216, ["DO", "NOT", "CROWN"], 14, 20, "#fda4af", "middle"))
    p.append(_box(36, 384, 252, 62, "#34d399", [("CROWN IF AN INDICATION", "#6ee7b7", True), ("IS PRESENT", "#6ee7b7", True)], 14))
    p.append(_panel(415, 48, 385, 418, "INDICATIONS", "#34d399"))
    r = [("Caries", "3 or more surfaces, past line angles"), ("Rampant or recurrent", "full cover protects"), ("After pulp therapy", "weak and brittle"), ("Enamel defects", "hypoplasia, imperfecta"), ("Bruxism", "restores vertical dimension"), ("Fractured tooth", "temporary cover"), ("Abutment", "prosthesis, space maintainer"), ("Crossbite", "reversed crown, 45 degrees")]
    for i, (a, b) in enumerate(r):
        y = 92 + i * 43
        p.append(f'<circle cx="436" cy="{y + 7}" r="6" fill="#34d399"/>' + _lines(452, y + 4, [a], 14.5, 16, "#6ee7b7") + _lines(452, y + 21, [b], 13.5, 16))
    p.append(_lines(607, 452, ["Bite opening: less than 2 mm"], 14, 16, "#fde68a", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch48_preparation():
    old = "M20 40 Q56 16 100 40 Q144 16 180 40 Q200 96 178 150 L168 205 H32 L22 150 Q0 96 20 40 Z"
    pulp = '<path d="M70 205 V156 L78 128 L100 146 L122 128 L130 156 V205 Z" fill="#be123c"/>'
    shapes = ["M40 70 Q60 48 100 70 Q140 48 160 70 L176 160 L168 205 H32 L24 160 Z",
              "M46 72 Q66 50 100 70 Q134 50 154 72 L185 98 Q188 126 178 150 L168 205 H32 L22 150 Q12 126 15 98 Z",
              "M40 70 Q60 48 100 70 Q140 48 160 70 L164 146 H179 L168 205 H32 L21 146 H36 Z"]
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="TOOTH PREPARATION FOR A STEEL CROWN (TPD p582-585; TOP p326-328)")]
    heads = [("MESIODISTAL VIEW", "#34d399"), ("BUCCOLINGUAL VIEW", "#38bdf8"), ("THE ERROR: LEDGE", "#f43f5e")]
    for i, (h, c) in enumerate(heads):
        x = 20 + i * 263
        p.append(_panel(x, 48, 254, 300, h, c))
        p.append(f'<g transform="translate({x + 27},92)"><path d="{shapes[i]}" fill="#fbbf24" stroke="#f8fafc" stroke-width="2"/>{pulp}<path d="{old}" fill="none" stroke="#e2e8f0" stroke-width="2" stroke-dasharray="6,5"/></g>')
    p.append(_arrow(147, 86, 147, 118, "#7dd3fc") + _arrow(147, 176, 147, 163, "#7dd3fc"))
    p.append('<circle cx="222" cy="250" r="9" fill="none" stroke="#34d399" stroke-width="2.5"/><circle cx="72" cy="250" r="9" fill="none" stroke="#34d399" stroke-width="2.5"/>')
    p.append(_lines(147, 318, ["Slices taper, contact broken", "Feather edge (circles)"], 13.5, 18, "#6ee7b7", "middle"))
    p.append('<circle cx="496" cy="194" r="9" fill="none" stroke="#7dd3fc" stroke-width="2.5"/><circle cx="324" cy="194" r="9" fill="none" stroke="#7dd3fc" stroke-width="2.5"/>')
    p.append(_lines(410, 318, ["Occlusal third only is rounded", "Undercut (circles) kept: retention"], 13.5, 18, "#7dd3fc", "middle"))
    p.append('<circle cx="744" cy="238" r="12" fill="none" stroke="#fb7185" stroke-width="3"/><circle cx="602" cy="238" r="12" fill="none" stroke="#fb7185" stroke-width="3"/>')
    p.append(_lines(673, 318, ["Wrong bur angle leaves a step", "Crown will not seat"], 13.5, 18, "#fda4af", "middle"))
    p.append(_panel(20, 358, 780, 108, "NUMBERS IN THE TWO BOOKS", "#fbbf24"))
    for x, r, c in ((40, ["", "TPD Reference", "TOP Reference"], "#fde68a"), (230, ["Occlusal", "1.0 to 1.5 mm", "1.5 to 2.0 mm"], "#e2e8f0"), (400, ["Taper", "2 to 5 degrees", "10 degrees"], "#e2e8f0"), (580, ["Check", "Wax bite, thin probe", "Explorer passes between"], "#e2e8f0")):
        p.append(_lines(x, 404, r, 14, 22, c))
    p.append(_lines(30, 368, [""], 13, 16))
    p.append('</svg>')
    return "".join(p)


def _svg_ch48_adaptation():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="MARGINS, PLIERS AND SEATING (TPD p586-588; TOP p325-329)")]
    p.append(_panel(20, 48, 780, 176, "GINGIVAL MARGIN DECIDES THE CROWN MARGIN"))
    r = [("SMILE", "Second molar: buccal, lingual", "First molar: lingual", "M-60 -8 Q0 34 60 -8"), ("STRETCHED S", "First molar: buccal", "Lowest at mesiobuccal", "M-60 20 C-30 34 -10 -6 20 -4 S50 2 60 -8"), ("FROWN", "Proximal surface", "All primary molars", "M-60 20 Q0 -22 60 20")]
    for i, (a, b, c, d) in enumerate(r):
        x = 150 + i * 260
        p.append(f'<g transform="translate({x},116)"><path d="{d} V42 H-60 Z" fill="#be123c" opacity="0.7"/><path d="{d}" fill="none" stroke="#fda4af" stroke-width="5"/></g>')
        p.append(_lines(x, 180, [a], 14.5, 16, "#fde68a", "middle") + _lines(x, 198, [b, c], 13, 16, "#e2e8f0", "middle"))
    p.append(_panel(20, 234, 385, 242, "CONTOUR, THEN CRIMP", "#38bdf8"))
    p.append('<path d="M70 300 H150 V420 Q150 440 140 456 H70 Z" fill="#fbbf24" opacity="0.85"/><path d="M176 420 Q160 424 158 456 H236 V420 Z" fill="#be123c" opacity="0.75"/>')
    p.append('<path d="M70 286 H146 Q170 300 172 350 Q172 396 154 436" fill="none" stroke="#e2e8f0" stroke-width="7"/>')
    p.append(_arrow(214, 340, 180, 340, "#7dd3fc") + _lines(220, 336, ["Middle third: No. 114", "belling effect"], 14, 18, "#7dd3fc"))
    p.append(_arrow(214, 396, 172, 408, "#6ee7b7") + _lines(220, 390, ["Gingival third: No. 417", "walk, do not lift"], 14, 18, "#6ee7b7"))
    p.append(_lines(246, 446, ["Margin 1 mm into sulcus"], 13, 18, "#fde68a"))
    p.append(_panel(415, 234, 385, 242, "SEAT LINGUAL TO BUCCAL", "#34d399"))
    p.append('<path d="M500 456 L510 350 Q560 330 606 350 Q640 400 622 456 Z" fill="#fbbf24" opacity="0.85"/>')
    p.append('<g transform="rotate(-14 494 420)"><path d="M494 436 Q478 380 496 334 Q556 306 620 334 Q650 380 630 420" fill="none" stroke="#e2e8f0" stroke-width="7"/></g>')
    p.append('<path d="M600 290 Q664 312 660 372" fill="none" stroke="#6ee7b7" stroke-width="3"/>' + _arrow(661, 360, 658, 390, "#6ee7b7"))
    p.append(_lines(436, 416, ["Lingual"], 14, 18, "#7dd3fc") + _lines(652, 420, ["Buccal bulge"], 14, 18, "#7dd3fc") + _lines(680, 296, ["Rolls over the", "bulge and", "snaps"], 14, 18, "#6ee7b7"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch48_hall():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="HALL TECHNIQUE IN SIX STAGES (TPD p582)")]
    car = '<path d="M150 30 H190 V96 Q160 104 146 76 Z" fill="#7c2d12"/>'
    cem = '<path d="M14 30 Q56 6 100 30 Q144 6 186 30 Q208 96 186 152" fill="none" stroke="#e0f2fe" stroke-width="9"/>'
    d = [("1. SIZE", "Smallest that covers all surfaces", -52, False), ("2. FILL", "Dry crown, glass ionomer", -52, True), ("3. LOCATE, SEAT", "Finger pressure, then bite", -26, True), ("4. WIPE", "Cotton roll takes the excess", 0, True), ("5. SEAT FURTHER", "Firm bite 2 to 3 minutes", 0, True), ("6. CLEAN", "Scaler, then floss contacts", 0, True)]
    for i, (t, l, dy, filled) in enumerate(d):
        x = 20 + (i % 3) * 263
        y = 48 + (i // 3) * 198
        c = ["#38bdf8", "#fbbf24", "#34d399"][i % 3]
        p.append(_panel(x, y, 254, 190, t, c) + _ch46_molar(x + 82, y + 72, 0.45, car, "hall" + str(i)))
        shell = "M8 152 Q-12 92 14 34 Q56 4 100 28 Q144 4 186 34 Q212 92 192 152"
        fill = "#e0f2fe" if filled and dy < 0 else "none"
        p.append(f'<g transform="translate({x + 82},{y + 72 + dy * 0.6:.1f}) scale(0.45)"><path d="{shell}" fill="{fill}" fill-opacity="0.35" stroke="#cbd5e1" stroke-width="13"/></g>')
        p.append(_lines(x + 127, y + 180, [l], 13.5, 16, "#e2e8f0", "middle"))
    p.append(_arrow(660, 118, 660, 138, "#6ee7b7") + _arrow(397, 288, 397, 308, "#fbbf24"))
    p.append('<rect x="58" y="330" width="34" height="18" rx="9" fill="#f8fafc"/><rect x="196" y="330" width="34" height="18" rx="9" fill="#f8fafc"/><path d="M620 300 Q610 340 622 376" stroke="#6ee7b7" stroke-width="3" fill="none"/>')
    p.append(_lines(410, 462, ["Separators first. No anesthesia, no caries removal, no cutting: brown caries stays sealed in."], 14, 16, "#fde68a", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch48_modifications():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="CHANGING THE CROWN, AND THE LOST CROWN (TPD p590-591; TOP p331-332)")]
    dots = "".join(f'<circle cx="60" cy="{y}" r="3.5" fill="#f43f5e"/>' for y in (38, 56, 74, 92))
    r = [("OVERSIZED CROWN", "Cut, overlap, spot weld", '<path d="M50 22 H72 V106 H50 Z" fill="#475569" stroke="#f1f5f9" stroke-width="1.5"/>' + dots, "#38bdf8"),
         ("UNDERSIZED CROWN", "Add 0.004 inch band, solder", '<path d="M44 20 H76 V107 H44 Z" fill="#fbbf24" stroke="#1f1300" stroke-width="1.5"/>', "#fbbf24"),
         ("OPEN-FACE CROWN", "Labial window, composite", '<path d="M26 36 Q60 46 94 36 Q104 62 92 84 Q60 98 28 84 Q16 62 26 36 Z" fill="#f8fafc" stroke="#475569" stroke-width="2"/>', "#34d399")]
    for i, (a, b, ex, c) in enumerate(r):
        x = 20 + i * 263
        p.append(_panel(x, 48, 254, 180, a, c) + _ssc(x + 67, 82, 1.0, "contoured", ex) + _lines(x + 127, 216, [b], 14, 16, "#e2e8f0", "middle"))
    p.append(_panel(20, 238, 780, 238, "CROWN SLIPS INTO THE THROAT", "#f43f5e"))
    p.append(_box(40, 280, 200, 62, "#f43f5e", [("Hold child upside down,", "#fda4af", True), ("try to remove it", "#fda4af", True)], 14))
    p.append(_arrow(240, 311, 300, 311) + _lines(270, 302, ["Fails"], 13, 16, "#cbd5e1", "middle"))
    p.append(_box(300, 280, 200, 62, "#fbbf24", [("Immediate chest", "#fde68a", True), ("radiograph", "#fde68a", True)], 14))
    p.append(_arrow(500, 300, 566, 290) + _box(566, 266, 214, 52, "#f43f5e", [("In bronchus or lung", "#fda4af", True), ("Bronchoscopy", "#e2e8f0", False)], 14))
    p.append(_arrow(500, 322, 566, 350) + _box(566, 330, 214, 52, "#34d399", [("Not in the chest: swallowed", "#6ee7b7", True), ("Passes in 5 to 10 days", "#e2e8f0", False)], 14))
    p.append(_lines(410, 416, ["Prevent it: rubber dam until cementation, floss tied to the crown, child upright.", "Other complications: interproximal ledge, crown tilt, poor margins."], 14, 24, "#e2e8f0", "middle"))
    p.append(_lines(410, 464, ["For a choking child follow current basic life support (extra)."], 13, 16, "#94a3b8", "middle"))
    p.append('</svg>')
    return "".join(p)



_INC = "M24 8 Q60 -2 96 8 Q108 52 98 92 Q88 116 82 122 H38 Q32 116 22 92 Q12 52 24 8 Z"


def _inc_front(x, y, s=1.0, fill="#f8fafc", extra="", stroke="#cbd5e1"):
    """Original front view of a primary incisor crown, incisal edge up, 120 x 124 units."""
    return f'<g transform="translate({x},{y}) scale({s})"><path d="{_INC}" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>{extra}</g>'


def _svg_ch49_steel():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="STEEL CROWNS FOR PRIMARY ANTERIOR TEETH (TPD p596-600)")]
    win = '<path d="M34 20 Q60 12 86 20 Q94 54 86 86 Q60 98 34 86 Q26 54 34 20 Z" fill="#f8fafc" stroke="#475569" stroke-width="2"/>'
    r = [("PLAIN", "#94a3b8", "", ["Strongest, cheapest", "Silver look"], "#38bdf8"), ("OPEN FACE", "#94a3b8", win, ["Window cut after cementing", "Maxillary canines"], "#fbbf24"), ("PREVENEERED", "#f1f5f9", '<path d="M38 122 H82 L88 114 H32 Z" fill="#94a3b8"/>', ["Facing bonded in factory", "Breaks if crimped"], "#34d399")]
    for i, (a, f, ex, b, c) in enumerate(r):
        x = 20 + i * 172
        p.append(_panel(x, 48, 164, 238, a, c) + _inc_front(x + 28, 90, 0.9, f, ex) + _lines(x + 82, 238, b, 12.5, 20, "#e2e8f0", "middle"))
    p.append(_panel(536, 48, 264, 238, "REDUCTION, SIDE VIEW", "#f43f5e"))
    p.append('<path d="M660 88 Q700 130 704 184 Q704 210 690 226 H626 Q612 210 616 184 Q626 130 646 88 Z" fill="none" stroke="#e2e8f0" stroke-width="2" stroke-dasharray="6,5"/>')
    p.append('<path d="M658 108 Q682 140 686 184 Q690 210 690 226 H626 Q622 200 626 176 Q636 136 650 108 Z" fill="#fbbf24"/><path d="M652 226 Q650 180 656 156 Q664 180 664 226 Z" fill="#be123c"/>')
    p.append(_arrow(728, 170, 698, 170, "#7dd3fc") + _lines(732, 158, ["Facial", "1 mm"], 14, 18, "#7dd3fc") + _arrow(592, 170, 620, 170, "#6ee7b7") + _lines(588, 158, ["Lingual", "0.5 mm"], 14, 18, "#6ee7b7", "end"))
    p.append(_lines(668, 262, ["Feather edge at the gingiva"], 13.5, 18, "#fde68a", "middle"))
    p.append(_panel(20, 298, 780, 168, "NAMES TO KNOW"))
    q = [("CHENG", ["1987", "Mesh-based", "composite"]), ("DURA", ["Crimped on", "both sides", "Knife edge"]), ("KINDER KROWNS", ["IncisaLock", "Pedo 1 white", "Pedo 2 natural"]), ("PEDO PEARLS", ["Coated aluminum", "Either side", "Soft"])]
    for i, (a, b) in enumerate(q):
        x = 116 + i * 196
        p.append(f'<rect x="{x - 90}" y="334" width="180" height="118" rx="8" fill="#13223e" stroke="#475569"/>' + _lines(x, 358, [a], 14, 16, "#fde68a", "middle") + _lines(x, 384, b, 14, 21, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch49_strip():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="STRIP CROWN IN SIX FRAMES (TPD p603)")]
    stump = '<path d="M36 34 Q60 26 84 34 L92 92 Q88 116 82 122 H38 Q32 116 28 92 Z" fill="#fbbf24"/>'
    vent = '<circle cx="32" cy="16" r="5" fill="#0b1329" stroke="#fb7185" stroke-width="2"/><circle cx="88" cy="16" r="5" fill="#0b1329" stroke="#fb7185" stroke-width="2"/>'
    form = f'<path d="{_INC}" fill="#7dd3fc" fill-opacity="0.18" stroke="#7dd3fc" stroke-width="3"/>'
    comp = f'<path d="{_INC}" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    d = [("1. PREPARE", "Incisal, mesial, distal", f'<path d="{_INC}" fill="none" stroke="#e2e8f0" stroke-width="2" stroke-dasharray="6,5"/>' + stump),
         ("2. TRIM AND VENT", "Curved scissors; two holes", form + vent),
         ("3. FILL", "Composite, hollow center", comp + '<path d="M42 122 Q44 56 60 50 Q76 56 78 122 Z" fill="#0b1329"/>' + form + vent),
         ("4. ETCH AND BOND", "1 minute; cure bond 15 s", stump + '<path d="M36 34 Q60 26 84 34 L92 92" fill="none" stroke="#a78bfa" stroke-width="6"/><path d="M36 34 L28 92" stroke="#a78bfa" stroke-width="6"/>'),
         ("5. SEAT AND CURE", "1 minute, labial and palatal", comp + form + vent + '<path d="M128 40 L172 26 V74 Z" fill="#38bdf8" opacity="0.75"/>'),
         ("6. STRIP AND POLISH", "Probe under the edge", comp + '<path d="M104 116 Q130 92 124 50" fill="none" stroke="#7dd3fc" stroke-width="3"/><path d="M96 120 L150 104" stroke="#cbd5e1" stroke-width="5"/>')]
    for i, (t, l, g) in enumerate(d):
        x = 20 + (i % 3) * 263
        y = 48 + (i // 3) * 198
        c = ["#38bdf8", "#fbbf24", "#34d399"][i % 3]
        p.append(_panel(x, y, 254, 190, t, c) + f'<g transform="translate({x + 67},{y + 38})">{g}</g>' + _lines(x + 127, y + 180, [l], 13.5, 16, "#e2e8f0", "middle"))
    p.append(_lines(410, 462, ["Keep it dry: saliva spoils the bond, blood changes the color. 80 percent retained at 3 years (AAPD p8)."], 14, 16, "#fde68a", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch49_new():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="SHELL CROWNS AND NEWER MATERIALS (TPD p602-604; AAPD p9)")]
    p.append(_panel(20, 48, 780, 200, "SHELL CROWN: MADE ON A CAST"))
    cast = '<path d="M-54 60 H54 V38 H-54 Z" fill="#a8a29e"/>'
    teeth = "".join(f'<path d="M{x} 38 L{x + 4} 6 Q{x + 11} 0 {x + 18} 6 L{x + 22} 38 Z" fill="{{c}}" stroke="#475569"/>' for x in (-48, -23, 2, 27))
    st = [("1. IMPRESSION", "Excavate, pour cast", cast + teeth.format(c="#d6d3d1")), ("2. BUILD UP", "Composite on cast", cast + teeth.format(c="#f8fafc")), ("3. POSITIONER", "Silicone over shells", cast + teeth.format(c="#f8fafc") + '<path d="M-58 34 V-2 Q0 -22 58 -2 V34 H50 V8 Q0 -8 -50 8 V34 Z" fill="#a78bfa"/>'), ("4. CEMENT", "Seat all in the mouth", '<path d="M-54 60 H54 V38 H-54 Z" fill="#be123c"/>' + teeth.format(c="#f8fafc") + '<path d="M-58 24 V-12 Q0 -32 58 -12 V24 H50 V-2 Q0 -18 -50 -2 V24 Z" fill="#a78bfa" opacity="0.8"/>')]
    for i, (a, b, g) in enumerate(st):
        x = 118 + i * 195
        p.append(f'<g transform="translate({x},122)">{g}</g>' + _lines(x, 210, [a], 14, 16, "#fde68a", "middle") + _lines(x, 230, [b], 13.5, 16, "#e2e8f0", "middle"))
        if i < 3:
            p.append(_arrow(x + 72, 150, x + 122, 150))
    p.append(_panel(20, 258, 385, 208, "ARTGLASS", "#fbbf24"))
    x = 40.0
    for w, t, c, tc in ((55, "Microglass 55%", "#38bdf8", "#04131f"), (20, "Silica 20%", "#fbbf24", "#1f1300"), (25, "Matrix", "#64748b", "#ffffff")):
        ww = w * 3.45
        p.append(f'<rect x="{x:.1f}" y="298" width="{ww:.1f}" height="36" fill="{c}" stroke="#0b1329" stroke-width="2"/>' + _lines(round(x + ww / 2, 1), 321, [t], 12.5 if w == 20 else 13.5, 16, tc, "middle"))
        x += ww
    p.append(_lines(40, 364, ["Cross-linked methacrylate: polymer glass", "Wears like enamel", "Over 50% stronger in flexure than porcelain", "Repaired in the mouth; Vita shades"], 14, 25))
    p.append(_panel(415, 258, 385, 208, "ZIRCONIA: SURVIVAL", "#34d399"))
    for i, (a, v) in enumerate((("12 months", 93), ("24 months", 85), ("36 months", 76))):
        y = 298 + i * 36
        p.append(_lines(435, y + 18, [a], 14, 16) + f'<rect x="520" y="{y}" width="{v * 2.1:.0f}" height="26" rx="4" fill="#34d399"/>' + _lines(530 + v * 2.1, y + 18, [f"{v}%"], 14, 16, "#6ee7b7"))
    p.append(_lines(607, 426, ["Reduce 1.5 to 2 mm, feather margin", "The crown cannot be adjusted"], 14, 22, "#fde68a", "middle"))
    p.append('</svg>')
    return "".join(p)



def _svg_ch50_anterior():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="PULP CAVITIES OF PRIMARY ANTERIOR TEETH (TPD p609-611)")]
    tooth = '<path d="M-46 0 Q-50 44 -30 78 Q-26 170 {t} 238 Q30 170 32 78 Q50 44 46 0 Q0 -10 -46 0 Z" fill="#f1f5f9" stroke="#94a3b8" stroke-width="2"/><path d="M-36 14 Q-38 46 -24 80 Q-20 166 {t} 232 Q24 166 26 80 Q38 46 36 14 Q0 6 -36 14 Z" fill="#d6b97b"/>'
    canine = '<path d="M-46 24 Q-24 14 0 -14 Q24 14 46 24 Q50 50 32 78 Q32 180 26 262 Q-14 200 -30 78 Q-50 50 -46 24 Z" fill="#f1f5f9" stroke="#94a3b8" stroke-width="2"/><path d="M-36 32 Q-18 24 0 2 Q18 24 36 32 Q38 52 26 80 Q28 176 24 254 Q-8 196 -24 80 Q-38 52 -36 32 Z" fill="#d6b97b"/>'
    plain = '<path d="M-26 30 Q-13 24 -9 32 Q0 22 9 32 Q13 24 26 30 Q20 62 14 90 Q12 160 4 232 H-4 Q-12 160 -14 90 Q-20 62 -26 30 Z" fill="#e11d48"/>'
    waist = '<path d="M-24 30 Q0 22 24 30 Q22 62 5 80 Q13 92 11 120 Q8 180 4 232 H-4 Q-8 180 -11 120 Q-13 92 -5 80 Q-22 62 -24 30 Z" fill="#e11d48"/>'
    even = '<path d="M-22 30 Q0 22 22 30 Q18 64 12 92 Q10 160 4 232 H-4 Q-10 160 -12 92 Q-18 64 -22 30 Z" fill="#e11d48"/>'
    can = '<path d="M-20 48 Q-8 36 0 20 Q8 36 20 48 Q18 82 14 110 Q18 180 24 252 Q0 190 -12 110 Q-18 82 -20 48 Z" fill="#e11d48"/>'
    r = [("MAXILLARY CENTRAL", tooth.format(t=0) + plain, ["Three small projections", "No constriction"], "#38bdf8"),
         ("MANDIBULAR CENTRAL", tooth.format(t=0) + waist, ["Definite constriction", "at chamber and canal"], "#fbbf24"),
         ("MANDIBULAR LATERAL", tooth.format(t=0) + even, ["No constriction", "Follows outer form"], "#34d399"),
         ("CANINE", canine + can, ["Longest canal", "Apex curves distally"], "#a78bfa")]
    for i, (a, g, b, c) in enumerate(r):
        x = 20 + i * 197
        p.append(_panel(x, 48, 189, 352, a, c) + f'<g transform="translate({x + 94},96) scale(0.88)">{g}</g>' + _lines(x + 94, 364, b, 13.5, 20, "#e2e8f0", "middle"))
    p.append(_lines(410, 428, ["Incisor chamber: fan-shaped from the front, wedge-shaped from the side.", "The canal is oval and wide, with no clear apical constriction."], 14, 24, "#fde68a", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch50_molars():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="PULP OF PRIMARY MOLARS (TPD p611-614)")]
    p.append(_panel(20, 48, 400, 426, "MANDIBULAR PRIMARY MOLAR IN SECTION"))
    p.append('<path d="M122 150 Q134 118 166 124 Q190 112 216 126 Q248 112 284 126 Q306 128 312 152 Q320 196 300 222 Q330 300 338 396 Q322 402 314 388 Q288 290 218 256 Q148 290 122 388 Q114 402 98 396 Q106 300 136 222 Q114 196 122 150 Z" fill="#f1f5f9" stroke="#94a3b8" stroke-width="2"/>')
    p.append('<path d="M134 160 Q146 136 170 142 Q194 132 216 144 Q248 132 282 142 Q298 146 302 164 Q306 196 292 220 Q322 300 332 390 Q290 278 218 244 Q146 278 104 390 Q114 300 144 220 Q128 196 134 160 Z" fill="#d6b97b"/>')
    p.append('<path d="M156 154 Q166 176 188 182 Q216 170 240 184 Q262 176 276 160 Q282 194 276 218 Q306 300 328 388 Q276 268 246 226 H190 Q160 268 108 388 Q130 300 160 218 Q152 194 156 154 Z" fill="#e11d48"/>')
    p.append(_arrow(96, 112, 152, 148, "#7dd3fc") + _lines(34, 92, ["Mesial horn: as little", "as 2 mm to surface"], 13.5, 17, "#7dd3fc"))
    p.append(_arrow(218, 330, 218, 262, "#fbbf24") + _lines(218, 348, ["Low furcation:", "perforation risk"], 13.5, 18, "#fde68a", "middle"))
    p.append(_lines(220, 430, ["As many horns as cusps. Thin walls.", "Canals irregular, ribbon-like, divergent."], 14, 22, "#e2e8f0", "middle"))
    p.append(_panel(432, 48, 368, 178, "PULP HORNS AND CANALS", "#38bdf8"))
    for i, (a, b) in enumerate((("Maxillary first", "3 horns, 3 canals"), ("Maxillary second", "A horn for each cusp"), ("Mandibular first", "4 horns, 3 canals"), ("Mandibular second", "5 horns, 3 canals"))):
        p.append(_lines(450, 104 + i * 32, [a], 14, 16, "#fde68a") + _lines(610, 104 + i * 32, [b], 14, 16))
    p.append(_panel(432, 238, 368, 236, "MESIAL CANALS OF MANDIBULAR MOLARS", "#34d399"))
    p.append('<path d="M500 280 Q492 340 520 372 L522 408 M548 280 Q556 340 528 372 L526 408 M506 332 Q524 340 542 332" fill="none" stroke="#fb7185" stroke-width="7" stroke-linecap="round"/>')
    p.append('<path d="M690 280 H728 L722 334 Q742 366 738 408 H728 Q728 372 709 346 Q690 372 690 408 H680 Q676 366 696 334 Z" fill="#fb7185"/>')
    p.append(_lines(524, 434, ["First molar:", "join near apex"], 14, 20, "#e2e8f0", "middle") + _lines(709, 434, ["Second molar:", "divide near apex"], 14, 20, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch51_zones():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="ZONES OF THE DENTAL PULP (TOP p336-337; TPD p616)")]
    z = [(20, 130, "#a78b5a", "DENTIN", ["Unyielding", "wall"]), (150, 90, "#38bdf8", "ODONTOBLASTS", ["Predentin", "matrix"]), (240, 150, "#64748b", "ZONE OF WEIL", ["Cell free", "Free nerve endings"]), (390, 170, "#f59e0b", "CELL RICH ZONE", ["Reserve cells", "Fibroblasts"]), (560, 240, "#be123c", "CENTRAL PULP", ["Loose stroma", "Large nerves, vessels"])]
    for x, w, c, a, b in z:
        p.append(f'<rect x="{x}" y="78" width="{w}" height="180" fill="{c}" fill-opacity="0.38" stroke="{c}" stroke-width="1.5"/>')
        p.append(_lines(x + w / 2, 66, [a], 11, 14, "#fde68a", "middle") + _lines(x + w / 2, 282, b, 12.5, 18, "#e2e8f0", "middle"))
    p.append("".join(f'<path d="M22 {y} H150" stroke="#e7d3a1" stroke-width="1"/>' for y in range(92, 256, 16)))
    p.append("".join(f'<rect x="162" y="{y}" width="62" height="20" rx="9" fill="#7dd3fc"/><circle cx="210" cy="{y + 10}" r="5" fill="#0c4a6e"/>' for y in range(84, 250, 25)))
    p.append("".join(f'<circle cx="{404 + (i * 37) % 146}" cy="{94 + (i * 53) % 152}" r="6" fill="#fde68a"/>' for i in range(22)))
    p.append('<path d="M800 120 H620 Q500 122 380 108 Q300 104 250 98 M620 120 Q480 150 260 146 M800 214 H640 Q480 214 256 190" fill="none" stroke="#fde047" stroke-width="3"/>')
    p.append('<path d="M800 168 H600 Q440 172 330 160 Q282 164 330 176 Q440 186 600 182 H800" fill="none" stroke="#fb7185" stroke-width="4"/>')
    p.append(_lines(790, 112, ["Nerve"], 12, 14, "#fde047", "end") + _lines(790, 200, ["Vessel"], 12, 14, "#fda4af", "end"))
    p.append(_panel(20, 326, 780, 138, "LIFE OF A PRIMARY PULP: AVERAGE 8.3 YEARS", "#34d399"))
    for x, w, a, b, c in ((40, 150, "GROWTH", "1 year", "#38bdf8"), (190, 240, "MATURATION", "3 years", "#34d399"), (430, 350, "REGRESSION", "3 to 6 years", "#f59e0b")):
        p.append(f'<rect x="{x}" y="362" width="{w}" height="46" fill="{c}" fill-opacity="0.35" stroke="{c}"/>' + _lines(x + w / 2, 382, [a, b], 13, 18, "#f8fafc", "middle"))
    p.append(_lines(115, 434, ["Crown and roots form"], 12, 14, "#e2e8f0", "middle") + _lines(310, 434, ["Root complete to resorption"], 12, 14, "#e2e8f0", "middle") + _lines(605, 434, ["Resorption to exfoliation"], 12, 14, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch51_diseases():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="COURSE OF PULP DISEASE (TPD p617-618; TOP p337-338)")]
    p.append(_box(20, 60, 190, 74, "#94a3b8", [("IRRITANT", "#fda4af", True), ("Bacterial, mechanical,", "#e2e8f0", False), ("thermal, chemical", "#e2e8f0", False)], 13))
    p.append(_box(270, 60, 220, 74, "#34d399", [("REVERSIBLE PULPITIS", "#6ee7b7", True), ("Sharp, stops at once", "#e2e8f0", False), ("Never spontaneous", "#e2e8f0", False)], 13))
    p.append(_box(560, 60, 240, 74, "#fbbf24", [("IRREVERSIBLE PULPITIS", "#fde68a", True), ("Lingers, spontaneous", "#e2e8f0", False), ("Worse on lying down", "#e2e8f0", False)], 13))
    p.append(_arrow(210, 97, 268, 97) + _arrow(490, 97, 558, 97))
    p.append(_box(270, 164, 220, 40, "#34d399", [("Remove cause: heals", "#6ee7b7", True)], 13) + _arrow(380, 134, 380, 162, "#34d399"))
    p.append(_box(560, 178, 112, 62, "#f43f5e", [("SYMPTOMATIC", "#fda4af", True), ("Exudate held", "#e2e8f0", False)], 12.5))
    p.append(_box(684, 178, 116, 62, "#a78bfa", [("ASYMPTOMATIC", "#ddd6fe", True), ("Exudate vented", "#e2e8f0", False)], 12.5))
    p.append(_arrow(616, 134, 616, 176) + _arrow(742, 134, 742, 176))
    p.append(_box(560, 282, 240, 62, "#94a3b8", [("NECROSIS", "#fda4af", True), ("No pain unless ligament involved", "#e2e8f0", False)], 13))
    p.append(_arrow(616, 240, 616, 280) + _arrow(742, 240, 742, 280))
    p.append(_box(560, 392, 240, 62, "#f43f5e", [("PERIAPICAL LESION", "#fda4af", True), ("Tender to percussion", "#e2e8f0", False)], 13) + _arrow(680, 344, 680, 390))
    crown = '<path d="M0 60 Q-6 20 14 6 Q40 -6 60 8 Q82 -6 106 6 Q126 20 120 60 Q124 84 108 100 Q116 140 112 176 Q92 150 84 116 H36 Q28 150 8 176 Q4 140 12 100 Q-4 84 0 60 Z" fill="#d6b97b" stroke="#f1f5f9" stroke-width="5"/>'
    p.append(_panel(20, 222, 250, 258, "PULP POLYP", "#a78bfa"))
    p.append('<g transform="translate(84,276)">' + crown + '<path d="M24 -8 H96 L82 58 H38 Z" fill="#101a33"/><path d="M38 100 Q34 60 42 48 Q14 34 20 8 Q32 -18 58 -14 Q92 -18 100 10 Q102 36 78 48 Q86 60 82 100 Q92 130 104 162 Q84 132 74 112 H46 Q36 132 16 162 Q28 130 38 100 Z" fill="#fb7185" stroke="#be123c" stroke-width="2"/></g>')
    p.append(_lines(145, 470, ["Grows out of an open cavity"], 13, 16, "#e2e8f0", "middle"))
    p.append(_panel(286, 222, 250, 258, "INTERNAL RESORPTION", "#f43f5e"))
    p.append('<g transform="translate(350,276)">' + crown + '<path d="M32 40 Q40 52 60 48 Q80 52 88 40 Q92 70 84 100 Q94 130 104 162 Q84 132 74 108 H46 Q36 132 16 162 Q26 130 36 100 Q28 70 32 40 Z" fill="#e11d48"/><ellipse cx="86" cy="50" rx="28" ry="26" fill="#fb7185"/></g>')
    p.append(_lines(411, 470, ["Pink tooth: pulp shows through"], 13, 16, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch51_periapical():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="SIX PERIAPICAL LESIONS (TPD p619-620)")]
    root = '<path d="M-26 0 H26 Q24 60 0 100 Q-24 60 -26 0 Z" fill="#d6b97b" stroke="#f1f5f9" stroke-width="2"/><path d="M-6 0 H6 L1 98 H-1 Z" fill="#475569"/>'
    lig = '<path d="M-31 0 Q-28 64 0 106 Q28 64 31 0" fill="none" stroke="{c}" stroke-width="{w}"/>'
    d = [("ACUTE APICAL PERIODONTITIS", lig.format(c="#fb7185", w=8), "", ["Percussion positive", "Ligament may be widened"], "#f43f5e"),
         ("ACUTE ABSCESS", lig.format(c="#fb7185", w=5) + '<ellipse cx="0" cy="112" rx="34" ry="22" fill="#fde047" stroke="#f43f5e" stroke-width="3"/>', "", ["Rapid pain, pus, swelling", "Nonvital"], "#f43f5e"),
         ("CHRONIC ABSCESS", lig.format(c="#94a3b8", w=3) + '<ellipse cx="0" cy="110" rx="28" ry="20" fill="#0b1329" stroke="#fbbf24" stroke-width="2"/><path d="M26 108 Q60 96 88 62" fill="none" stroke="#fde047" stroke-width="6"/><circle cx="90" cy="60" r="6" fill="#fde047"/>', "", ["Sinus tract drains", "Painless"], "#fbbf24"),
         ("CONDENSING OSTEITIS", '<ellipse cx="0" cy="92" rx="62" ry="40" fill="#f8fafc" fill-opacity="0.75"/>' + lig.format(c="#0b1329", w=3), "", ["Radiopaque", "Low-grade irritation"], "#38bdf8"),
         ("GRANULOMA", lig.format(c="#94a3b8", w=3) + '<ellipse cx="0" cy="110" rx="30" ry="22" fill="#fb7185" fill-opacity="0.6"/>', "", ["Granulation tissue", "Lamina dura lost"], "#34d399"),
         ("RADICULAR CYST", lig.format(c="#94a3b8", w=3) + '<ellipse cx="0" cy="114" rx="38" ry="26" fill="#0b1329" stroke="#f8fafc" stroke-width="4"/><ellipse cx="0" cy="114" rx="32" ry="20" fill="none" stroke="#a78bfa" stroke-width="3" stroke-dasharray="4,3"/>', "", ["Thin radiopaque border", "Rests of Malassez"], "#a78bfa")]
    for i, (a, g, _, b, c) in enumerate(d):
        x = 20 + (i % 3) * 263
        y = 48 + (i // 3) * 222
        p.append(_panel(x, y, 254, 214, a, c) + f'<rect x="{x + 12}" y="{y + 34}" width="230" height="132" rx="6" fill="#334155"/>' + f'<g transform="translate({x + 127},{y + 36}) scale(0.9)">{g}{root}</g>' + _lines(x + 127, y + 184, b, 13, 18, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch51_diagnosis():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="FROM PAIN TO DIAGNOSIS (TPD p620-621; TOP p338-339)")]
    p.append(_box(310, 52, 200, 44, "#f43f5e", [("PAIN IN A TOOTH", "#fda4af", True)], 14))
    p.append('<path d="M410 96 V112 M210 112 H610" stroke="#94a3b8" stroke-width="2" fill="none"/>' + _arrow(210, 112, 210, 130) + _arrow(610, 112, 610, 130))
    p.append(_box(90, 130, 240, 50, "#38bdf8", [("PROVOKED", "#7dd3fc", True), ("Hot, cold, sweet, touch", "#e2e8f0", False)], 13))
    p.append(_box(490, 130, 240, 50, "#fbbf24", [("SPONTANEOUS", "#fde68a", True), ("Throbbing, wakes the child", "#e2e8f0", False)], 13))
    p.append(_arrow(150, 180, 150, 208) + _arrow(280, 180, 330, 208) + _arrow(610, 180, 560, 208))
    p.append(_box(40, 208, 220, 62, "#34d399", [("Stops with the stimulus", "#e2e8f0", False), ("REVERSIBLE", "#6ee7b7", True)], 14))
    p.append(_box(300, 208, 400, 62, "#f43f5e", [("Lingers, or comes by itself", "#e2e8f0", False), ("IRREVERSIBLE", "#fda4af", True)], 14))
    p.append(_panel(20, 292, 250, 182, "BLEEDING AT EXPOSURE"))
    p.append('<circle cx="56" cy="350" r="17" fill="#fb7185"/><circle cx="56" cy="414" r="17" fill="#7f1d1d" stroke="#fca5a5"/>' + _lines(86, 346, ["Light red, stops easily:", "coronal pulp only"], 13.5, 18) + _lines(86, 410, ["Deep red:", "into the root canals"], 13.5, 18))
    p.append(_panel(282, 292, 256, 182, "MOBILITY GRADES", "#fbbf24"))
    for i, (g, t) in enumerate((("0", "below 0.2 mm"), ("1", "0.2 to 1 mm"), ("2", "1 to 2 mm"), ("3", "over 2 mm and vertical"))):
        p.append(_lines(304, 346 + i * 32, [g], 15, 16, "#fde68a") + _lines(332, 346 + i * 32, [t], 14, 16))
    p.append(_panel(550, 292, 250, 182, "QUALITY OF PAIN", "#38bdf8"))
    for i, (g, t) in enumerate((("Dull, aching", "bone"), ("Throbbing", "vessel"), ("Stabbing", "nerve, pulp"), ("On bending", "pulp or sinus"))):
        p.append(_lines(568, 346 + i * 32, [g], 14, 16, "#7dd3fc") + _lines(682, 346 + i * 32, [t], 14, 16))
    p.append('</svg>')
    return "".join(p)


def _svg_ch52_thermal():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="PULP TESTS AND THERMAL RESPONSE (TPD p623-625)")]
    for i, (a, b, c, col) in enumerate((("VITALITY", "Blood supply", "Laser Doppler, oximeter", "#f43f5e"), ("SENSIBILITY", "Nerve response", "Thermal, electric", "#38bdf8"), ("SENSITIVITY", "Over-responsive pulp", "Seen in pulpitis", "#fbbf24"))):
        p.append(_box(20 + i * 263, 50, 254, 70, col, [(a, col, True), (b, "#e2e8f0", False), (c, "#e2e8f0", False)], 13.5))
    p.append(_panel(20, 134, 520, 340, "PAIN AFTER A COLD STIMULUS"))
    p.append('<path d="M70 176 V424 H520" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="100" y="176" width="110" height="248" fill="#38bdf8" opacity="0.16"/>')
    p.append(_lines(155, 444, ["Stimulus on"], 13, 16, "#7dd3fc", "middle") + _lines(360, 444, ["Stimulus removed: time"], 13, 16, "#cbd5e1", "middle"))
    p.append('<text x="48" y="300" fill="#cbd5e1" font-size="13" text-anchor="middle" transform="rotate(-90 48 300)">Pain</text>')
    p.append('<path d="M100 420 C130 420 130 206 160 206 S200 222 210 226 C280 240 380 270 510 330" fill="none" stroke="#f43f5e" stroke-width="4"/>')
    p.append('<path d="M100 421 C136 421 136 244 166 244 S206 250 212 262 C222 300 226 420 250 421" fill="none" stroke="#fbbf24" stroke-width="4"/>')
    p.append('<path d="M100 422 C140 422 140 344 168 344 S206 346 212 354 C222 370 226 421 246 422" fill="none" stroke="#34d399" stroke-width="4"/>')
    p.append('<path d="M100 423 H510" stroke="#94a3b8" stroke-width="3" stroke-dasharray="7,5"/>')
    p.append(_lines(330, 222, ["Irreversible: lingers"], 14, 16, "#fda4af") + _lines(246, 320, ["Reversible: strong, 1 to 2 s"], 14, 16, "#fde68a") + _lines(252, 374, ["Normal: mild, 1 to 2 s"], 14, 16, "#6ee7b7") + _lines(380, 412, ["Nonvital: none"], 14, 16, "#cbd5e1"))
    p.append(_panel(552, 134, 248, 164, "COLD: MORE RELIABLE", "#38bdf8") + _lines(568, 186, ["Ice stick, 5 seconds, facial", "Spray on a cotton pellet", "Carbon dioxide snow", "Colder is better"], 14, 28))
    p.append(_panel(552, 310, 248, 164, "HEAT: 5 SECONDS AT MOST", "#f43f5e") + _lines(568, 362, ["Gutta-percha with lubricant", "Hot ball burnisher, no touch", "A delta first, then C fibers", "11 C rise harms the pulp"], 14, 28))
    p.append('</svg>')
    return "".join(p)


def _svg_ch52_ept():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="ELECTRIC PULP TEST: THE CIRCUIT (TPD p625-627)")]
    p.append(_panel(20, 48, 480, 426, "CIRCUIT"))
    p.append('<path d="M250 110 Q300 96 350 110 Q372 180 350 250 Q340 370 300 440 Q260 370 250 250 Q228 180 250 110 Z" fill="#f1f5f9" stroke="#94a3b8" stroke-width="2"/><path d="M262 130 Q300 118 338 130 Q352 184 336 250 Q328 360 300 428 Q272 360 264 250 Q248 184 262 130 Z" fill="#d6b97b"/><path d="M282 176 Q300 166 318 176 Q322 220 312 260 Q308 360 300 420 Q292 360 288 260 Q278 220 282 176 Z" fill="#e11d48"/>')
    p.append('<rect x="44" y="96" width="112" height="70" rx="8" fill="#13223e" stroke="#38bdf8" stroke-width="2"/><rect x="58" y="108" width="84" height="28" rx="3" fill="#a7f3d0"/>' + _lines(100, 128, ["34"], 16, 16, "#064e3b", "middle") + _lines(100, 156, ["TESTER"], 12, 14, "#7dd3fc", "middle"))
    p.append('<path d="M156 130 H196 Q208 130 208 158 H226" fill="none" stroke="#38bdf8" stroke-width="4"/><rect x="224" y="150" width="14" height="20" fill="#cbd5e1"/><circle cx="242" cy="160" r="7" fill="#34d399"/>')
    p.append('<path d="M250 160 H284" stroke="#fde047" stroke-width="3" stroke-dasharray="5,4"/><path d="M302 190 V416 M302 420 Q360 450 420 420 Q452 390 452 330" fill="none" stroke="#fde047" stroke-width="3" stroke-dasharray="6,5"/>')
    p.append('<path d="M438 330 Q438 306 452 306 Q466 306 466 330" fill="none" stroke="#cbd5e1" stroke-width="5"/><path d="M452 304 V84 H100 V96" fill="none" stroke="#38bdf8" stroke-width="3"/>')
    p.append(_lines(38, 208, ["Toothpaste on a flat tip,", "labial, incisal two-thirds"], 13.5, 19, "#6ee7b7") + _lines(38, 300, ["Path: enamel prisms,", "dentine tubules, pulp"], 13.5, 19, "#fde047") + _lines(38, 380, ["Tingling at the", "pain threshold"], 13.5, 19, "#fda4af") + _lines(392, 268, ["Lip clip"], 13.5, 16, "#cbd5e1"))
    p.append(_panel(512, 48, 288, 170, "FALSE POSITIVE: DEAD, RESPONDS", "#f43f5e") + _lines(530, 102, ["Touching metal or gingiva", "Anxious child", "Liquefaction necrosis", "Tooth not isolated or dry"], 14, 27))
    p.append(_panel(512, 230, 288, 170, "FALSE NEGATIVE: ALIVE, SILENT", "#fbbf24") + _lines(530, 284, ["Recent trauma", "Immature apex", "Calcified canal", "Sedatives, analgesics"], 14, 27))
    p.append(_panel(512, 412, 288, 62, "READING (TOP p340)", "#38bdf8") + _lines(656, 460, ["Low: acute pulpitis. High: chronic"], 14, 16, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch52_vitality():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="TESTS OF BLOOD FLOW (TPD p627-629; TOP p339-341)")]
    tooth = '<path d="M-46 30 Q0 14 46 30 Q60 84 44 134 Q34 200 0 236 Q-34 200 -44 134 Q-60 84 -46 30 Z" fill="#f1f5f9" stroke="#94a3b8" stroke-width="2"/><path d="M-22 66 Q0 56 22 66 Q26 104 14 136 Q10 190 0 224 Q-10 190 -14 136 Q-26 104 -22 66 Z" fill="#e11d48"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fecdd3"/>' for x, y in ((-8, 82), (8, 100), (-4, 118), (6, 142), (-2, 168)))
    gum = '<path d="M-104 252 V144 Q-74 128 -46 140 M46 140 Q74 128 104 144 V252" fill="none" stroke="#fb7185" stroke-width="6"/>'
    p.append(_panel(20, 48, 384, 312, "LASER DOPPLER FLOWMETRY"))
    p.append(f'<g transform="translate(236,78)">{gum}{tooth}<rect x="-74" y="84" width="22" height="50" rx="4" fill="#a78bfa"/><rect x="-128" y="98" width="76" height="16" rx="4" fill="#cbd5e1"/><path d="M-50 103 H-14" stroke="#f43f5e" stroke-width="3"/><path d="M-14 111 H-50" stroke="#fde047" stroke-width="3" stroke-dasharray="4,3"/></g>')
    p.append(_lines(32, 98, ["Gazelius 1986", "632.8 nm, 1 mW", "Probe 2 mm wide,", "splinted still"], 13, 19, "#e2e8f0"))
    p.append(_lines(212, 346, ["2 to 3 mm from the margin; reads red cell flux"], 13.5, 16, "#fde68a", "middle"))
    p.append(_panel(416, 48, 384, 312, "PULSE OXIMETRY", "#38bdf8"))
    p.append(f'<g transform="translate(608,78)">{gum}{tooth}<rect x="-90" y="76" width="30" height="48" rx="5" fill="#334155" stroke="#cbd5e1"/><circle cx="-68" cy="88" r="6" fill="#f43f5e"/><circle cx="-68" cy="110" r="6" fill="#a78bfa"/><rect x="60" y="76" width="30" height="48" rx="5" fill="#334155" stroke="#cbd5e1"/><path d="M-60 88 H58" stroke="#f43f5e" stroke-width="2.5"/><path d="M-60 110 H58" stroke="#a78bfa" stroke-width="2.5"/></g>')
    p.append(_lines(430, 98, ["Red 640 nm", "Infrared 940 nm"], 13, 19) + _lines(790, 98, ["Detector on the", "opposite side"], 13, 19, "#e2e8f0", "end"))
    p.append(_lines(608, 346, ["Aoyagi, 1970s; reads oxygen saturation, needs a pulse"], 13.5, 16, "#fde68a", "middle"))
    p.append(_panel(20, 372, 384, 114, "OTHER NONINVASIVE", "#34d399") + _lines(36, 418, ["Reich 1952: photoplethysmography", "Dual wavelength: no pulse needed", "Probeye camera: 0.1 C change"], 13.5, 25))
    p.append(_panel(416, 372, 384, 114, "INVASIVE", "#fbbf24") + _lines(432, 418, ["Test cavity: Seltzer and Bender 1975, last resort", "Anesthetic test: Grossman 1978, posterior first", "Hemogram: Guthrie and Baume 1966"], 13.5, 25))
    p.append('</svg>')
    return "".join(p)


def _svg_ch52_limits():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="LIMITATIONS OF PULP TESTING (TPD p629-631; TOP p340)")]
    p.append(_lines(330, 72, ["RESPONDS"], 14, 16, "#7dd3fc", "middle") + _lines(620, 72, ["NO RESPONSE"], 14, 16, "#7dd3fc", "middle"))
    p.append(_lines(104, 124, ["PULP", "VITAL"], 14, 20, "#6ee7b7", "middle") + _lines(104, 214, ["PULP", "NONVITAL"], 14, 20, "#fda4af", "middle"))
    for x, y, c, r in ((190, 84, "#34d399", ["TRUE RESPONSE"]), (480, 84, "#fbbf24", ["FALSE NEGATIVE", "Trauma, open apex, drugs"]), (190, 174, "#f43f5e", ["FALSE POSITIVE", "Metal, wet tooth, fear"]), (480, 174, "#34d399", ["TRUE NO RESPONSE"])):
        p.append(_box(x, y, 280, 80, c, [(t, "#f8fafc" if i == 0 else "#e2e8f0", i == 0) for i, t in enumerate(r)], 14))
    p.append(_panel(20, 274, 780, 100, "AFTER TRAUMA: WHEN DOES THE PULP ANSWER AGAIN?", "#fbbf24"))
    p.append('<path d="M60 326 H760" stroke="#94a3b8" stroke-width="3"/>')
    for x, a, b in ((60, "Injury", "nerve silent"), (240, "10 to 12 days", "starts to respond"), (470, "4 to 6 weeks", "minimum for a valid test"), (690, "8 weeks or longer", "normal response")):
        an = "start" if x == 60 else "middle"
        p.append(f'<circle cx="{x}" cy="326" r="7" fill="#fbbf24"/>' + _lines(x, 316, [a], 13.5, 16, "#fde68a", an) + _lines(x, 352, [b], 13, 16, "#e2e8f0", an))
    p.append(_panel(20, 386, 384, 90, "IN CHILDREN", "#38bdf8") + _lines(36, 432, ["Below 10 years: unreliable (Mumford)", "Nerves complete 4 to 5 years after eruption"], 13.5, 24))
    p.append(_panel(416, 386, 384, 90, "WHAT TO TRUST", "#34d399") + _lines(432, 432, ["Carbon dioxide snow: works with an open apex", "Blood flow tests: the true measure of vitality"], 13.5, 24))
    p.append('</svg>')
    return "".join(p)


def _svg_ch53_iso():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="THE STANDARD FILE (TPD p634)")]
    p.append(_panel(20, 48, 780, 210, "DIMENSIONS"))
    p.append('<rect x="660" y="118" width="112" height="52" rx="16" fill="#fbbf24"/><path d="M684 118 V170 M702 118 V170 M720 118 V170" stroke="#92400e" stroke-width="3"/><path d="M420 130 H660 V158 H420 Z" fill="#94a3b8"/>')
    p.append('<path d="M74 144 L96 138 L420 126 V162 L96 150 Z" fill="#cbd5e1"/>' + "".join(f'<path d="M{100 + i * 20} {151 + i * 0.7:.1f} L{112 + i * 20} {137 - i * 0.7:.1f}" stroke="#334155" stroke-width="3"/>' for i in range(16)))
    p.append('<path d="M74 176 V214 M420 168 V194 M660 176 V214" stroke="#7dd3fc" stroke-width="1.5"/>')
    p.append(_arrow(240, 186, 76, 186, "#7dd3fc") + _arrow(250, 186, 418, 186, "#7dd3fc") + _lines(247, 204, ["Cutting part 16 mm"], 14, 16, "#7dd3fc", "middle"))
    p.append(_arrow(360, 226, 76, 226, "#fde68a") + _arrow(370, 226, 658, 226, "#fde68a") + _lines(366, 246, ["Nominal length (25 mm in the 1958 figure)"], 14, 16, "#fde68a", "middle"))
    p.append(_arrow(82, 112, 82, 136, "#fb7185") + _lines(40, 104, ["D0 (old D1), tip 75 degrees"], 13.5, 16, "#fda4af") + _arrow(420, 106, 420, 124, "#fb7185") + _lines(420, 98, ["D16 (old D2) = D0 + 0.32 mm"], 13.5, 16, "#fda4af", "middle"))
    p.append(_panel(20, 268, 780, 208, "COLOR CODE: SIZE AND TIP DIAMETER IN HUNDREDTHS OF A MM", "#38bdf8"))
    cols = [("White", "#f8fafc", 15, 45, 90), ("Yellow", "#facc15", 20, 50, 100), ("Red", "#ef4444", 25, 55, 110), ("Blue", "#38bdf8", 30, 60, 120), ("Green", "#4ade80", 35, 70, 130), ("Black", "#1f2937", 40, 80, 140)]
    for i, (n, c, a, b, d) in enumerate(cols):
        x = 88 + i * 128
        p.append(f'<rect x="{x - 48}" y="306" width="96" height="34" rx="12" fill="{c}" stroke="#94a3b8" stroke-width="1.5"/>' + _lines(x, 328, [n], 14, 16, "#ffffff" if n in ("Black", "Red") else "#0f172a", "middle") + _lines(x, 364, [f"{a}", f"{b}", f"{d}"], 15, 24, "#e2e8f0", "middle"))
    p.append(_lines(410, 448, ["Smallest: 6 pink, 8 grey, 10 purple. Taper 0.02 mm for each mm.", "1929 Trebitsch, 1958 Ingle, 1974 ISO, 2002 new standard"], 13.5, 20, "#fde68a", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch53_basic():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="SIX INSTRUMENTS TO RECOGNIZE (TPD p635-637)")]
    h = '<rect x="-94" y="-9" width="52" height="18" rx="6" fill="{c}"/>'
    barbs = "".join(f'<path d="M{x} 0 L{x - 9} -9 M{x + 5} 0 L{x - 4} 9" stroke="#e2e8f0" stroke-width="2.5"/>' for x in range(16, 88, 11))
    spiral = "".join(f'<path d="M{x} -10 Q{x + 9} 0 {x} 10 Q{x - 4} 0 {x + 11} -10" fill="none" stroke="#e2e8f0" stroke-width="2.5"/>' for x in range(-6, 80, 12))
    d = [("SMOOTH BROACH", h.format(c="#334155") + '<path d="M-42 -4 L94 0 L-42 4 Z" fill="#e2e8f0"/>', ["Miller needle", "Pathfinder, fine curved canals"], "#38bdf8"),
         ("BARBED BROACH", h.format(c="#334155") + '<path d="M-42 -3 L94 -1 V1 L-42 3 Z" fill="#e2e8f0"/>' + barbs, ["Barbs point to the handle", "Pulls out pulp, straight canals"], "#f43f5e"),
         ("ENDODONTIC EXPLORER", '<rect x="-36" y="-9" width="72" height="18" rx="5" fill="#94a3b8"/><path d="M36 0 H94 M-36 0 H-74 L-92 -34" fill="none" stroke="#e2e8f0" stroke-width="4"/>', ["Straight end: orifices", "L end: roof left behind"], "#34d399"),
         ("SPREADER", h.format(c="#fbbf24") + '<path d="M-42 -7 L96 0 L-42 7 Z" fill="#e2e8f0"/>', ["Pointed tip", "Lateral condensation"], "#fbbf24"),
         ("PLUGGER", h.format(c="#fbbf24") + '<path d="M-42 -8 L92 -5 V5 L-42 8 Z" fill="#e2e8f0"/>', ["Blunt flat tip", "Vertical condensation"], "#fbbf24"),
         ("LENTULO-SPIRAL", '<path d="M-94 -7 H-46 V7 H-94 V2 H-88 V-2 H-94 Z" fill="#a78bfa"/><path d="M-46 0 H-6" stroke="#e2e8f0" stroke-width="4"/>' + spiral, ["Reverse spiral, slow speed", "Paste in primary teeth"], "#a78bfa")]
    for i, (a, g, b, c) in enumerate(d):
        x = 20 + (i % 3) * 263
        y = 48 + (i // 3) * 198
        p.append(_panel(x, y, 254, 188, a, c) + f'<g transform="translate({x + 127},{y + 88})">{g}</g>' + _lines(x + 127, y + 146, b, 13.5, 21, "#e2e8f0", "middle"))
    p.append(_lines(410, 464, ["Grossman: explore, debride, clean and shape, obturate"], 14.5, 16, "#fde68a", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch53_files():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="FLUTES, CROSS-SECTIONS AND ACTION (TPD p636-637)")]

    def shaft(kind):
        o = ['<path d="M-15 0 H15 L4 196 L0 210 L-4 196 Z" fill="#94a3b8"/>']
        if kind == "h":
            o = ["".join(f'<path d="M-{17 - i * 1.2:.1f} {i * 21} H{17 - i * 1.2:.1f} L{6 - i * 0.4:.1f} {i * 21 + 21} H-{6 - i * 0.4:.1f} Z" fill="#cbd5e1" stroke="#475569"/>' for i in range(10))]
        else:
            n, st = {"k": (17, 12), "r": (7, 29), "f": (13, 16)}[kind]
            for i in range(n):
                y = 6 + i * st
                w = 15 - y * 0.055
                lo = kind == "f" and i % 2
                o.append(f'<path d="M-{w:.1f} {y + 10} L{w:.1f} {y}" stroke="{"#fbbf24" if lo else "#1e293b"}" stroke-width="{2 if lo else 3.5}"/>')
        return "".join(o)

    d = [("K FILE", "k", '<rect x="-13" y="-13" width="26" height="26" fill="#38bdf8"/>', ["Twisted square", "or triangle", "1.5 to 2.5 per mm", "Rasp or pull"], "#38bdf8"),
         ("REAMER", "r", '<path d="M0 -16 L16 12 H-16 Z" fill="#34d399"/>', ["Twisted square", "or triangle", "0.5 to 1 per mm", "Rotate to cut"], "#34d399"),
         ("K-FLEX", "f", '<path d="M0 -18 L12 0 L0 18 L-12 0 Z" fill="#fbbf24"/>', ["Rhomboid, 1982", "High and low flutes", "Flexible", "Lifts debris"], "#fbbf24"),
         ("H FILE", "h", '<circle r="15" fill="#f43f5e"/>', ["Machined from a", "round tapered blank", "Cuts on pulling", "Best in primary teeth"], "#f43f5e")]
    for i, (a, k, sec, b, c) in enumerate(d):
        x = 20 + i * 197
        p.append(_panel(x, 48, 189, 360, a, c) + f'<rect x="{x + 48}" y="84" width="34" height="18" rx="5" fill="{c}"/><g transform="translate({x + 65},102)">{shaft(k)}</g><g transform="translate({x + 138},150)">{sec}</g>' + _lines(x + 138, 192, ["Blank"], 12.5, 14, "#94a3b8", "middle"))
        if k == "h":
            p.append(_arrow(x + 138, 300, x + 138, 222, "#fda4af"))
        elif k == "r":
            p.append(f'<path d="M{x + 118} 256 A20 12 0 1 1 {x + 150} 266" fill="none" stroke="#6ee7b7" stroke-width="3"/>' + _arrow(x + 150, 266, x + 136, 272, "#6ee7b7"))
        else:
            p.append(_arrow(x + 138, 300, x + 138, 222, c) + _arrow(x + 138, 222, x + 138, 300, c))
        p.append(_lines(x + 94, 336, b, 13, 19, "#e2e8f0", "middle"))
    p.append(_panel(20, 418, 780, 68, "NICKEL-TITANIUM: 55 PERCENT NICKEL, 45 PERCENT TITANIUM", "#a78bfa") + _lines(410, 468, ["Memory effect, follows the original canal, faster; but costly and must be learnt"], 14, 16, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch56_systems():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="ROTARY SYSTEMS AND THEIR SPEEDS (TPD p668-669)")]
    p.append(_box(300, 48, 220, 36, "#f43f5e", [("TABLE 56.1", "#fda4af", True)], 14))
    p.append('<path d="M410 84 V98 M98 98 H722" stroke="#94a3b8" stroke-width="2" fill="none"/>')
    g = [("CONVENTIONAL", ["Racer, Giromatic", "Endo-Gripper", "Endolift"], "#38bdf8"), ("FLEXIBLE", ["Excalibur", "Endoplaner", "Canal-Finder"], "#34d399"), ("SONIC", ["Sonic Air 3000", "Endostar 5", "6000 Hz"], "#fbbf24"), ("ULTRASONIC", ["Cavi-Endo", "Magnetostrictive", "25000 Hz"], "#a78bfa"), ("Ni-Ti", ["Rotation 360", "ProFile first,", "1994"], "#f43f5e")]
    for i, (a, b, c) in enumerate(g):
        x = 20 + i * 156
        p.append(_arrow(x + 78, 98, x + 78, 112) + _box(x, 112, 150, 96, c, [(a, c, True)] + [(t, "#e2e8f0", False) for t in b], 13.5))
    p.append(_panel(20, 220, 780, 256, "Ni-Ti SYSTEMS: SPEED IN RPM AND WHAT THEY LOOK LIKE", "#fbbf24"))
    d = [("Light-speed", 0, 1500, "1500", "Gates Glidden drill"), ("Race", 600, 700, "600 to 700", "Reamer"), ("Hero", 300, 600, "300 to 600", "H file, positive rake"), ("K3", 350, 500, "350 to 500", "McSpadden's design"), ("ProFile", 150, 300, "150 to 300", "Blunt tip"), ("ProTaper", 150, 300, "150 to 300", "K file, variable taper")]
    for i, (n, lo, hi, t, k) in enumerate(d):
        y = 264 + i * 32
        x0, w = (160 + 1490 * 0.2, 10) if n == "Light-speed" else (160 + lo * 0.2, (hi - lo) * 0.2)
        p.append(_lines(38, y + 14, [n], 14, 16, "#fde68a") + f'<path d="M160 {y + 9} H468" stroke="#334155" stroke-width="2"/><rect x="{x0:.0f}" y="{y}" width="{w:.0f}" height="18" rx="4" fill="#fb7185"/>' + _lines(486, y + 14, [t], 14, 16) + _lines(596, y + 14, [k], 14, 16, "#7dd3fc"))
    p.append(_lines(160, 464, ["0"], 12, 14, "#94a3b8", "middle") + _lines(260, 464, ["500"], 12, 14, "#94a3b8", "middle") + _lines(360, 464, ["1000"], 12, 14, "#94a3b8", "middle") + _lines(460, 464, ["1500"], 12, 14, "#94a3b8", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch56_technique():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="PROTAPER IN A PRIMARY MOLAR (TPD p669-671)")]
    p.append(_panel(20, 48, 420, 220, "WHICH FILE?"))
    d = [("SX", 9, 1.2, "#34d399", "USE", "Safe taper"), ("S1", 5, 0.6, "#f43f5e", "AVOID", "Too small"), ("S2", 7, 1.6, "#34d399", "USE", "Size 20, 4%"), ("F", 13, 3.4, "#f43f5e", "AVOID", "Taper 7-9%")]
    for i, (n, w, t, c, u, r) in enumerate(d):
        x = 74 + i * 104
        p.append(f'<rect x="{x - 14}" y="86" width="28" height="16" rx="4" fill="{c}"/><path d="M{x - w} 102 H{x + w} L{x + t} 200 H{x - t} Z" fill="#cbd5e1"/>' + "".join(f'<path d="M{x - w * (1 - k * 0.09):.1f} {116 + k * 10} L{x + w * (1 - k * 0.09):.1f} {108 + k * 10}" stroke="#334155" stroke-width="2"/>' for k in range(9)))
        p.append(_lines(x + 22, 128, [n], 15, 16, "#fde68a") + _lines(x, 224, [u], 13.5, 16, c, "middle") + _lines(x, 246, [r], 13.5, 16, "#e2e8f0", "middle"))
    p.append(_panel(452, 48, 348, 220, "WHY AN H FILE AS WELL?", "#fbbf24"))
    p.append('<ellipse cx="626" cy="136" rx="124" ry="50" fill="#d6b97b"/><rect x="532" y="116" width="188" height="40" rx="20" fill="#e11d48"/><circle cx="626" cy="136" r="26" fill="#0b1329" stroke="#cbd5e1" stroke-width="3"/>')
    p.append(_lines(626, 141, ["Rotary"], 12, 14, "#e2e8f0", "middle") + _lines(626, 210, ["Rotary cuts round, canal is a ribbon:", "tissue stays on both sides. Brush with", "H file 20 or 30 and hypochlorite."], 13.5, 20, "#e2e8f0", "middle"))
    p.append(_panel(20, 280, 510, 206, "STEPS", "#38bdf8"))
    st = ["1. Straight line access, moist canal", "2. 150 to 300 rpm, almost no pressure", "3. Enter and leave while rotating", "4. Two entries at most with each file", "5. No crown-down needed", "6. H file, irrigate, obturate"]
    p.append(_lines(40, 330, st, 14.5, 27))
    p.append(_lines(442, 372, ["4 to 5", "minutes", "for all canals"], 14, 20, "#6ee7b7", "middle"))
    p.append(_panel(542, 280, 258, 206, "CARE OF THE FILES", "#34d399"))
    p.append(_lines(560, 330, ["Discard after 5 teeth", "or at any distortion", "Sponge: 0.2% chlorhexidine", "Enzyme soak: 30 minutes", "Ultrasonic: 15 minutes", "Tap water: 20 seconds"], 14, 27))
    p.append('</svg>')
    return "".join(p)


_SIDE_INC = "M-8 0 Q-9 -32 0 -56 Q9 -32 9 0 Q11 16 2 34 Q-7 18 -8 0 Z"


def _side_inc(x, y, rot=0, lower=False, s=1.0):
    """Original side view of an incisor, facial side on the left; lower teeth are flipped."""
    f = f"scale({s},{-s})" if lower else f"scale({s})"
    return f'<g transform="translate({x},{y}) rotate({rot}) {f}"><path d="{_SIDE_INC}" fill="#f8fafc" stroke="#475569" stroke-width="2"/></g>'


_ARCH_PTS = [(12, -80, 10, 6), (33, -72, 9, 6), (51, -55, 9, 7), (62, -30, 10, 10), (69, 0, 12, 12), (74, 36, 14, 14)]


def _palate(cx, cy, s=1.0, narrow=1.0, extra="", teeth="#f8fafc"):
    """Original occlusal view of an upper arch, incisors at the top; narrow squeezes the canine region."""
    pts = []
    for i, (x, y, a, b) in enumerate(_ARCH_PTS):
        k = 1 - (1 - narrow) * (1.0, 1.0, 1.0, 0.8, 0.5, 0.25)[i]
        pts.append((x * k, y - (1 - narrow) * (60, 34, 8, 0, 0, 0)[i], a, b))
    d = "M" + " L".join(f"{-x:.0f} {y:.0f}" for x, y, _, _ in reversed(pts)) + " L" + " L".join(f"{x:.0f} {y:.0f}" for x, y, _, _ in pts) + " L74 60 H-74 Z"
    g = f'<path d="{d}" fill="#9f4456" stroke="#fda4af" stroke-width="1.5"/>'
    for x, y, a, b in pts:
        for sx in (-1, 1):
            g += f'<ellipse cx="{sx * x:.0f}" cy="{y:.0f}" rx="{a}" ry="{b}" fill="{teeth}" stroke="#475569" stroke-width="1.5"/>'
    return f'<g transform="translate({cx},{cy}) scale({s})">{g}{extra}</g>'


def _svg_ch30_interplay():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="HOW THREE HABITS FEED EACH OTHER (TPD p369)")]
    w, k = "#ffffff", "#fde68a"
    p.append(_box(310, 54, 200, 48, "#f43f5e", [("THUMB SUCKING", k, True)], 15))
    p.append(_box(310, 134, 200, 44, "#64748b", [("Loss of muscle balance", w, False)], 14))
    p.append(_box(60, 214, 210, 48, "#64748b", [("Tongue posture changes,", w, False), ("palate narrows", w, False)], 13.5))
    p.append(_box(310, 214, 200, 48, "#64748b", [("Upper incisors procline", w, False)], 14))
    p.append(_box(550, 214, 210, 48, "#64748b", [("Lips incompetent,", w, False), ("lip seal lost", w, False)], 13.5))
    p.append(_box(60, 322, 210, 48, "#38bdf8", [("TONGUE THRUSTING", k, True)], 15))
    p.append(_box(310, 322, 200, 48, "#64748b", [("Anterior open bite", w, False)], 14))
    p.append(_box(550, 322, 210, 48, "#64748b", [("Enlarged adenoids", w, False), ("or tonsils", w, False)], 13.5))
    p.append(_box(550, 416, 210, 48, "#34d399", [("MOUTH BREATHING", k, True)], 15))
    p.append(_box(60, 416, 400, 48, "#475569", [("Nasal obstruction starts the chain from the other end", w, False)], 14))
    for a in ((410, 102, 410, 132), (330, 178, 200, 212), (410, 178, 410, 212), (510, 238, 548, 238), (165, 262, 165, 320), (655, 262, 655, 320), (550, 262, 272, 326), (270, 338, 308, 338), (310, 356, 272, 356), (510, 346, 548, 346), (640, 370, 640, 414), (672, 416, 672, 372), (440, 416, 552, 368)):
        p.append(_arrow(*a))
    p.append('</svg>')
    return "".join(p)


def _svg_ch30_forces():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="WHAT THE THUMB DOES (TPD p353-354; TOP p442)")]
    p.append(_panel(20, 48, 385, 330, "SIDE VIEW", "#f43f5e"))
    p.append('<path d="M150 128 Q200 116 240 150 Q300 176 380 172" fill="none" stroke="#fda4af" stroke-width="7"/>')
    p.append(_side_inc(172, 178, 24) + _side_inc(200, 288, 22, True))
    p.append('<path d="M34 262 L160 236 Q222 206 262 186 Q286 182 284 204 Q262 236 214 262 L60 318 Z" fill="#e8b38a" stroke="#7c4a2a" stroke-width="2.5"/><path d="M252 190 Q274 182 280 196 Q270 204 256 204 Z" fill="#fde7d6"/>')
    p.append(_arrow(142, 190, 108, 172, "#fbbf24") + _lines(34, 132, ["Upper incisors", "pushed out"], 13.5, 17, "#fde68a"))
    p.append(_arrow(224, 288, 274, 300, "#7dd3fc") + _lines(282, 300, ["Lower incisors", "pushed in"], 13.5, 17, "#7dd3fc"))
    p.append(_lines(212, 366, ["Thumb blocks eruption: anterior open bite"], 13.5, 16, "#e2e8f0", "middle"))
    p.append(_panel(415, 48, 385, 330, "UPPER ARCH BECOMES V-SHAPED", "#38bdf8"))
    p.append(_palate(607, 222, 1.12, 0.62, '<path d="M-34 62 Q-38 -6 0 -16 Q38 -6 34 62 Z" fill="#be123c" opacity="0.85"/>'))
    p.append(_arrow(476, 170, 546, 184, "#fbbf24") + _arrow(738, 170, 668, 184, "#fbbf24"))
    p.append(_lines(430, 148, ["Buccinator"], 13.5, 16, "#fde68a") + _lines(785, 148, ["Buccinator"], 13.5, 16, "#fde68a", "end"))
    p.append(_lines(607, 268, ["Tongue low"], 13, 16, "#ffffff", "middle"))
    p.append(_lines(607, 340, ["Narrowest across the canines", "Posterior crossbite follows"], 13.5, 19, "#e2e8f0", "middle"))
    p.append(_box(20, 392, 780, 62, "#fbbf24", [("1 mm of molar over-eruption opens the bite about 2 mm in front (TOP p442)", "#fde68a", True), ("6 hours or more a day does more harm than short vigorous sucking", "#e2e8f0", False)], 14))
    p.append('</svg>')
    return "".join(p)


def _svg_ch30_appliances():
    p = [_SVG_OPEN.format(w=820, h=580), _TITLE.format(x=410, t="FOUR APPLIANCES FOR THUMB SUCKING (TPD p357-358; TOP p446)")]
    ring = "".join(f'<circle cx="{x}" cy="36" r="17" fill="none" stroke="#cbd5e1" stroke-width="5"/>' for x in (-74, 74))
    wire = 'fill="none" stroke="#e2e8f0" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'
    base = f'<path d="M-60 28 Q-50 -48 0 -52 Q50 -48 60 28" {wire}/>'
    crib = base + f'<path d="M-30 -42 V-14 H-16 V-48 M-7 -50 V-14 H7 V-50 M16 -48 V-14 H30 V-42" {wire}/>'
    rake = base + "".join(f'<path d="M{x} {y} V{y + 26}" {wire}/><circle cx="{x}" cy="{y + 27}" r="3.5" fill="#fbbf24"/>' for x, y in ((-32, -42), (-16, -49), (0, -52), (16, -49), (32, -42)))
    blue = f'<path d="M-60 28 Q-52 -30 -30 -34 H30 Q52 -30 60 28" {wire}/><path d="M-16 -46 H16 L22 -34 L16 -22 H-16 L-22 -34 Z" fill="#38bdf8" stroke="#0b1329" stroke-width="2"/>'
    quad = f'<path d="M-60 34 V-24 Q-58 -38 -44 -38 M60 34 V-24 Q58 -38 44 -38 M-36 -34 H36 M-36 -30 V28 M36 -30 V28 M-36 34 H36" {wire}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="8" {wire}/>' for x in (-38, 38) for y in (-36, 34))
    d = [("PALATAL CRIB", crib, ["Interlacing wires", "Breaks suction, removes pleasure"], "#f43f5e"), ("HAY RAKE", rake, ["Fence-like wires, Mack 1951", "Over 3 1/2 years"], "#fbbf24"),
         ("BLUE GRASS", blue, ["Six sided Teflon roller, Haskell 1991", "7 to 13 years, 3 to 6 months"], "#38bdf8"), ("QUAD HELIX", quad, ["Four helices expand the arch", "and remind the child"], "#34d399")]
    for i, (a, g, t, c) in enumerate(d):
        x, y = 20 + (i % 2) * 395, 48 + (i // 2) * 264
        p.append(_panel(x, y, 385, 254, a, c) + _palate(x + 192, y + 130, 0.95, 1.0, ring + g) + _lines(x + 192, y + 220, t, 14, 19, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch30_swallow():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="SIMPLE AND COMPLEX TONGUE THRUST (TPD p361-362)")]
    def molars(x, y, gap):
        g = ""
        for i in range(3):
            g += f'<path d="M{x + i * 38} {y - 30} H{x + 34 + i * 38} V{y - 6} Q{x + 26 + i * 38} {y + 2} {x + 17 + i * 38} {y - 6} Q{x + 8 + i * 38} {y + 2} {x + i * 38} {y - 6} Z" fill="#f8fafc" stroke="#475569" stroke-width="2"/>'
            g += f'<path d="M{x + i * 38} {y + 30 + gap} H{x + 34 + i * 38} V{y + 4 + gap} Q{x + 26 + i * 38} {y - 3 + gap} {x + 17 + i * 38} {y + 4 + gap} Q{x + 8 + i * 38} {y - 3 + gap} {x + i * 38} {y + 4 + gap} Z" fill="#f8fafc" stroke="#475569" stroke-width="2"/>'
        return g
    for x, a, gap, c, t in ((20, "SIMPLE: TEETH TOGETHER", 0, "#34d399", ["Lips, mentalis and elevators contract", "Open bite has a clear start and end", "Good molar fit. Prognosis excellent"]), (415, "COMPLEX: TEETH APART", 34, "#f43f5e", ["Lips, face and mentalis contract", "Temporalis is silent", "Poor molar fit. Prognosis good"])):
        p.append(_panel(x, 48, 385, 384, a, c))
        ty = 190 + gap / 2
        p.append(molars(x + 230, 190, gap))
        p.append(f'<path d="M{x + 76} {ty} Q{x + 100} {ty - 20} {x + 160} {ty - 22} L{x + 222} {ty - 16} V{ty + 18} L{x + 160} {ty + 24} Q{x + 100} {ty + 20} {x + 76} {ty} Z" fill="#e11d48" stroke="#fda4af" stroke-width="2"/>')
        if gap:
            p.append(f'<rect x="{x + 222}" y="198" width="124" height="18" fill="#e11d48"/>')
        p.append(_side_inc(x + 128, 134, 24, False, 0.95) + _side_inc(x + 132, 248 + gap, -16, True, 0.95))
        p.append(f'<path d="M{x + 70} 112 Q{x + 44} 140 {x + 66} 170" fill="none" stroke="#fda4af" stroke-width="9" stroke-linecap="round"/><path d="M{x + 72} {272 + gap} Q{x + 44} {244 + gap} {x + 66} {212 + gap}" fill="none" stroke="#fda4af" stroke-width="9" stroke-linecap="round"/>')
        p.append(_lines(x + 170, ty + 5, ["Tongue"], 13.5, 16, "#ffffff", "middle"))
        p.append(_lines(x + 192, 370, t, 14, 21, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch30_foursteps():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="4S EXERCISE AND TONGUE CRIB (TPD p363; TOP p450-452)")]
    pal = '<path d="M-74 -20 Q-70 -46 -48 -46 Q0 -52 70 -34" fill="none" stroke="#fda4af" stroke-width="7"/><circle cx="-46" cy="-42" r="6" fill="#fbbf24"/>'
    t0 = '<path d="M-54 {a} Q-30 {b} 10 {b} Q60 {b} 72 30 L-20 34 Q-52 28 -54 {a} Z" fill="#e11d48" stroke="#fda4af" stroke-width="2"/>'
    tip = '<path d="M-52 -34 Q-40 -34 -28 -18 Q10 -8 72 6 V34 H-20 Q-50 16 -52 -34 Z" fill="#e11d48" stroke="#fda4af" stroke-width="2"/>'
    d = [("1. SPOT", "Tip on the papilla", pal + tip), ("2. SALIVATE", "Gather saliva", pal + tip + '<path d="M-10 -26 q5 8 0 11 q-5 -3 0 -11 M14 -24 q5 8 0 11 q-5 -3 0 -11 M36 -20 q5 8 0 11 q-5 -3 0 -11" fill="#7dd3fc"/>'),
         ("3. SQUEEZE", "Press, teeth closed", pal + '<path d="M-54 -36 Q0 -44 70 -26 V34 H-20 Q-52 16 -54 -36 Z" fill="#e11d48" stroke="#fda4af" stroke-width="2"/>' + _arrow(-20, 22, -28, -30, "#fde68a")), ("4. SWALLOW", "Tip stays on the spot", pal + '<path d="M-54 -36 Q0 -44 70 -26 V34 H-20 Q-52 16 -54 -36 Z" fill="#e11d48" stroke="#fda4af" stroke-width="2"/>' + _arrow(-10, 8, 60, 16, "#fde68a"))]
    for i, (a, b, g) in enumerate(d):
        x = 20 + i * 197
        p.append(_panel(x, 48, 188, 170, a, "#38bdf8") + f'<g transform="translate({x + 94},142)">{g}</g>' + _lines(x + 94, 206, [b], 14, 16, "#e2e8f0", "middle"))
    p.append(_panel(20, 230, 400, 254, "FIXED TONGUE CRIB, SIDE VIEW", "#f43f5e"))
    p.append('<path d="M96 292 Q120 274 150 300 Q220 310 390 304" fill="none" stroke="#fda4af" stroke-width="8"/>')
    p.append(_side_inc(112, 338, 16, False, 0.95) + _side_inc(112, 418, -8, True, 0.95))
    p.append('<path d="M360 330 V318 H186 Q160 318 156 330 L148 408 L166 334" fill="none" stroke="#e2e8f0" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>')
    p.append('<path d="M330 328 H392 V368 Q376 380 361 368 Q346 380 330 368 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="2"/>')
    p.append('<path d="M186 384 Q200 346 260 344 Q304 346 316 396 L306 432 H214 Q184 420 186 384 Z" fill="#e11d48" stroke="#fda4af" stroke-width="2"/>')
    p.append(_lines(252, 396, ["Tongue held back"], 13.5, 16, "#ffffff", "middle") + _lines(361, 398, ["Crown on 6"], 13, 16, "#e2e8f0", "middle") + _lines(276, 468, ["Ends just behind the lower cingulum"], 13.5, 16, "#fde68a", "middle"))
    p.append(_panel(430, 230, 370, 254, "NUMBERS TO KNOW", "#fbbf24"))
    p.append(_lines(450, 284, ["Tongue tip on rugae: 5 minutes", "Elastic: 5/16 inch", "Auto suggestion: 6 times, 10 nights", "Crib base: 0.040 inch, U-shaped", "3 or 4 V-shaped projections", "Fixed crib: 4 to 9 months", "Speech therapy: not before 8 years"], 14.5, 27))
    p.append('</svg>')
    return "".join(p)


def _svg_ch30_mouth_breathing():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="MOUTH BREATHER: FACE AND TESTS (TPD p365; TOP p454-455)")]
    p.append(_panel(20, 48, 385, 436, "ADENOID FACIES", "#f43f5e"))
    p.append('<path d="M212 92 Q286 92 284 190 Q284 300 262 366 Q240 426 212 426 Q184 426 162 366 Q140 300 140 190 Q138 92 212 92 Z" fill="#e8b38a" stroke="#7c4a2a" stroke-width="2.5"/>')
    p.append('<path d="M138 190 Q136 92 212 86 Q290 92 286 190 Q276 128 212 126 Q148 128 138 190 Z" fill="#3b2417"/>')
    p.append('<g fill="#ffffff" stroke="#7c4a2a" stroke-width="2"><ellipse cx="182" cy="208" rx="15" ry="7"/><ellipse cx="242" cy="208" rx="15" ry="7"/></g><circle cx="182" cy="208" r="5" fill="#1e293b"/><circle cx="242" cy="208" r="5" fill="#1e293b"/>')
    p.append('<path d="M207 220 L201 276 Q212 284 223 276 L217 220" fill="none" stroke="#7c4a2a" stroke-width="2.5"/><ellipse cx="206" cy="275" rx="2.5" ry="6" fill="#3b2417"/><ellipse cx="218" cy="275" rx="2.5" ry="6" fill="#3b2417"/>')
    p.append('<ellipse cx="212" cy="336" rx="28" ry="17" fill="#3b0a12"/><path d="M194 325 H230 V334 H194 Z" fill="#f8fafc"/><path d="M182 330 Q212 306 242 330 Q212 318 182 330 Z" fill="#be123c"/><path d="M182 340 Q212 382 242 340 Q212 356 182 340 Z" fill="#be123c"/>')
    for x1, y1, x2, y2, lab, anc in ((112, 160, 138, 172, ["Long", "narrow face"], "s"), (94, 266, 196, 272, ["Slit-like", "nostrils"], "s"), (94, 356, 184, 328, ["Short", "upper lip"], "s"), (340, 202, 260, 208, ["No", "expression"], "e"), (340, 300, 238, 326, ["Lips apart,", "gums seen"], "e"), (340, 392, 236, 356, ["Lower lip", "curled over"], "e")):
        p.append(_arrow(x1, y1, x2, y2, "#7dd3fc") + (_lines(32, y1 - 14, lab, 13, 16, "#fde68a") if anc == "s" else _lines(393, y1 - 22, lab, 13, 16, "#fde68a", "end")))
    p.append(_lines(212, 456, ["Palate is high and V-shaped; tongue lies low"], 13.5, 16, "#e2e8f0", "middle"))
    nose = '<path d="M-10 -36 Q-34 -6 -30 6 Q-14 16 -2 8 L6 8 V-36 Z" fill="#e8b38a" stroke="#7c4a2a" stroke-width="2"/>'
    d = [("MIRROR TEST", nose + '<rect x="-56" y="22" width="74" height="8" fill="#cbd5e1"/><path d="M-50 18 q8 -8 16 0 t16 0 t16 0" fill="none" stroke="#7dd3fc" stroke-width="3"/>', ["Fog on top: nasal", "Fog below: mouth breather"], "#38bdf8"),
         ("BUTTERFLY TEST", nose + '<path d="M-44 24 q10 -9 20 0 q10 -9 20 0" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>' + _arrow(-24, 28, -24, 48, "#6ee7b7"), ["Cotton falls: nasal", "Cotton rises: mouth breather"], "#34d399"),
         ("WATER TEST", '<path d="M-52 -4 Q-20 -30 14 -4 Q-20 30 -52 -4 Z" fill="#be123c"/><path d="M-42 -2 Q-20 6 4 -2 Q-20 20 -42 -2 Z" fill="#7dd3fc"/>', ["Water held: nasal", "Cannot hold: mouth breather"], "#fbbf24")]
    for i, (a, g, t, c) in enumerate(d):
        y = 48 + i * 147
        p.append(_panel(415, y, 385, 142, a, c) + f'<g transform="translate(500,{y + 80})">{g}</g>' + _lines(560, y + 76, t, 14.5, 26))
    p.append('</svg>')
    return "".join(p)


def _svg_ch30_bruxism():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="BRUXISM: WHERE THE FORCE GOES (TPD p366; TOP p459-460)")]
    p.append('<g transform="translate(410,212)"><path d="M-48 -52 H48 V-10 L30 -2 L12 -10 L-8 -2 L-28 -10 L-48 -4 Z" fill="#f8fafc" stroke="#475569" stroke-width="2.5"/><path d="M-48 52 H48 V4 L30 8 L12 2 L-8 10 L-28 2 L-48 6 Z" fill="#f8fafc" stroke="#475569" stroke-width="2.5"/></g>')
    p.append(_arrow(370, 142, 450, 142, "#fbbf24") + _arrow(450, 284, 370, 284, "#fbbf24") + _lines(410, 128, ["Grinding"], 14.5, 16, "#fde68a", "middle"))
    d = [(20, 58, "TEETH", ["Shiny wear facets", "Sensitive to cold"], "#f43f5e", (352, 180, 252, 114)), (20, 164, "PERIODONTIUM", ["Mobile teeth,", "worse in the morning"], "#fbbf24", (352, 212, 252, 212)), (20, 270, "CHEEK MUCOSA", ["Ridge or ulcer", "opposite the molars"], "#a78bfa", (352, 244, 252, 314)),
         (570, 58, "MUSCLES", ["Tender, tired on waking", "Large masseter"], "#38bdf8", (468, 180, 568, 114)), (570, 164, "TMJ", ["Dull pain on one side", "Clicking, stiffness"], "#34d399", (468, 212, 568, 212)), (570, 270, "HEAD", ["Muscle contraction", "headache"], "#fb7185", (468, 244, 568, 314))]
    for x, y, a, b, c, ar in d:
        p.append(_box(x, y, 230, 94, c, [(a, "#fde68a", True)] + [(t, "#e2e8f0", False) for t in b], 14.5) + _arrow(*ar))
    p.append(_panel(20, 378, 780, 78, "CHILD PATIENT", "#fbbf24"))
    p.append(_lines(410, 426, ["Relax muscles first, soft splint on the lower model, counselling.", "Wear close to the pulp: pulp therapy and steel crowns."], 14, 20, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch30_lip():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="LIP TRAP AND LIP BUMPER (TPD p367; TOP p461-463)")]
    for x, a, c in ((20, "LIP TRAP", "#f43f5e"), (415, "WITH A LIP BUMPER", "#34d399")):
        p.append(_panel(x, 48, 385, 376, a, c))
        p.append(f'<path d="M{x + 126} 118 Q{x + 170} 104 {x + 200} 130 Q{x + 270} 142 {x + 360} 138" fill="none" stroke="#fda4af" stroke-width="8"/>')
        p.append(f'<path d="M{x + 86} 112 Q{x + 58} 140 {x + 78} 172 Q{x + 98} 160 {x + 100} 128 Z" fill="#e8b38a" stroke="#7c4a2a" stroke-width="2"/>')
    p.append(_side_inc(158, 172, 28) + _side_inc(236, 296, 24, True))
    p.append('<path d="M96 352 Q82 300 112 268 Q146 246 176 224 Q202 206 212 226 Q214 250 186 274 Q166 302 178 352 Z" fill="#e8b38a" stroke="#7c4a2a" stroke-width="2.5"/><path d="M176 224 Q202 206 212 226 Q210 240 198 248 Q180 244 176 224 Z" fill="#be123c"/>')
    p.append(_arrow(204, 212, 176, 194, "#fbbf24") + _arrow(216, 246, 254, 258, "#7dd3fc"))
    p.append(_lines(262, 196, ["Upper incisors", "pushed out"], 13.5, 17, "#fde68a") + _lines(290, 252, ["Lower incisors", "pushed in"], 13.5, 17, "#7dd3fc"))
    p.append(_lines(212, 390, ["Lower lip wedged behind upper incisors", "Skin below the lip is red and chapped"], 14, 20, "#e2e8f0", "middle"))
    p.append(_side_inc(546, 172, 12) + _side_inc(568, 288, -4, True))
    p.append('<path d="M448 352 Q432 300 456 262 Q474 236 494 230 Q514 236 510 262 Q506 304 512 352 Z" fill="#e8b38a" stroke="#7c4a2a" stroke-width="2.5"/><path d="M462 252 Q476 234 494 230 Q510 234 511 252 Q490 262 462 252 Z" fill="#be123c"/>')
    p.append('<rect x="518" y="270" width="14" height="52" rx="6" fill="#38bdf8" stroke="#e2e8f0" stroke-width="1.5"/><path d="M526 300 Q600 340 706 316" fill="none" stroke="#e2e8f0" stroke-width="4"/><path d="M690 284 H752 V326 Q736 338 721 326 Q706 338 690 326 Z" fill="#f8fafc" stroke="#475569" stroke-width="2"/><rect x="688" y="298" width="66" height="18" fill="#94a3b8" stroke="#e2e8f0"/>')
    p.append(_arrow(640, 262, 586, 262, "#fbbf24") + _lines(646, 254, ["Tongue moves", "incisors forward"], 13.5, 17, "#fde68a"))
    p.append(_lines(607, 390, ["Shield holds the lip away from the incisors", "Arch length increases, crowding falls"], 14, 20, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _tooth_side(x, y, w, label="", up=False, rot=0, fill="#f8fafc", crown=46, root=58, two=True, lc="#0b1329", op=1):
    """Original side view of a tooth; (x, y) is the middle of the neck, crown up for lower teeth, down for upper teeth."""
    a, n = w / 2, w * 0.4
    top = (f"M{-n} 0 Q{-a - 3} {-crown * 0.55} {-a + 3} {-crown} Q{-a / 2} {-crown - 5} 0 {-crown + 6} Q{a / 2} {-crown - 5} {a - 3} {-crown} Q{a + 3} {-crown * 0.55} {n} 0" if two
           else f"M{-n} 0 Q{-a - 3} {-crown * 0.55} {-a + 5} {-crown + 8} L0 {-crown - 4} L{a - 5} {-crown + 8} Q{a + 3} {-crown * 0.55} {n} 0")
    bot = (f" L{n * 0.75} {root} L{n * 0.45} {root} Q{n * 0.3} {root * 0.35} 0 {root * 0.3} Q{-n * 0.3} {root * 0.35} {-n * 0.45} {root} L{-n * 0.75} {root} Z" if two
           else f" Q{n * 0.7} {root * 0.6} 0 {root} Q{-n * 0.7} {root * 0.6} {-n} 0 Z")
    sc = " scale(1,-1)" if up else ""
    ty = crown / 2 + 5 if up else -crown / 2 + 7
    return (f'<g transform="translate({x},{y}) rotate({rot})" opacity="{op}"><path d="{top}{bot}" transform="{sc.strip()}" fill="{fill}" stroke="#475569" stroke-width="2"/>'
            f'<text x="0" y="{ty}" fill="{lc}" font-size="15" font-weight="700" text-anchor="middle">{label}</text></g>')


def _gum(x, y, w, h, up=False):
    """Bone block with a gingival edge; y is the crest."""
    if up:
        return f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="#5b2636"/><rect x="{x}" y="{y - 9}" width="{w}" height="9" fill="#e07a8d"/>'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5b2636"/><rect x="{x}" y="{y}" width="{w}" height="9" fill="#e07a8d"/>'


def _svg_ch35_timeline():
    p = [_SVG_OPEN.format(w=820, h=400), _TITLE.format(x=410, t="PREVENTION AND INTERCEPTION DIFFER IN TIMING (TPD p418; TOP p388-390)")]
    for x, t, u, c in ((30, "NORMAL", "OCCLUSION", "#34d399"), (300, "DEVELOPING", "MALOCCLUSION", "#fbbf24"), (570, "ESTABLISHED", "MALOCCLUSION", "#f43f5e")):
        p.append(_box(x, 64, 220, 62, c, [(t, c, True), (u, c, True)], 16))
    p.append(_arrow(252, 95, 298, 95) + _arrow(522, 95, 568, 95))
    p.append(_panel(30, 170, 365, 206, "PREVENTIVE: acts before the problem", "#34d399"))
    p.append(_lines(50, 224, ["Parent education, genetic counselling", "Caries control: diet, fluoride, sealants", "Watch shedding: over 3 months is suspicious", "Hold space after early loss", "Remove supernumerary or ankylosed teeth"], 15, 30))
    p.append(_panel(425, 170, 365, 206, "INTERCEPTIVE: acts while it develops", "#fbbf24"))
    p.append(_lines(445, 224, ["Recognize potential irregularities", "Eliminate existing interference", "Stop it becoming more severe", "Limit damage, sometimes revert to normal"], 15, 30))
    p.append(_arrow(212, 168, 212, 130, "#34d399") + _arrow(607, 168, 440, 130, "#fbbf24") + '</svg>')
    return "".join(p)


def _svg_ch35_drift():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="DRIFT AFTER EARLY LOSS IN THE UPPER ARCH (TPD p419-420; TOP p392)")]
    p.append(_panel(20, 48, 385, 392, "FIRST PRIMARY MOLAR (D) LOST", "#38bdf8") + _panel(415, 48, 385, 392, "SECOND PRIMARY MOLAR (E) LOST", "#f43f5e"))
    p.append(_gum(36, 236, 353, 140, True) + _gum(431, 236, 353, 140, True))
    p.append(_tooth_side(66, 236, 34, "2", True, two=False) + _tooth_side(172, 236, 34, "4", True, two=False) + _tooth_side(242, 236, 56, "E", True) + _tooth_side(330, 236, 68, "6", True))
    p.append(_tooth_side(118, 162, 32, "3", True, -12, "#fde68a", 40, 44, False))
    p.append(_arrow(262, 312, 214, 312, "#fbbf24") + _arrow(352, 312, 304, 312, "#fbbf24"))
    p.append(_lines(212, 348, ["6 and E shift mesially", "4 erupts close to the lateral incisor (2)", "Permanent canine (3) has no place"], 15, 26, "#e2e8f0", "middle"))
    p.append(_tooth_side(464, 236, 34, "C", True, two=False) + _tooth_side(526, 236, 48, "D", True) + _tooth_side(700, 236, 68, "6", True, 14))
    p.append(_tooth_side(610, 162, 36, "5", True, 0, "#fde68a", 40, 44, False))
    p.append(_arrow(724, 316, 660, 316, "#fbbf24") + _arrow(500, 312, 552, 312, "#7dd3fc"))
    p.append(_lines(607, 348, ["6 swings mesially; C and D drift distally", "Second premolar (5) is impacted", "Third year loss: 8.0 mm (D: 3.2 mm)"], 15, 26, "#e2e8f0", "middle"))
    p.append('<text x="40" y="430" fill="#94a3b8" font-size="12">Mesial is to the left</text></svg>')
    return "".join(p)


def _svg_ch35_decision():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="SHOULD I PLACE A SPACE MAINTAINER? (TPD p420-424)")]
    q = [("Is the successor present?", "NO", "Contraindicated"), ("Is it far from eruption?", "NO", "Erupts soon: no appliance"), ("Is the space still adequate?", "NO", "Regain space first, then hold"), ("Is the space closing or needed 2 years?", "NO", "Observe")]
    for i, (a, n, b) in enumerate(q):
        y = 54 + i * 84
        p.append(_box(40, y, 380, 52, "#38bdf8", [(a, "#e2e8f0", True)], 17) + _box(530, y, 260, 52, "#f43f5e", [(b, "#fda4af", True)], 15))
        p.append(_arrow(422, y + 26, 528, y + 26, "#f43f5e") + f'<text x="474" y="{y + 18}" fill="#fda4af" font-size="14" font-weight="700" text-anchor="middle">NO</text>')
        p.append(_arrow(230, y + 53, 230, y + 83, "#34d399") + f'<text x="246" y="{y + 74}" fill="#34d399" font-size="14" font-weight="700">YES</text>')
    p.append(_box(40, 390, 380, 56, "#34d399", [("PLACE IT AS SOON AS POSSIBLE", "#34d399", True), ("most closure falls within 6 months", "#e2e8f0", False)], 15))
    p.append(_lines(660, 412, ["Bone cover: 1 mm resorbs in 4 to 5 months", "Eruption after 2/3 root formation"], 14, 22, "#fde68a", "middle") + '</svg>')
    return "".join(p)


def _svg_ch35_tree():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="CLASSIFICATION OF SPACE MAINTAINERS (TOP p396)")]
    p.append(_box(290, 50, 240, 42, "#f43f5e", [("SPACE MAINTAINERS", "#fda4af", True)], 16))
    p.append('<path d="M410 92 V112 H200 V130 M410 112 H620 V130" fill="none" stroke="#94a3b8" stroke-width="2"/>')
    p.append(_box(90, 130, 220, 40, "#fbbf24", [("REMOVABLE", "#fbbf24", True)], 16) + _box(510, 130, 220, 40, "#38bdf8", [("FIXED", "#38bdf8", True)], 16))
    for x, c, rows in ((30, "#fbbf24", (("Cast partial", "Wrought partial"), ("Passive", "Active"), ("Functional", "Nonfunctional"))), (450, "#38bdf8", (("Banded", "Bonded"), ("Passive", "Active"), ("Functional", "Nonfunctional")))):
        for i, (a, b) in enumerate(rows):
            y = 188 + i * 46
            p.append(_box(x, y, 164, 36, c, [(a, "#e2e8f0", False)], 15) + _box(x + 176, y, 164, 36, c, [(b, "#e2e8f0", False)], 15))
    p.append(_panel(30, 336, 760, 88, "FIXED APPLIANCES", "#34d399"))
    p.append(_lines(410, 386, ["Band and loop | Lingual arch | Distal shoe | Nance palatal arch", "Transpalatal arch | Prefabricated (3D) | Bonded space maintainer"], 15, 23, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


def _svg_ch35_band():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="A CORRECTLY SEATED MOLAR BAND (TOP p397-399; TPD p425-426)")]
    p.append(_panel(20, 48, 450, 376, "SIDE VIEW", "#38bdf8") + _panel(485, 48, 315, 376, "BAND MATERIAL (inches)", "#fbbf24"))
    p.append(_gum(40, 280, 410, 118) + _tooth_side(210, 280, 170, "", False, crown=150, root=104))
    p.append('<path d="M130 158 Q210 178 290 158 Q300 230 280 288 Q210 270 140 288 Q120 230 130 158 Z" fill="#94a3b8" fill-opacity="0.85" stroke="#e2e8f0" stroke-width="2.5"/><path d="M158 164 V282" stroke="#0b1329" stroke-width="2.5" stroke-dasharray="6,4"/>')
    p.append('<path d="M296 134 H330 M296 160 H330" stroke="#fbbf24" stroke-width="2"/>' + _arrow(322, 116, 322, 133, "#fbbf24") + _arrow(322, 178, 322, 161, "#fbbf24"))
    p.append(_lines(340, 140, ["1 mm below the", "marginal ridge"], 15, 19, "#fde68a"))
    p.append(_arrow(338, 252, 288, 280, "#7dd3fc") + _lines(342, 234, ["0.5 to 1 mm", "into the sulcus"], 15, 19, "#7dd3fc"))
    p.append(_arrow(92, 118, 154, 176, "#34d399") + _lines(34, 92, ["Seam opposite a cusp,", "not a groove"], 14, 18, "#34d399"))
    p.append(_lines(245, 418, ["Dull side to the tooth, shiny side outward"], 15, 18, "#e2e8f0", "middle"))
    for i, (a, b) in enumerate((("Anterior", "0.003 x 0.125 x 2"), ("Bicuspid", "0.004 x 0.150 x 2"), ("Primary molar", "0.005 x 0.180 x 2"), ("Permanent molar", "0.006 x 0.180 x 2"))):
        y = 92 + i * 62
        p.append(_box(500, y, 285, 52, "#fbbf24", [(a, "#fbbf24", True), (b, "#e2e8f0", False)], 15))
    p.append(_lines(642, 366, ["Blanching gingiva means", "relieve the band"], 15, 21, "#fda4af", "middle") + '</svg>')
    return "".join(p)


def _svg_ch35_loop():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="BAND AND LOOP, AND ITS REVERSE (TPD p430-431; TOP p401)")]
    p.append(_panel(20, 46, 385, 236, "SIDE VIEW (lower arch, mesial to the left)", "#38bdf8") + _panel(415, 46, 385, 236, "VIEW FROM ABOVE", "#38bdf8"))
    p.append(_gum(34, 180, 357, 90))
    p.append(_tooth_side(80, 180, 36, "C", two=False) + _tooth_side(272, 180, 62, "E") + _tooth_side(352, 180, 66, "6"))
    p.append(_tooth_side(172, 262, 38, "4", False, 0, "#fde68a", 42, 0, False))
    p.append('<rect x="240" y="144" width="64" height="30" rx="5" fill="#94a3b8" stroke="#e2e8f0" stroke-width="2"/><path d="M242 158 Q230 176 206 176 H128 Q108 174 99 154" fill="none" stroke="#e2e8f0" stroke-width="4.5"/>')
    p.append(_lines(170, 104, ["Loop at the contact area", "clear of occlusion"], 14, 18, "#fde68a", "middle") + _arrow(130, 128, 104, 148, "#fbbf24"))
    p.append('<path d="M430 170 Q600 150 786 170 L786 236 Q600 216 430 236 Z" fill="#9f4456" stroke="#fda4af"/><ellipse cx="462" cy="198" rx="17" ry="20" fill="#f8fafc" stroke="#475569" stroke-width="2"/><rect x="622" y="164" width="68" height="60" rx="18" fill="#f8fafc" stroke="#94a3b8" stroke-width="8"/><rect x="702" y="164" width="70" height="66" rx="18" fill="#f8fafc" stroke="#475569" stroke-width="2"/>')
    p.append('<path d="M622 176 Q560 154 496 168 Q470 182 480 198 Q470 214 496 226 Q560 214 622 212" fill="none" stroke="#e2e8f0" stroke-width="5"/><ellipse cx="558" cy="192" rx="23" ry="17" fill="#fde68a" stroke="#a16207" stroke-width="2"/><text x="558" y="197" font-size="14" font-weight="700" text-anchor="middle" fill="#0b1329">4</text><text x="656" y="199" font-size="15" font-weight="700" text-anchor="middle" fill="#0b1329">E</text><text x="737" y="202" font-size="15" font-weight="700" text-anchor="middle" fill="#0b1329">6</text><text x="462" y="203" font-size="14" font-weight="700" text-anchor="middle" fill="#0b1329">C</text>')
    p.append(_lines(607, 104, ["Loop wide enough for the premolar", "0.030 to 0.035 inch wire"], 14.5, 20, "#e2e8f0", "middle"))
    p.append(_lines(607, 264, ["Band on E, loop rests on the tooth in front"], 14, 18, "#fde68a", "middle"))
    p.append(_panel(20, 294, 780, 162, "REVERSE BAND AND LOOP: E lost, 6 only partly erupted", "#f43f5e") + _gum(34, 392, 360, 54))
    p.append(_tooth_side(80, 392, 36, "C", two=False, root=44) + _tooth_side(150, 392, 54, "D", root=44) + _tooth_side(338, 426, 66, "6", root=14))
    p.append('<rect x="122" y="358" width="56" height="28" rx="5" fill="#94a3b8" stroke="#e2e8f0" stroke-width="2"/><path d="M178 372 Q196 386 226 386 H276 Q296 388 306 398" fill="none" stroke="#e2e8f0" stroke-width="4.5"/>')
    p.append(_lines(424, 352, ["Band goes on the first primary molar (D)", "Loop touches just below the marginal ridge of 6", "Used when 6 cannot hold a band yet"], 15.5, 28) + '</svg>')
    return "".join(p)


def _svg_ch35_arches():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="THREE ARCH HOLDING APPLIANCES (TPD p431-435; TOP p401-405)")]
    gone = lambda pts: "".join(f'<ellipse cx="{x}" cy="{y}" rx="14" ry="14" fill="#7a3142" stroke="#fda4af" stroke-width="1.2" stroke-dasharray="3,3"/>' for x, y in pts)
    bands = '<circle cx="-74" cy="36" r="16" fill="none" stroke="#cbd5e1" stroke-width="5"/><circle cx="74" cy="36" r="16" fill="none" stroke="#cbd5e1" stroke-width="5"/>'
    both = [(-62, -30), (-69, 0), (62, -30), (69, 0)]
    la = gone(both) + bands + '<path d="M-59 34 L-50 18 Q-40 26 -42 8 L-46 -30 L-36 -44 Q-24 -62 0 -68 Q24 -62 36 -44 L46 -30 L42 8 Q40 26 50 18 L59 34" fill="none" stroke="#f8fafc" stroke-width="4"/>'
    na = gone(both) + bands + '<path d="M-59 34 L-40 -6 Q-30 -28 -10 -34 M59 34 L40 -6 Q30 -28 10 -34" fill="none" stroke="#f8fafc" stroke-width="4"/><ellipse cx="0" cy="-36" rx="19" ry="14" fill="#fb7185" stroke="#fecdd3" stroke-width="2"/>'
    tp = gone([(62, -30), (69, 0)]) + bands + '<path d="M-59 36 H-10 Q-10 12 0 12 Q10 12 10 36 H59" fill="none" stroke="#f8fafc" stroke-width="4"/>'
    for x, t, c, e, rows in ((20, "LINGUAL ARCH (lower)", "#38bdf8", la, ["Rests on incisor cingula", "2 mm below gingival margin", "Loops: Hotz, regains space", "Only after laterals erupt"]),
                             (285, "NANCE ARCH (upper)", "#fbbf24", na, ["Acrylic button, 0.5 inch", "1 to 2 mm below papilla", "Bilateral loss", "Risk: tissue hyperplasia"]),
                             (550, "TRANSPALATAL ARCH (upper)", "#34d399", tp, ["Does not touch the palate", "U-bend for adjustment", "Best: loss on one side", "Stops molar rotation"])):
        p.append(_panel(x, 48, 250, 376, t, c) + _palate(x + 125, 196, 1.22, extra=e) + _lines(x + 125, 322, rows, 15, 25, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch35_distal_shoe():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="DISTAL SHOE IN THE LOWER ARCH (TPD p436-437; TOP p403-407)")]
    p.append(_panel(20, 48, 520, 396, "SIDE VIEW (mesial to the left)", "#38bdf8") + _gum(36, 180, 488, 250))
    p.append(_tooth_side(76, 180, 44, "C", two=False, root=90) + _tooth_side(158, 180, 70, "D", crown=54, root=88))
    p.append(_tooth_side(420, 322, 104, "6", False, -6, "#fde68a", 76, 44) + _tooth_side(272, 356, 52, "5", False, 0, "#fef3c7", 46, 0, False))
    p.append('<rect x="120" y="132" width="76" height="42" rx="6" fill="#94a3b8" stroke="#e2e8f0" stroke-width="2.5"/><path d="M196 154 H352 V262" fill="none" stroke="#e2e8f0" stroke-width="7"/>')
    p.append(_lines(158, 104, ["Band on D"], 15, 18, "#fde68a", "middle") + _lines(330, 126, ["Horizontal bar = width of E"], 15, 18, "#7dd3fc", "middle") + _arrow(290, 132, 290, 149, "#7dd3fc"))
    p.append(_arrow(296, 244, 346, 236, "#fbbf24") + _lines(262, 266, ["Vertical arm"], 15, 18, "#fde68a", "middle"))
    p.append('<path d="M358 246 H398 M358 262 H384" stroke="#34d399" stroke-width="2"/>' + _lines(404, 212, ["1 mm below the", "marginal ridge"], 14, 17, "#6ee7b7"))
    p.append(_lines(272, 392, ["Second premolar bud"], 14, 18, "#fef3c7", "middle"))
    p.append(_panel(555, 48, 245, 122, "ROCHE AND WILLET", "#fbbf24") + _lines(677, 98, ["Roche 1942: V-shaped", "Willet 1932: bar type"], 15.5, 28, "#e2e8f0", "middle"))
    p.append(_panel(555, 180, 245, 120, "POSITION ON THE RIDGE", "#34d399") + _lines(677, 230, ["Lower: slightly lingual", "Upper: slightly facial"], 15.5, 28, "#e2e8f0", "middle"))
    p.append(_panel(555, 310, 245, 134, "ERRORS", "#f43f5e") + _lines(677, 358, ["Too long: harms the bud", "Too short: molar slips", "underneath"], 15.5, 26, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


def _svg_ch35_functional():
    p = [_SVG_OPEN.format(w=820, h=420), _TITLE.format(x=410, t="FIXED FUNCTIONAL SPACE MAINTAINERS (TPD p439-441)")]
    p.append(_panel(20, 48, 385, 356, "DOUBLE ABUTMENT", "#38bdf8") + _panel(415, 48, 385, 356, "CANTILEVER", "#34d399") + _gum(34, 210, 357, 82) + _gum(429, 210, 357, 82))
    m = "#94a3b8"
    p.append(_tooth_side(66, 210, 32, "B", two=False) + _tooth_side(120, 210, 44, "C", fill=m, two=False) + _tooth_side(308, 210, 84, "E", fill=m, crown=52))
    p.append('<path d="M150 158 Q182 150 202 160 Q222 150 256 158 L250 206 H156 Z" fill="#cbd5e1" stroke="#475569" stroke-width="2"/><text x="203" y="190" font-size="14" font-weight="700" text-anchor="middle" fill="#0b1329">PONTIC</text><path d="M104 197 H346" stroke="#f8fafc" stroke-width="4"/>')
    p.append(_lines(212, 108, ["Steel crowns on both abutments", "2 cm wires, buccal and lingual"], 15, 22, "#fde68a", "middle"))
    p.append(_lines(212, 324, ["0.030 Blue elgiloy wire", "Spot weld, try in, then solder", "Fill pontic with self curing acrylic"], 15, 25, "#e2e8f0", "middle"))
    p.append(_tooth_side(462, 210, 36, "C", two=False) + _tooth_side(530, 210, 60, "D") + _tooth_side(718, 210, 92, "6", fill=m, crown=54))
    p.append('<path d="M574 158 Q600 150 618 160 Q640 150 668 158 L662 206 H580 Z" fill="#cbd5e1" stroke="#475569" stroke-width="2"/><text x="621" y="190" font-size="14" font-weight="700" text-anchor="middle" fill="#0b1329">PONTIC</text><path d="M576 180 V160 H534" fill="none" stroke="#fbbf24" stroke-width="5"/>')
    p.append(_arrow(524, 132, 546, 155, "#fbbf24") + _lines(520, 124, ["Occlusal rest on D"], 15, 20, "#fde68a", "middle"))
    p.append(_lines(607, 324, ["Crown on the first permanent molar only", "No tooth preparation", "Pontic welded, then soldered"], 15, 25, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


def _svg_ch35_brauer():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="BRAUER'S CLASSES OF REMOVABLE SPACE MAINTAINERS (TPD p443)")]
    R, L = [(62, -30), (69, 0)], [(-62, -30), (-69, 0)]
    F = [(-33, -72), (-12, -80), (12, -80), (33, -72)]
    ALL = R + L + F + [(-51, -55), (51, -55)]
    data = [("CLASS 1", "Unilateral posterior", "Upper", R), ("CLASS 3", "Bilateral posterior", "Upper", R + L), ("CLASS 5", "Anterior and posterior", "Upper", R + L + F), ("CLASS 7", "Any anterior", "Upper or lower", F[1:2]),
            ("CLASS 2", "Unilateral posterior", "Lower", R), ("CLASS 4", "Bilateral posterior", "Lower", R + L), ("CLASS 6", "Anterior and posterior", "Lower", R + L + F), ("CLASS 8", "Complete primary", "All teeth", ALL)]
    for i, (a, b, j, g) in enumerate(data):
        x, y = 20 + (i % 4) * 197, 46 + (i // 4) * 196
        up = j != "Lower"
        e = "".join(f'<ellipse cx="{u}" cy="{v}" rx="13" ry="13" fill="#f43f5e" stroke="#fecdd3" stroke-width="1.5"/>' for u, v in g)
        # the four primary teeth and incisors only: hide the permanent molar position
        e += '<ellipse cx="-74" cy="38" rx="17" ry="18" fill="#9f4456"/><ellipse cx="74" cy="38" rx="17" ry="18" fill="#9f4456"/>'
        arch = _palate(0, 0, 0.72, extra=e)
        p.append(_panel(x, y, 188, 186, a + ": " + j.upper(), "#38bdf8" if up else "#fbbf24"))
        p.append(f'<g transform="translate({x + 94},{y + (98 if up else 84)}) scale(1,{1 if up else -1})">{arch}</g>')
        p.append(_lines(x + 94, y + 172, [b], 14.5, 18, "#e2e8f0", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch35_gerber():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="GERBER SPACE REGAINER, SEEN FROM ABOVE (TPD p446)")]
    p.append(_panel(20, 48, 780, 240, "OPEN COIL SPRINGS PUSH THE MOLAR DISTALLY", "#38bdf8"))
    p.append('<path d="M40 110 Q400 92 780 110 V250 Q400 232 40 250 Z" fill="#9f4456" stroke="#fda4af"/><ellipse cx="120" cy="176" rx="48" ry="42" fill="#f8fafc" stroke="#475569" stroke-width="2"/><rect x="560" y="116" width="140" height="120" rx="34" fill="#f8fafc" stroke="#94a3b8" stroke-width="10"/>')
    p.append('<text x="120" y="182" font-size="18" font-weight="700" text-anchor="middle" fill="#0b1329">4</text><text x="630" y="183" font-size="20" font-weight="700" text-anchor="middle" fill="#0b1329">6</text><ellipse cx="300" cy="176" rx="38" ry="24" fill="#fde68a" stroke="#a16207" stroke-width="2"/><text x="300" y="182" font-size="16" font-weight="700" text-anchor="middle" fill="#0b1329">5</text>')
    for y in (128, 224):
        p.append(f'<path d="M172 {y} H480" stroke="#f8fafc" stroke-width="5"/><rect x="430" y="{y - 9}" width="150" height="18" rx="4" fill="#64748b" stroke="#e2e8f0" stroke-width="2"/><rect x="334" y="{y - 11}" width="10" height="22" fill="#f43f5e" stroke="#fecdd3"/>')
        p.append('<path d="' + "".join(f"M{348 + k * 10} {y + 10} L{354 + k * 10} {y - 10} " for k in range(8)) + '" stroke="#fbbf24" stroke-width="3.5"/>')
    p.append('<path d="M174 128 Q160 176 174 224" fill="none" stroke="#f8fafc" stroke-width="5"/>')
    p.append(_arrow(712, 176, 772, 176, "#34d399"))
    p.append(_lines(225, 92, ["U wire touches the mesial tooth"], 14, 18, "#e2e8f0", "middle") + _lines(505, 92, ["U tube on the band"], 14, 18, "#cbd5e1", "middle"))
    p.append(_lines(339, 268, ["Stop"], 14, 18, "#fda4af", "middle") + _lines(400, 268, ["Coil spring"], 14, 18, "#fde68a"))
    p.append(_box(60, 306, 700, 100, "#fbbf24", [("SPRING LENGTH", "#fbbf24", True), ("distance from stop to end of tube + space to regain + 1 to 2 mm", "#e2e8f0", False), ("then compress the spring to seat the appliance", "#e2e8f0", False)], 17) + '</svg>')
    return "".join(p)


def _svg_ch36_selection():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="SERIAL EXTRACTION: CASE SELECTION (TPD p450; TOP p417-418)")]
    p.append(_panel(20, 48, 260, 376, "SUITABLE", "#34d399") + _lines(38, 104, ["Class I molars, both sides", "Good facial profile", "Crowding 8 to 10 mm or more", "All teeth present and sound", "Midlines coincide", "No open bite, no deep bite", "Early mixed dentition"], 15.5, 44))
    p.append(_panel(290, 48, 260, 376, "UNSUITABLE", "#f43f5e") + _lines(308, 104, ["Severe Class II or III", "Mild crowding, spaced arch", "Missing lower second premolar", "Carious first molars", "Cleft lip and palate", "Deep bite, open bite", "Crossbite, rotations"], 15.5, 44))
    p.append(_panel(560, 48, 240, 376, "DITCHING", "#fbbf24") + _gum(576, 240, 208, 90))
    p.append(_tooth_side(651, 240, 36, "3", False, 14, two=False) + _tooth_side(709, 240, 38, "5", False, -14, two=False))
    p.append('<path d="M680 222 L662 290 M680 222 L698 290" fill="none" stroke="#fbbf24" stroke-width="2.5" stroke-dasharray="5,4"/>')
    p.append(_lines(680, 112, ["Crowns tip together,", "a space stays below"], 14.5, 20, "#fde68a", "middle") + _arrow(680, 142, 680, 178, "#fbbf24"))
    p.append(_lines(680, 360, ["Canine leans distally", "Second premolar leans mesially"], 14, 24, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


def _svg_ch36_methods():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="FOUR SEQUENCES OF SERIAL EXTRACTION (TPD p451-454)")]
    T = {"B": ("B", "lateral incisors"), "C": ("C", "canines"), "D": ("D", "first molars"), "4": ("4", "first premolars"), "C4": ("C + 4", "together"), "3": ("3", "canines align")}
    rows = [("DEWEL", "C-D-4", "#38bdf8", ["C", "D", "4"], ["8-9 yr", "1 year", "erupting"]),
            ("TWEED", "D-C-4", "#fbbf24", ["D", "C4"], ["8 yr", "4-10 mo"]),
            ("NANCE", "D-4-C", "#34d399", ["D", "4", "C"], ["first", "then", "last"]),
            ("MOYER", "B-C-D-4", "#f43f5e", ["B", "C", "D", "4"], ["first", "7-8 mo", "then", "7-8 mo"])]
    for i, (n, s, c, st, iv) in enumerate(rows):
        y = 54 + i * 88
        p.append(_box(20, y, 128, 70, c, [(n, c, True), (s, "#e2e8f0", True)], 17))
        for k, (t, v) in enumerate(zip(st, iv)):
            x = 226 + k * 152
            p.append(_arrow(x - 76, y + 35, x - 3, y + 35, c) + f'<text x="{x - 40}" y="{y + 25}" fill="#cbd5e1" font-size="13" text-anchor="middle">{v}</text>')
            p.append(_box(x, y + 3, 74, 64, c, [(T[t][0], "#ffffff", True)], 20))
    p.append(_lines(560, 172, ["C is kept to hold back the canine,", "then removed with the premolar"], 14, 20, "#fde68a"))
    p.append(_box(20, 412, 780, 52, "#94a3b8", [("B lateral incisor | C canine | D first molar (deciduous) | 4 first premolar", "#e2e8f0", True), ("Every tooth is removed in all four quadrants; recheck the case before taking 4", "#cbd5e1", False)], 14.5) + '</svg>')
    return "".join(p)


def _svg_ch36_types():
    p = [_SVG_OPEN.format(w=820, h=400), _TITLE.format(x=410, t="SERIAL, TIMELY AND WILKINSON'S EXTRACTION (TOP p416-419)")]
    def x_mark(x, y):
        return f'<path d="M{x - 15} {y - 15} L{x + 15} {y + 15} M{x + 15} {y - 15} L{x - 15} {y + 15}" stroke="#f43f5e" stroke-width="5"/>'
    for x, t, c in ((20, "SERIAL", "#38bdf8"), (285, "TIMELY", "#34d399"), (550, "WILKINSON'S", "#fbbf24")):
        p.append(_panel(x, 48, 250, 336, t, c) + _gum(x + 12, 180, 226, 90))
    for x in (20, 285):
        p.append(_tooth_side(x + 58, 180, 36, "", two=False, root=50) + _tooth_side(x + 126, 180, 54, "", root=44) + _lines(x + 32, 160, ["C"], 16, 18, "#fda4af", "middle") + _lines(x + 90, 160, ["D"], 16, 18, "#fda4af", "middle") + _tooth_side(x + 198, 180, 60, "E", root=50) + x_mark(x + 58, 154) + x_mark(x + 126, 154))
        p.append(_tooth_side(x + 126, 262, 34, "", False, 0, "#fde68a", 38, 0, False) + _lines(x + 94, 252, ["4"], 16, 18, "#fde68a", "middle"))
    p.append(x_mark(146, 246))
    p.append(_lines(145, 104, ["C, D and then 4"], 15.5, 20, "#7dd3fc", "middle") + _lines(410, 104, ["Deciduous teeth only"], 15.5, 20, "#6ee7b7", "middle") + _lines(675, 104, ["First permanent molar"], 15.5, 20, "#fde68a", "middle"))
    p.append(_tooth_side(590, 180, 38, "5", two=False, root=50) + _tooth_side(660, 180, 66, "", root=52) + _lines(714, 160, ["6"], 16, 18, "#fda4af", "middle") + _tooth_side(746, 236, 62, "7", False, -8, "#fde68a", 44, 26) + x_mark(660, 152) + _arrow(716, 246, 676, 246, "#fbbf24"))
    p.append(_lines(145, 304, ["Anterior crowding", "10 mm or more", "Kjellgren 1929"], 15, 25, "#e2e8f0", "middle") + _lines(410, 304, ["Crowding 4 to 9 mm", "Add a space maintainer", "Stemm 1973"], 15, 25, "#e2e8f0", "middle") + _lines(675, 304, ["Posterior crowding", "Before 7 erupts", "Check inclination of 5"], 15, 25, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


_C31 = {"S": (160, 85), "N": (330, 60), "Or": (318, 150), "Po": (100, 150), "Ba": (122, 196), "ANS": (354, 216), "PNS": (222, 222),
        "A": (333, 234), "B": (317, 334), "Pog": (322, 378), "Gn": (317, 392), "Me": (304, 398), "Go": (138, 330),
        "U1": (346, 290), "U1a": (320, 238), "L1": (336, 282), "L1a": (307, 340), "M": (236, 296)}


def _ceph31(names=(), side=None):
    """Original schematic lateral tracing on a 420 x 420 field."""
    side = side or {}
    p = ['<path d="M348 14 Q338 44 344 64 Q372 128 402 186 Q408 206 370 220 Q392 250 382 268 L364 280 Q388 290 376 312 Q350 324 356 350 Q364 392 330 412" fill="none" stroke="#e0a98f" stroke-width="2.5"/>'
         '<path d="M330 60 Q250 40 176 76 Q178 98 160 98 Q142 96 146 76 L122 196" fill="none" stroke="#94a3b8" stroke-width="2"/>'
         '<path d="M330 60 L348 92 M318 150 Q290 146 292 100" fill="none" stroke="#94a3b8" stroke-width="2"/>'
         '<path d="M222 222 L354 216 Q330 226 333 240 L330 256 Q280 236 222 222 Z" fill="#13223e" stroke="#cbd5e1" stroke-width="2"/>'
         '<path d="M126 172 Q112 160 126 152 Q142 152 142 172 L172 214 Q186 214 192 196 Q202 236 206 292 L300 312 Q322 322 317 334 Q312 352 322 376 Q322 392 304 398 Q220 368 138 330 Q122 260 126 172 Z" fill="#13223e" stroke="#cbd5e1" stroke-width="2"/>'
         '<path d="M320 238 Q344 258 346 290 L338 288 Q322 262 316 242 Z" fill="#f8fafc" stroke="#475569"/><path d="M307 340 Q314 306 330 282 L337 284 Q336 312 313 340 Z" fill="#f8fafc" stroke="#475569"/>'
         '<rect x="220" y="268" width="32" height="24" rx="5" fill="#f8fafc" stroke="#475569"/><rect x="224" y="294" width="32" height="24" rx="5" fill="#e2e8f0" stroke="#475569"/>']
    for n in names:
        x, y = _C31[n]
        dx, dy, a = side.get(n, (9, -7, "start"))
        p.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#fbbf24"/><text x="{x + dx}" y="{y + dy}" fill="#fde68a" font-size="15" font-weight="700" text-anchor="{a}">{n}</text>')
    return "".join(p)


def _cl31(a, b, col, e1=0.0, e2=0.0, dash=False):
    """Line through two landmarks, extended by a fraction at each end."""
    (x1, y1), (x2, y2) = _C31[a], _C31[b]
    dx, dy = x2 - x1, y2 - y1
    d = ' stroke-dasharray="6,4"' if dash else ''
    return f'<line x1="{x1 - e1 * dx:.0f}" y1="{y1 - e1 * dy:.0f}" x2="{x2 + e2 * dx:.0f}" y2="{y2 + e2 * dy:.0f}" stroke="{col}" stroke-width="2.6"{d}/>'


_S31 = {"S": (-10, 4, "end"), "N": (-8, -8, "end"), "Po": (-2, -10, "middle"), "Ba": (-10, 16, "end"), "PNS": (-6, 20, "middle"), "ANS": (8, 0, "start"),
        "A": (-10, 14, "end"), "B": (-10, 2, "end"), "Pog": (-12, 2, "end"), "Gn": (10, 14, "start"), "Me": (-6, 20, "middle"), "Go": (-10, 6, "end"), "Or": (-10, 20, "end")}


def _svg_ch31_cephalostat():
    p = [_SVG_OPEN.format(w=820, h=420), _TITLE.format(x=410, t="LATERAL CEPHALOSTAT SET-UP (TPD p371)")]
    p.append(_panel(20, 48, 480, 356, "SEEN FROM IN FRONT", "#38bdf8"))
    p.append(_box(36, 178, 92, 62, "#fbbf24", [("X-ray", "#fde68a", True), ("source", "#fde68a", True)], 16))
    p.append('<path d="M250 170 Q250 104 306 104 Q362 104 362 170 L360 236 Q350 296 306 306 Q262 296 252 236 Z" fill="#13223e" stroke="#e0a98f" stroke-width="2.5"/>'
             '<path d="M274 188 Q286 178 298 188 M314 188 Q326 178 338 188 M306 194 L300 228 L312 228 M288 262 Q306 270 324 262" fill="none" stroke="#e0a98f" stroke-width="2.2"/>'
             '<rect x="226" y="202" width="26" height="14" rx="4" fill="#34d399"/><rect x="360" y="202" width="26" height="14" rx="4" fill="#34d399"/>'
             '<rect x="303" y="84" width="7" height="86" fill="#a78bfa"/><rect x="297" y="162" width="19" height="13" rx="4" fill="#a78bfa"/>'
             '<rect x="398" y="104" width="16" height="210" rx="3" fill="#38bdf8"/>')
    p.append(_arrow(130, 209, 224, 209, "#fbbf24") + '<path d="M36 384 H484" stroke="#94a3b8" stroke-width="3"/>')
    p.append(_lines(174, 238, ["Beam at", "ear rod level"], 15, 19, "#fde68a", "middle") + _lines(322, 94, ["Nasal piece"], 15, 18, "#c4b5fd") + _lines(424, 130, ["Film"], 15, 18, "#7dd3fc"))
    p.append(_lines(306, 334, ["Ear rods hold both sides"], 15, 18, "#6ee7b7", "middle") + _lines(260, 374, ["Floor: parallel to the Frankfort plane"], 15, 18, "#e2e8f0", "middle"))
    p.append(_panel(514, 48, 286, 356, "STEPS", "#f43f5e") + _lines(530, 106, ["1. Seat ear rods, nasal piece", "2. Frankfort plane parallel", "    to the floor", "3. Film close to the patient", "4. Beam perpendicular to film", "5. Trace on a view-box", "6. Mark points, draw planes", "7. Measure lines and angles"], 16, 36) + '</svg>')
    return "".join(p)


def _svg_ch31_landmarks():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="LATERAL LANDMARKS AND PLANES (TPD p372-375)")]
    p.append(_panel(20, 46, 480, 430, "SCHEMATIC TRACING, NOT TO SCALE", "#38bdf8") + '<g transform="translate(66,66) scale(0.96)">')
    p.append(_ceph31())
    p.append(_cl31("S", "N", "#a78bfa", 0.2, 0.15) + _cl31("Po", "Or", "#34d399", 0.18, 0.3) + _cl31("PNS", "ANS", "#38bdf8", 0.3, 0.2) + _cl31("Go", "Me", "#f43f5e", 0.25, 0.25) + _cl31("Ba", "N", "#94a3b8", 0, 0, True))
    p.append('<line x1="180" y1="291" x2="378" y2="284" stroke="#fbbf24" stroke-width="2.6"/>')
    p.append(_ceph31_points(["S", "N", "Po", "Or", "Ba", "ANS", "PNS", "A", "B", "Pog", "Gn", "Me", "Go"]) + '</g>')
    p.append(_panel(514, 46, 286, 430, "PLANES", "#f43f5e"))
    for i, (c, t) in enumerate((("#a78bfa", "SN: sella to nasion"), ("#34d399", "Frankfort: Po to Or"), ("#94a3b8", "BN: basion to nasion"), ("#38bdf8", "Palatal: ANS to PNS"), ("#fbbf24", "Occlusal: between teeth"), ("#f43f5e", "Mandibular: lower border"))):
        y = 100 + i * 33
        p.append(f'<line x1="530" y1="{y - 5}" x2="560" y2="{y - 5}" stroke="{c}" stroke-width="4"/>' + _lines(570, y, [t], 16, 18))
    p.append(_lines(530, 312, ["S: middle of pituitary fossa", "A: deepest point on maxilla", "B: deepest point above chin", "Pog: front of chin", "Me: bottom of symphysis", "Gn: between Pog and Me"], 16, 28, "#fde68a") + '</svg>')
    return "".join(p)


def _ceph31_points(names):
    p = []
    for n in names:
        x, y = _C31[n]
        dx, dy, a = _S31.get(n, (9, -7, "start"))
        p.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#fbbf24"/><text x="{x + dx}" y="{y + dy}" fill="#fde68a" font-size="16" font-weight="700" text-anchor="{a}" stroke="#0b1329" stroke-width="3" paint-order="stroke">{n}</text>')
    return "".join(p)


def _svg_ch31_downs():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="DOWNS ANALYSIS (TPD p376-379)")]
    p.append(_panel(20, 46, 480, 430, "LINES FOR THE FIVE SKELETAL ANGLES", "#38bdf8") + '<g transform="translate(66,66) scale(0.96)">')
    p.append(_ceph31())
    p.append(_cl31("Po", "Or", "#34d399", 0.18, 0.3) + _cl31("N", "Pog", "#f8fafc", 0, 0.06) + _cl31("N", "A", "#38bdf8") + _cl31("A", "Pog", "#38bdf8") + _cl31("Go", "Me", "#f43f5e", 0.25, 0.25) + _cl31("S", "Gn", "#fbbf24", 0, 0.03, True) + _cl31("A", "B", "#f472b6", 0.1, 0.1, True))
    p.append(_ceph31_points(["S", "N", "Po", "Or", "A", "B", "Pog", "Gn", "Me", "Go"]) + '</g>')
    p.append(_panel(514, 46, 286, 430, "MEAN VALUES (DEGREES)", "#f43f5e"))
    p.append(_lines(530, 98, ["SKELETAL"], 15, 18, "#fda4af") + _lines(530, 294, ["DENTAL"], 15, 18, "#fda4af"))
    for y0, rows in ((126, (("Facial angle", "87.8"), ("Angle of convexity", "0"), ("A-B plane angle", "-4.6"), ("Mandibular plane", "21.9"), ("Y-axis", "59"))), (322, (("Occlusal plane cant", "9.3"), ("Interincisal", "135.4"), ("L1 to occlusal plane", "14.5"), ("L1 to mandibular", "1.4"), ("U1 to A-Pog", "2.7 mm")))):
        for i, (a, b) in enumerate(rows):
            p.append(_lines(530, y0 + i * 30, [a], 16, 18) + _lines(784, y0 + i * 30, [b], 16, 18, "#fde68a", "end"))
    return "".join(p) + '</svg>'


def _svg_ch31_steiner():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="STEINER, TWEED AND WITS (TPD p379-382)")]
    p.append(_panel(20, 48, 256, 396, "STEINER AT NASION", "#38bdf8") + _panel(286, 48, 262, 396, "TWEED TRIANGLE", "#fbbf24") + _panel(558, 48, 242, 396, "WITS APPRAISAL", "#34d399"))
    p.append('<path d="M58 128 L216 104" stroke="#a78bfa" stroke-width="3"/><path d="M216 104 L212 226" stroke="#38bdf8" stroke-width="3"/><path d="M216 104 L184 306" stroke="#f43f5e" stroke-width="3"/>')
    for x, y, n, dx, dy in ((58, 128, "S", -8, -12), (216, 104, "N", 14, -4), (212, 226, "A", 18, 6), (184, 306, "B", 16, 8)):
        p.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#fbbf24"/>' + _lines(x + dx, y + dy, [n], 17, 18, "#fde68a", "middle"))
    p.append(_lines(148, 346, ["SNA 82 | SNB 80", "ANB 2 degrees", "SN to Go-Gn: 32"], 16, 28, "#e2e8f0", "middle"))
    p.append('<path d="M304 130 H524" stroke="#34d399" stroke-width="3"/><path d="M304 130 L485 214" stroke="#f43f5e" stroke-width="3"/><path d="M485 214 L524 130" stroke="#f8fafc" stroke-width="3"/><path d="M470 207 L476 194 L491 201" fill="none" stroke="#94a3b8" stroke-width="2"/>')
    p.append(_lines(414, 118, ["Frankfort plane"], 15, 18, "#6ee7b7", "middle") + _lines(366, 147, ["FMA 25"], 15, 18, "#fde68a") + _lines(512, 147, ["FMIA 65"], 15, 18, "#fde68a", "end") + _lines(485, 238, ["IMPA 90"], 15, 18, "#fde68a", "middle") + _lines(304, 224, ["Mandibular plane"], 15, 18, "#fda4af") + _lines(417, 284, ["White line: long axis", "of lower incisor"], 15, 20, "#f8fafc", "middle"))
    p.append(_lines(417, 346, ["25 + 90 + 65 = 180", "Average values", "Tweed, 1946"], 16, 28, "#e2e8f0", "middle"))
    p.append('<path d="M574 206 H784" stroke="#a78bfa" stroke-width="3"/><path d="M716 124 V206 M670 286 V206" stroke="#38bdf8" stroke-width="2.5" stroke-dasharray="6,4"/><circle cx="716" cy="124" r="5" fill="#fbbf24"/><circle cx="670" cy="286" r="5" fill="#fbbf24"/><circle cx="716" cy="206" r="5" fill="#f8fafc"/><circle cx="670" cy="206" r="5" fill="#f8fafc"/>')
    p.append(_lines(732, 128, ["A"], 17, 18, "#fde68a") + _lines(686, 294, ["B"], 17, 18, "#fde68a") + _lines(722, 228, ["AO"], 16, 18) + _lines(660, 196, ["BO"], 16, 18, "#e2e8f0", "end") + _lines(576, 226, ["Occlusal plane"], 13, 18, "#c4b5fd"))
    p.append(_lines(679, 346, ["Class II: BO behind AO", "(shown here)", "Class III: BO ahead"], 16, 28, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


def _svg_ch32_profiles():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="THREE FACIAL PROFILES (TOP p375-376)")]
    rows = ((20, "STRAIGHT", "#34d399", 0, 0, ["Normal profile", "Nasolabial angle 110", "Hand is level"]),
            (285, "CONVEX", "#fbbf24", 6, -26, ["Class II, usually from a", "mandible set back", "Hand points upward"]),
            (550, "CONCAVE", "#f43f5e", -12, 14, ["Class III: maxilla back", "or mandible forward", "Hand points downward"]))
    for x, t, c, a, b, tx in rows:
        p.append(_panel(x, 48, 250, 376, t, c))
        ox = x + 128
        p.append(f'<path d="M{ox - 78} 90 Q{ox - 6} 84 {ox - 2} 122 Q{ox - 8} 138 {ox} 148 Q{ox + 24} 178 {ox + 34 + a / 2} 196 Q{ox + 34 + a / 2} 206 {ox + 6 + a} 208 Q{ox + 22 + a} 222 {ox + 16 + a} 234 L{ox + 4 + a} 238 Q{ox + 16 + b} 246 {ox + 10 + b} 258 Q{ox - 4 + b} 266 {ox + 6 + b} 284 Q{ox + 8 + b} 304 {ox - 22 + b} 308 L{ox - 72} 296" fill="#13223e" stroke="#e0a98f" stroke-width="3"/>')
        ax, bx = ox + 2 + a, ox - 2 + b
        p.append(f'<path d="M{ox - 2} 124 L{ax} 212 L{bx} 288" fill="none" stroke="{c}" stroke-width="2.5" stroke-dasharray="6,4"/>')
        p.append(f'<circle cx="{ax}" cy="212" r="5" fill="#fde68a"/><circle cx="{bx - 2}" cy="266" r="5" fill="#fde68a"/>' + _lines(ax - 12, 217, ["A"], 16, 18, "#fde68a", "end") + _lines(bx - 14, 271, ["B"], 16, 18, "#fde68a", "end"))
        p.append(_lines(x + 125, 346, tx, 16, 26, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch32_planes():
    p = [_SVG_OPEN.format(w=820, h=420), _TITLE.format(x=410, t="TERMINAL PLANES OF THE SECOND PRIMARY MOLARS (TOP p384)")]
    rows = ((20, "MESIAL STEP 49%", "#34d399", -20, ["Mild step: best chance", "of Class I", "Large step: Class III"]),
            (285, "FLUSH PLANE 37%", "#38bdf8", 0, ["Starts end on", "Very good chance", "of Class I later"]),
            (550, "DISTAL STEP 14%", "#f43f5e", 22, ["Class II molars", "Growth and leeway space", "do not correct it"]))
    for x, t, c, s, tx in rows:
        p.append(_panel(x, 48, 250, 356, t, c) + _lines(x + 14, 96, ["front"], 14, 18, "#94a3b8") + _lines(x + 236, 96, ["back"], 14, 18, "#94a3b8", "end"))
        p.append(_tooth_side(x + 110, 152, 74, "E", True, crown=44, root=40) + _tooth_side(x + 110 + s, 246, 74, "E", False, crown=44, root=40, fill="#e2e8f0"))
        u, l = x + 147, x + 147 + s
        p.append(f'<path d="M{u} 108 V199 M{l} 199 V288" stroke="{c}" stroke-width="3.5"/><path d="M{u} 199 H{l}" stroke="{c}" stroke-width="3.5"/>')
        p.append(_lines(x + 236, 160, ["upper"], 14, 18, "#cbd5e1", "end") + _lines(x + 236, 262, ["lower"], 14, 18, "#cbd5e1", "end"))
        p.append(_lines(x + 125, 328, tx, 16, 25, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch32_locked():
    p = [_SVG_OPEN.format(w=820, h=420), _TITLE.format(x=410, t="LOCKED FIRST PERMANENT MOLAR (TPD p388)")]
    rows = ((20, "SLIGHT LOCK", "#34d399", ["Often frees itself", "Pass a ligature wire", "or a separator"]),
            (285, "DEEP LOCK", "#fbbf24", ["Slice the distal", "surface of E", "to guide 6"]),
            (550, "E ROOT RESORBED", "#f43f5e", ["Extract E", "Hold the space for", "the second premolar"]))
    for i, (x, t, c, tx) in enumerate(rows):
        p.append(_panel(x, 48, 250, 356, t, c) + _gum(x + 12, 190, 226, 110))
        if i < 2:
            p.append(_tooth_side(x + 84, 190, 76, "E", root=62))
        else:
            p.append(_tooth_side(x + 84, 190, 76, "E", root=40, op=0.45) + f'<path d="M{x + 56} 140 L{x + 112} 196 M{x + 112} 140 L{x + 56} 196" stroke="#f43f5e" stroke-width="5"/>')
        dy = (206, 226, 232)[i]
        p.append(_tooth_side(x + 172, dy, 84, "6", False, -16, "#fde68a", 46, 40))
        if i == 0:
            p.append(f'<circle cx="{x + 129}" cy="172" r="7" fill="none" stroke="#38bdf8" stroke-width="4"/>' + _lines(x + 150, 116, ["separator"], 15, 18, "#7dd3fc", "middle") + _arrow(x + 142, 124, x + 131, 160, "#38bdf8"))
        if i == 1:
            p.append(f'<path d="M{x + 113} 128 L{x + 109} 196" stroke="#f43f5e" stroke-width="4"/>' + _lines(x + 156, 112, ["slice here"], 15, 18, "#fda4af", "middle") + _arrow(x + 140, 118, x + 117, 138, "#f43f5e"))
        p.append(_lines(x + 125, 332, tx, 16, 25, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch32_flow():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="INTERCEPTIVE ORTHODONTICS: SEVEN PROCEDURES (TPD p389-395)")]
    p.append(_box(250, 48, 320, 52, "#fbbf24", [("DEVELOPING MALOCCLUSION", "#fde68a", True), ("secondary level of prevention", "#e2e8f0", False)], 16))
    cells = [("Serial extraction", "C, D, then 4", "#38bdf8"), ("Developing crossbite", "tongue blade, Catalan", "#38bdf8"), ("Abnormal habits", "thumb, tongue, mouth", "#38bdf8"), ("Space regaining", "distalize the first molar", "#38bdf8"),
             ("Muscle exercises", "lips, tongue, masseter", "#34d399"), ("Skeletal malrelation", "headgear, FR, chin cup", "#34d399"), ("Remove barriers", "soft tissue or bone", "#34d399")]
    p.append('<path d="M410 100 V122 M114 122 H707 M114 122 V144 M311 122 V144 M509 122 V144 M707 122 V144" stroke="#94a3b8" stroke-width="2" fill="none"/>')
    for i, (a, b, c) in enumerate(cells[:4]):
        p.append(_box(20 + i * 197.5, 146, 188, 84, c, [(a, "#ffffff", True), (b, "#cbd5e1", False)], 15))
    p.append('<path d="M410 122 V262 M158 262 H662 M158 262 V282 M410 262 V282 M662 262 V282" stroke="#94a3b8" stroke-width="2" fill="none"/>')
    for i, (a, b, c) in enumerate(cells[4:]):
        p.append(_box(40 + i * 252, 284, 236, 78, c, [(a, "#ffffff", True), (b, "#cbd5e1", False)], 16))
    p.append(_box(40, 384, 740, 48, "#f43f5e", [("Goal (Graber): restore a normal function", "#fecdd3", True)], 17) + '</svg>')
    return "".join(p)


def _svg_ch32_crowding():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="CROWDING: HOW MUCH, WHAT TO DO (TOP p416-419)")]
    for i, (a, b, d, c) in enumerate((("UNDER 2 mm", "Observe", "spaced arch", "#34d399"), ("UP TO 3-4 mm", "Disk canines", "then fluoride", "#38bdf8"), ("4 TO 9 mm", "Timely extraction", "deciduous only", "#fbbf24"), ("10 mm OR MORE", "Serial extraction", "C, D, then 4", "#f43f5e"))):
        x = 20 + i * 197.5
        p.append(_box(x, 50, 188, 92, c, [(a, c, True), (b, "#ffffff", True), (d, "#cbd5e1", False)], 16))
    p.append(_panel(20, 160, 485, 274, "DISKING THE MESIAL SURFACE OF THE DECIDUOUS CANINES", "#38bdf8") + _gum(36, 312, 453, 74))
    for x, l, w, f in ((82, "C", 46, "#fde68a"), (140, "2", 48, "#f8fafc"), (190, "1", 44, "#f8fafc"), (238, "1", 44, "#f8fafc"), (288, "2", 48, "#f8fafc"), (346, "C", 46, "#fde68a")):
        p.append(_tooth_side(x, 312 + (8 if l == "2" else 0), w, l, False, {140: 12, 288: -12}.get(x, 0), f, 58, 40, False))
    p.append('<path d="M108 250 V312 M320 250 V312" stroke="#f43f5e" stroke-width="5"/>')
    p.append(_lines(40, 214, ["Cut the mesial side only"], 15, 18, "#fda4af") + _arrow(112, 222, 109, 246, "#f43f5e") + _arrow(210, 222, 316, 248, "#f43f5e"))
    p.append(_lines(262, 412, ["169L bur or disking strip; the tongue aligns the incisors"], 15, 18, "#e2e8f0", "middle"))
    p.append(_panel(520, 160, 280, 274, "WILL IT CORRECT ITSELF?", "#34d399") + _lines(536, 218, ["Spacing between primary teeth", "Intercanine width", "  28 mm or more: little risk", "  under 26 mm: crowding", "Forward incisor inclination", "Permanent to primary size ratio"], 15.5, 34) + '</svg>')
    return "".join(p)


def _svg_ch32_crossbite():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="CORRECTING AN ANTERIOR CROSSBITE (TPD p391; TOP p420)")]
    for x, t, c in ((20, "CROSSBITE", "#f43f5e"), (285, "TONGUE BLADE", "#34d399"), (550, "INCLINED PLANE", "#fbbf24")):
        p.append(_panel(x, 48, 250, 406, t, c) + _lines(x + 14, 98, ["lip"], 14, 18, "#94a3b8") + _lines(x + 236, 98, ["tongue"], 14, 18, "#94a3b8", "end"))
    p.append(_tooth_side(166, 160, 36, "", True, 0, crown=62, root=56, two=False) + _tooth_side(120, 280, 34, "", False, 0, "#e2e8f0", 66, 50, False))
    p.append(_lines(202, 190, ["upper"], 15, 18) + _lines(96, 262, ["lower"], 15, 18, "#e2e8f0", "end") + _lines(145, 368, ["Upper incisor bites", "behind the lower one", "Often a single tooth"], 16, 26, "#e2e8f0", "middle"))
    p.append(_tooth_side(434, 160, 36, "", True, 0, crown=62, root=56, two=False) + _tooth_side(386, 292, 34, "", False, 0, "#e2e8f0", 66, 50, False))
    p.append('<path d="M330 286 L470 170" stroke="#d6a56a" stroke-width="11" stroke-linecap="round"/>' + _arrow(418, 130, 372, 130, "#34d399"))
    p.append(_lines(410, 368, ["Blade at 45 degrees", "Lower incisor is the fulcrum", "1-2 h a day, 10-14 days"], 16, 26, "#e2e8f0", "middle"))
    p.append(_tooth_side(684, 160, 36, "", True, 0, crown=62, root=56, two=False) + _tooth_side(652, 300, 34, "", False, 0, "#e2e8f0", 66, 44, False))
    p.append('<path d="M626 290 L626 262 Q628 252 640 248 L712 176 L720 184 L716 290 Q710 296 704 288 L676 262 L670 228 L634 238 L632 290 Z" fill="#f9a8d4" fill-opacity="0.75" stroke="#f472b6" stroke-width="2"/>' + _arrow(664, 130, 618, 130, "#fbbf24"))
    p.append(_lines(675, 368, ["Cemented acrylic, 45 degrees", "Not beyond 2 or 3 weeks:", "it opens the bite"], 16, 26, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch32_diastema():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="LOW FRENUM AND MIDLINE DIASTEMA (TPD p387; TOP p425-428)")]
    p.append(_panel(20, 48, 385, 366, "BEFORE", "#f43f5e") + _panel(415, 48, 385, 366, "AFTER", "#34d399"))
    for x, g in ((212, 22), (607, 0)):
        p.append(f'<rect x="{x - 170}" y="86" width="340" height="118" fill="#e07a8d"/>')
        for s in (-1, 1):
            p.append(f'<path d="M{x + s * (g + 1)} 206 Q{x + s * (g + 32)} 188 {x + s * (g + 64)} 206 L{x + s * (g + 68)} 288 Q{x + s * (g + 34)} 298 {x + s * (g + 1)} 288 Z" fill="#f8fafc" stroke="#475569" stroke-width="2"/>')
            p.append(f'<path d="M{x + s * (g + 72)} 206 Q{x + s * (g + 94)} 192 {x + s * (g + 116)} 206 L{x + s * (g + 118)} 274 Q{x + s * (g + 96)} 284 {x + s * (g + 73)} 274 Z" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>')
    p.append('<path d="M194 86 L230 86 L218 210 Q212 216 206 210 Z" fill="#9f1239" stroke="#fecdd3" stroke-width="1.5"/><path d="M590 86 L624 86 L611 134 Q607 138 603 134 Z" fill="#9f1239" stroke="#fecdd3" stroke-width="1.5"/><path d="M607 140 V194" stroke="#0b1329" stroke-width="2.5" stroke-dasharray="4,5"/>')
    p.append('<path d="M552 262 H662" stroke="#38bdf8" stroke-width="5" stroke-dasharray="9,3"/>')
    p.append(_lines(212, 330, ["Fibrous frenum reaches between the teeth", "Gap over 0.5 mm is a diastema", "Close it partly before surgery"], 16, 28, "#e2e8f0", "middle"))
    p.append(_lines(607, 330, ["Interdental fibrous tissue removed", "Frenum sutured at a higher level", "Blue: bonded lingual wire holds the teeth"], 16, 28, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


def _svg_ch33_tree():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="CLASSIFICATION OF MYOFUNCTIONAL APPLIANCES (TPD p397-398; TOP p428)")]
    p.append(_box(260, 48, 300, 44, "#fbbf24", [("MYOFUNCTIONAL APPLIANCES", "#fde68a", True)], 16))
    p.append('<path d="M410 92 V112 M145 112 H675 M145 112 V130 M410 112 V130 M675 112 V130" stroke="#94a3b8" stroke-width="2" fill="none"/>')
    for x, t, a, b, c in ((20, "TOOTH-BORNE PASSIVE", "Muscle stretch only", "Activator, bionator, Herbst", "#38bdf8"), (285, "TOOTH-BORNE ACTIVE", "Springs or screws added", "Twin block (TOP)", "#34d399"), (550, "TISSUE-BORNE", "Lies in the vestibule", "Frankel regulator", "#f43f5e")):
        p.append(_box(x, 132, 250, 96, c, [(t, c, True), (a, "#e2e8f0", False), (b, "#ffffff", True)], 16))
    for x, t, r in ((20, "BY MUSCLE", ["Myotonic: muscle mass", "Myodynamic: activity"]), (285, "BY REMOVAL", ["Removable: by the patient", "Fixed: by the operator"])):
        p.append(_panel(x, 246, 250, 186, t, "#a78bfa") + _lines(x + 125, 316, r, 16, 40, "#e2e8f0", "middle"))
    p.append(_panel(550, 246, 250, 186, "BY GROUP", "#a78bfa") + _lines(564, 300, ["I: force direct to teeth", "   oral screen", "II: moves the mandible", "   activator, bionator", "III: works from vestibule", "   Frankel, vestibular screen"], 15, 24) + '</svg>')
    return "".join(p)


def _side_jaws33(ox, oy):
    """Lip and incisor side view: front is on the left."""
    return (f'<path d="M{ox - 34} {oy - 96} Q{ox - 40} {oy - 40} {ox - 60} {oy - 14} Q{ox - 52} {oy + 2} {ox - 42} {oy + 2} Q{ox - 66} {oy + 14} {ox - 46} {oy + 40} Q{ox - 38} {oy + 66} {ox - 40} {oy + 96}" fill="none" stroke="#e0a98f" stroke-width="3"/>'
            + _tooth_side(ox + 20, oy - 48, 32, "", True, -8, crown=50, root=50, two=False) + _tooth_side(ox + 30, oy + 56, 28, "", False, -6, "#e2e8f0", 50, 44, False))


def _svg_ch33_screen():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="VESTIBULAR SCREEN AND LIP BUMPER (TPD p398-399, p403)")]
    p.append(_panel(20, 48, 385, 376, "VESTIBULAR SCREEN, SIDE VIEW", "#38bdf8") + _side_jaws33(196, 196))
    p.append('<path d="M178 104 Q170 150 172 196 Q172 246 184 290" fill="none" stroke="#f472b6" stroke-width="9" stroke-linecap="round"/>')
    p.append(_lines(262, 112, ["Touches the", "upper labial fold"], 15, 19, "#f9a8d4") + _arrow(258, 112, 190, 106, "#f472b6") + _lines(262, 284, ["Touches the", "lower labial fold"], 15, 19, "#f9a8d4") + _arrow(258, 286, 194, 288, "#f472b6") + _lines(262, 196, ["Clear of the teeth"], 15, 19, "#fde68a"))
    p.append(_lines(212, 346, ["2 to 3 mm wax relief, self curing acrylic", "No holding ring: it disturbs the lip seal"], 15.5, 28, "#e2e8f0", "middle"))
    p.append(_panel(415, 48, 385, 376, "LIP BUMPER, LOWER ARCH FROM ABOVE", "#fbbf24"))
    pts = [(574, 128), (596, 118), (620, 118), (642, 128), (552, 146), (664, 146), (536, 174), (680, 174), (528, 206), (688, 206)]
    for x, y in pts:
        p.append(f'<circle cx="{x}" cy="{y}" r="12" fill="#f8fafc" stroke="#475569" stroke-width="2"/>')
    for x in (522, 694):
        p.append(f'<rect x="{x - 21}" y="224" width="42" height="42" rx="10" fill="#cbd5e1" stroke="#38bdf8" stroke-width="4"/>')
    p.append('<path d="M494 256 V200 Q500 92 608 86 Q716 92 722 200 V256" fill="none" stroke="#94a3b8" stroke-width="5"/><path d="M546 108 Q608 74 670 108" fill="none" stroke="#f472b6" stroke-width="15" stroke-linecap="round"/><rect x="489" y="236" width="10" height="24" fill="#fbbf24"/><rect x="717" y="236" width="10" height="24" fill="#fbbf24"/>')
    p.append(_lines(608, 180, ["Wire stands clear", "of the incisors"], 15, 19, "#fde68a", "middle") + _lines(608, 292, ["Tube 0.93 mm on the first molar band"], 15, 19, "#fde68a", "middle"))
    p.append(_lines(608, 330, ["Holds the lower lip away", "Tongue guides the incisors forward", "Pushes the molars back"], 15.5, 27, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


def _svg_ch33_activator():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="ACTIVATOR: HOW IT WORKS (TPD p399)")]
    p.append(_panel(20, 48, 440, 376, "SIDE VIEW, FRONT ON THE LEFT", "#38bdf8"))
    p.append('<rect x="100" y="96" width="330" height="62" rx="10" fill="#5b2636"/><rect x="100" y="278" width="316" height="62" rx="10" fill="#5b2636"/>')
    p.append(_tooth_side(116, 156, 32, "", True, 14, crown=48, root=46, two=False) + "".join(_tooth_side(x, 156, w, "", True, crown=38, root=40, two=t) for x, w, t in ((172, 34, False), (222, 40, False), (284, 62, True), (358, 62, True))))
    p.append(_tooth_side(130, 280, 28, "", False, -4, "#e2e8f0", 46, 44, False) + "".join(_tooth_side(x, 280, w, "", False, 0, "#e2e8f0", 38, 40, t) for x, w, t in ((178, 34, False), (228, 40, False), (290, 62, True), (362, 62, True))))
    p.append('<path d="M140 150 L410 150 L410 288 L146 288 L140 226 Z" fill="#f472b6" fill-opacity="0.5" stroke="#f472b6" stroke-width="2"/><path d="M152 172 Q128 122 104 176 Q98 188 104 196" fill="none" stroke="#cbd5e1" stroke-width="4"/>')
    p.append(_arrow(200, 88, 270, 88, "#fbbf24") + _arrow(270, 352, 200, 352, "#34d399") + _lines(282, 93, ["held back"], 15, 18, "#fde68a") + _lines(282, 357, ["forward"], 15, 18, "#6ee7b7"))
    p.append(_lines(36, 150, ["Labial", "bow"], 15, 19, "#e2e8f0") + _lines(272, 226, ["loose acrylic block"], 15.5, 18, "#ffffff", "middle") + _lines(240, 384, ["Condyle adapts by growing", "backward and upward"], 16, 24, "#e2e8f0", "middle"))
    p.append(_panel(475, 48, 325, 376, "CHAIN OF ACTION", "#fbbf24"))
    for i, (t, c) in enumerate((("Loose appliance in the mouth", "#38bdf8"), ("Mandible moves forward to engage", "#38bdf8"), ("Elevator muscles are stretched", "#fbbf24"), ("Kinetic energy", "#fbbf24"), ("New pattern of closure", "#34d399"))):
        y = 84 + i * 54
        p.append(_box(491, y, 293, 38, c, [(t, "#ffffff", True)], 15.5))
        if i < 4:
            p.append(_arrow(637, y + 38, 637, y + 53, "#94a3b8"))
    p.append(_lines(637, 370, ["Bite: 4 to 5 mm forward,", "2 to 3 mm beyond freeway space"], 15.5, 26, "#fde68a", "middle") + '</svg>')
    return "".join(p)


def _svg_ch33_frankel():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="FRANKEL FUNCTION REGULATOR (TPD p400-401)")]
    p.append(_panel(20, 48, 470, 376, "CROSS-SECTION AT THE MOLARS", "#38bdf8"))
    p.append('<path d="M150 80 Q255 172 360 80 L388 80 L388 152 L122 152 L122 80 Z" fill="#5b2636"/><path d="M138 338 L138 300 L200 300 L200 338 Z M310 338 L310 300 L372 300 L372 338 Z" fill="#5b2636"/>')
    p.append(_tooth_side(166, 152, 58, "", True, crown=44, root=46) + _tooth_side(344, 152, 58, "", True, crown=44, root=46) + _tooth_side(168, 302, 56, "", False, 0, "#e2e8f0", 44, 32) + _tooth_side(342, 302, 56, "", False, 0, "#e2e8f0", 44, 32))
    p.append('<path d="M112 92 Q92 200 112 330" fill="none" stroke="#f472b6" stroke-width="10" stroke-linecap="round"/><path d="M398 92 Q418 200 398 330" fill="none" stroke="#f472b6" stroke-width="10" stroke-linecap="round"/><path d="M76 76 Q54 200 76 346 M434 76 Q456 200 434 346" fill="none" stroke="#e0a98f" stroke-width="5"/>')
    p.append(_arrow(140, 126, 106, 106, "#fbbf24") + _arrow(370, 126, 404, 106, "#fbbf24") + _arrow(198, 214, 160, 214, "#34d399") + _arrow(312, 214, 350, 214, "#34d399"))
    p.append(_lines(255, 208, ["tongue pushes", "outward"], 15, 19, "#6ee7b7", "middle") + _lines(255, 368, ["Buccal shields hold the cheeks off", "Pull on the periosteum (yellow) forms bone"], 15.5, 26, "#e2e8f0", "middle"))
    p.append(_panel(505, 48, 295, 376, "PARTS AND TYPES", "#f43f5e") + _lines(521, 102, ["Buccal shield: widens the arch", "Lip pad: relaxes the mentalis", "Lingual pad: mandible forward"], 15.5, 27, "#f9a8d4"))
    p.append(_lines(521, 206, ["FR Ia: Class I, deep bite", "FR Ib: overjet up to 7 mm", "FR Ic: overjet over 7 mm", "FR II: Class II", "FR III: Class III", "FR IV: open bite", "FR V: with headgear"], 15.5, 29) + '</svg>')
    return "".join(p)


def _svg_ch33_bionator():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="BIONATOR SEEN FROM THE PALATE (TPD p401-402)")]
    for x, t, c, rev, tx in ((20, "STANDARD", "#38bdf8", False, ["Class II division 1", "Arch curves to the back", "Front of palate open"]), (285, "CLASS III (REVERSED)", "#f43f5e", True, ["Mandibular prognathism", "Arch curves to the front", "Wire before lower incisors"]), (550, "OPEN BITE", "#34d399", False, ["Tongue thrust", "Acrylic covers the front", "Blocks the tongue"])):
        p.append(_panel(x, 48, 250, 376, t, c))
        cx = x + 125
        p.append(f'<path d="M{cx - 74} 300 L{cx - 70} 190 Q{cx - 56} 96 {cx} 92 Q{cx + 56} 96 {cx + 70} 190 L{cx + 74} 300 L{cx + 38} 300 L{cx + 36} 200 Q{cx + 30} 156 {cx} 152 Q{cx - 30} 156 {cx - 36} 200 L{cx - 38} 300 Z" fill="#13223e" stroke="#475569" stroke-width="1.5"/>')
        for s in (-1, 1):
            p.append(f'<path d="M{cx + s * 42} 192 L{cx + s * 64} 196 L{cx + s * 66} 296 L{cx + s * 42} 296 Z" fill="#f472b6" fill-opacity="0.75"/>')
            for dx, y, r in ((12, 100, 11), (34, 112, 11), (52, 136, 12), (62, 164, 12), (69, 194, 13), (74, 228, 17), (76, 268, 18)):
                p.append(f'<circle cx="{cx + s * (dx + 4)}" cy="{y}" r="{r}" fill="#f8fafc" stroke="#475569" stroke-width="1.5"/>')
        if x == 550:
            p.append(f'<path d="M{cx - 44} 200 Q{cx - 36} 128 {cx} 124 Q{cx + 36} 128 {cx + 44} 200 Q{cx} 160 {cx - 44} 200 Z" fill="#f472b6" fill-opacity="0.75"/>')
        a = f'M{cx - 42} 262 Q{cx - 30} 176 {cx} 172 Q{cx + 30} 176 {cx + 42} 262' if rev else f'M{cx - 42} 204 Q{cx - 34} 286 {cx} 290 Q{cx + 34} 286 {cx + 42} 204'
        p.append(f'<path d="{a}" fill="none" stroke="#fbbf24" stroke-width="5"/><path d="M{cx - 92} 236 Q{cx - 88} 92 {cx} 78 Q{cx + 88} 92 {cx + 92} 236" fill="none" stroke="#cbd5e1" stroke-width="3.5"/>')
        p.append(_lines(cx, 336, tx, 15.5, 25, "#e2e8f0", "middle"))
    p.append(_lines(145, 412, ["Yellow: palatal arch 1.2 mm"], 14.5, 18, "#fde68a", "middle") + _lines(410, 412, ["Grey: vestibular wire 0.9 mm"], 14.5, 18, "#cbd5e1", "middle") + _lines(675, 412, ["Pink: acrylic"], 14.5, 18, "#f9a8d4", "middle") + '</svg>')
    return "".join(p)


def _arches33(ox, oy):
    """Buccal view of both arches, front on the left."""
    p = [f'<rect x="{ox}" y="{oy - 70}" width="330" height="40" rx="8" fill="#5b2636"/><rect x="{ox}" y="{oy + 34}" width="330" height="40" rx="8" fill="#5b2636"/>']
    for x, w, t in ((26, 30, False), (62, 32, False), (102, 36, False), (146, 38, False), (192, 38, False), (246, 58, True), (304, 50, True)):
        p.append(_tooth_side(ox + x, oy - 32, w, "", True, crown=32, root=30, two=t))
        p.append(_tooth_side(ox + x - 4, oy + 36, w - 2, "", False, 0, "#e2e8f0", 32, 30, t))
    return "".join(p)


def _svg_ch33_herbst():
    p = [_SVG_OPEN.format(w=820, h=400), _TITLE.format(x=410, t="FIXED FUNCTIONAL APPLIANCES (TPD p402-403)")]
    p.append(_panel(20, 48, 385, 336, "HERBST: RIGID TUBE AND PLUNGER", "#38bdf8") + _arches33(46, 180))
    p.append('<path d="M190 224 L252 184" stroke="#e2e8f0" stroke-width="7"/><path d="M236 195 L294 157" stroke="#38bdf8" stroke-width="15" stroke-linecap="round"/><circle cx="190" cy="224" r="8" fill="#fbbf24"/><circle cx="294" cy="157" r="8" fill="#fbbf24"/>')
    p.append(_lines(212, 290, ["Tube: upper molar", "Rod: lower first premolar", "Holds the mandible forward"], 16, 28, "#e2e8f0", "middle"))
    p.append(_panel(415, 48, 385, 336, "JASPER JUMPER: FLEXIBLE MODULE", "#34d399") + _arches33(441, 180))
    p.append('<path d="M470 150 H762 M466 212 H758" stroke="#94a3b8" stroke-width="3"/><path d="M560 216 Q640 262 688 154" fill="none" stroke="#34d399" stroke-width="12" stroke-linecap="round"/><path d="M560 216 Q640 262 688 154" fill="none" stroke="#065f46" stroke-width="12" stroke-dasharray="2,5"/><circle cx="560" cy="216" r="8" fill="#fbbf24"/><circle cx="688" cy="154" r="8" fill="#fbbf24"/>')
    p.append(_lines(607, 290, ["Steel coil in polyurethane", "Seven sizes, 26 to 38 mm", "Skeletal 40 : dentoalveolar 60"], 16, 28, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


def _svg_ch33_twinblock():
    p = [_SVG_OPEN.format(w=820, h=410), _TITLE.format(x=410, t="TWIN BLOCK: TWO STAGES (TPD p404-406)")]
    p.append(_panel(20, 48, 385, 346, "STAGE 1: ACTIVE PHASE, 6 TO 9 MONTHS", "#38bdf8"))
    p.append('<rect x="46" y="96" width="330" height="40" rx="8" fill="#5b2636"/><rect x="40" y="232" width="330" height="40" rx="8" fill="#5b2636"/>')
    for x, w, t in ((26, 30, False), (62, 32, False), (102, 36, False), (146, 38, False), (192, 38, False), (246, 58, True), (304, 50, True)):
        p.append(_tooth_side(46 + x, 134, w, "", True, crown=32, root=30, two=t) + _tooth_side(38 + x, 234, w - 2, "", False, 0, "#e2e8f0", 32, 30, t))
    p.append('<path d="M222 152 H376 V206 H242 Z" fill="#f472b6" fill-opacity="0.8" stroke="#f9a8d4" stroke-width="2"/><path d="M112 160 H217 L237 214 H112 Z" fill="#38bdf8" fill-opacity="0.75" stroke="#7dd3fc" stroke-width="2"/>')
    p.append(_lines(312, 186, ["upper block"], 15, 18, "#ffffff", "middle") + _lines(168, 192, ["lower block"], 15, 18, "#ffffff", "middle") + _arrow(228, 284, 150, 284, "#34d399") + _lines(238, 290, ["mandible forward"], 15, 18, "#6ee7b7"))
    p.append(_lines(212, 326, ["Blocks meet at 70 degrees", "Full time wear, even at meals"], 16, 28, "#e2e8f0", "middle"))
    p.append(_panel(415, 48, 385, 346, "STAGE 2: SUPPORT PHASE", "#34d399"))
    p.append('<rect x="441" y="96" width="330" height="40" rx="8" fill="#5b2636"/><rect x="441" y="196" width="330" height="40" rx="8" fill="#5b2636"/>')
    for x, w, t in ((26, 30, False), (62, 32, False), (102, 36, False), (146, 38, False), (192, 38, False), (246, 58, True), (304, 50, True)):
        p.append(_tooth_side(441 + x, 134, w, "", True, crown=32, root=30, two=t) + _tooth_side(437 + x + (6 if x < 30 else 0), 198, w - 2, "", False, 0, "#e2e8f0", 32, 30, t))
    p.append('<path d="M484 120 H560 V150 L500 184 L486 160 Z" fill="#f472b6" fill-opacity="0.75" stroke="#f9a8d4" stroke-width="2"/>' + _arrow(664, 122, 664, 144, "#fbbf24") + _arrow(664, 212, 664, 190, "#fbbf24"))
    p.append(_lines(607, 268, ["Upper plate, anterior inclined plane", "Holds the incisors", "Buccal teeth settle in 4 to 6 months", "Then retain"], 16, 28, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


def _svg_ch33_extraoral():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="HEADGEAR, CHIN CAP AND PENDULUM (TOP p431-432)")]
    head = '<path d="M{a} 96 Q{b} 92 {c} 150 Q{d} 160 {e} 178 L{f} 196 Q{g} 200 {h} 210 Q{h} 224 {f} 228 Q{h} 244 {i} 262 Q{j} 274 {k} 268 L{l} 276 L{l} 306 L{m} 306 Q{n} 250 {o} 214 Q{q} 110 {a} 96 Z" fill="#13223e" stroke="#e0a98f" stroke-width="3"/>'
    for x, t, c in ((20, "HEADGEAR", "#38bdf8"), (285, "CHIN CAP", "#f43f5e")):
        q = lambda v: x + v
        p.append(_panel(x, 48, 250, 366, t, c) + head.format(a=q(140), b=q(74), c=q(66), d=q(60), e=q(44), f=q(60), g=q(56), h=q(54), i=q(64), j=q(80), k=q(104), l=q(122), m=q(200), n=q(196), o=q(212), q=q(222)))
    p.append('<path d="M92 218 L58 214" stroke="#e2e8f0" stroke-width="4"/><circle cx="104" cy="216" r="6" fill="#fbbf24"/>' + _arrow(104, 216, 214, 268, "#38bdf8") + _arrow(104, 216, 224, 186, "#34d399") + _arrow(104, 216, 170, 106, "#fbbf24"))
    p.append(_lines(158, 262, ["cervical"], 14, 18, "#7dd3fc", "end") + _lines(222, 178, ["occipital"], 14, 18, "#6ee7b7", "end") + _lines(174, 128, ["parietal"], 14, 18, "#fde68a") + _lines(145, 340, ["Restrains the maxilla", "400 g on either side", "12 to 16 hours a day"], 16, 26, "#e2e8f0", "middle"))
    p.append('<path d="M341 236 Q340 266 368 276" fill="none" stroke="#f472b6" stroke-width="9" stroke-linecap="round"/><circle cx="430" cy="192" r="7" fill="#e2e8f0"/>' + _arrow(350, 254, 424, 196, "#94a3b8") + _arrow(354, 262, 474, 226, "#fbbf24"))
    p.append(_lines(444, 184, ["condyle"], 14, 18, "#e2e8f0") + _lines(410, 340, ["Grey: through the condyle, poor", "Yellow: below it, chin goes", "down and back; short faces"], 15.5, 26, "#e2e8f0", "middle"))
    p.append(_panel(550, 48, 250, 366, "PENDULUM", "#34d399") + '<path d="M593 300 L597 190 Q611 96 675 92 Q739 96 753 190 L757 300" fill="#5b2636" stroke="#e07a8d" stroke-width="2"/>')
    for s in (-1, 1):
        for dx, y, r in ((12, 98, 11), (36, 108, 11), (56, 130, 12), (68, 160, 12), (75, 192, 13)):
            p.append(f'<circle cx="{675 + s * dx}" cy="{y}" r="{r}" fill="#f8fafc" stroke="#475569" stroke-width="1.5"/>')
        p.append(f'<rect x="{675 + s * 80 - 19}" y="218" width="38" height="40" rx="9" fill="#f8fafc" stroke="#38bdf8" stroke-width="3"/><path d="M{675 + s * 10} 196 q{s * 10} 26 {s * 22} 12 L{675 + s * 62} 238" fill="none" stroke="#fbbf24" stroke-width="3.5"/>')
        p.append(_arrow(675 + s * 80, 262, 675 + s * 80, 296, "#fbbf24"))
    p.append('<ellipse cx="675" cy="166" rx="40" ry="34" fill="#f472b6" stroke="#f9a8d4"/>' + _lines(675, 171, ["Nance"], 14.5, 18, "#0b1329", "middle") + _lines(675, 340, ["0.032 TMA springs", "Drive the upper molars back", "No cooperation needed"], 16, 26, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


_ARCH34 = ((16, 0, 12), (42, 12, 12), (62, 38, 13), (74, 70, 13), (81, 102, 14), (87, 140, 19), (90, 184, 20))


def _arch34(cx, oy, k=1.2, cols=None):
    """Occlusal arch, front at the top, teeth numbered 1 to 7."""
    p = []
    for i, (dx, dy, r) in enumerate(_ARCH34):
        c = (cols or {}).get(i + 1, "#f8fafc")
        for s in (-1, 1):
            x, y = cx + s * dx * k, oy + dy * k
            p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * k:.1f}" fill="{c}" stroke="#475569" stroke-width="2"/><text x="{x:.1f}" y="{y + 5:.1f}" font-size="14" font-weight="700" text-anchor="middle" fill="#0b1329">{i + 1}</text>')
    return "".join(p)


def _svg_ch34_pont():
    p = [_SVG_OPEN.format(w=820, h=420), _TITLE.format(x=410, t="ARCH WIDTH INDICES (TPD p408-409)")]
    p.append(_panel(20, 48, 400, 356, "UPPER ARCH", "#38bdf8") + _arch34(220, 108, 1.25, {1: "#fde68a", 2: "#fde68a"}))
    p.append('<path d="M146 196 H294" stroke="#38bdf8" stroke-width="4"/><path d="M136 283 H304" stroke="#34d399" stroke-width="4"/><path d="M220 196 V126" stroke="#f472b6" stroke-width="4"/>')
    p.append(_lines(180, 217, ["A"], 18, 18, "#7dd3fc") + _lines(180, 305, ["B"], 18, 18, "#6ee7b7") + _lines(230, 166, ["C"], 18, 18, "#f9a8d4"))
    p.append(_lines(220, 382, ["Yellow: four incisors added = SI"], 15.5, 18, "#fde68a", "middle"))
    p.append(_panel(435, 48, 365, 356, "WHAT TO CALCULATE", "#fbbf24") + _lines(451, 102, ["A: premolar width, distal pits"], 16, 26, "#7dd3fc") + _lines(451, 130, ["Pont: SI x 100 / 80", "Linder Harth: SI x 100 / 85"], 16, 26))
    p.append(_lines(451, 196, ["B: molar width, mesial pits"], 16, 26, "#6ee7b7") + _lines(451, 224, ["Both: SI x 100 / 64"], 16, 26) + _lines(451, 264, ["C: Korkhaus perpendicular"], 16, 26, "#f9a8d4") + _lines(451, 292, ["Long: proclined. Short: retroclined"], 16, 26))
    p.append(_lines(451, 340, ["Measured less than calculated:", "expand the arch"], 16, 26, "#fde68a") + '</svg>')
    return "".join(p)


def _svg_ch34_carey():
    p = [_SVG_OPEN.format(w=820, h=420), _TITLE.format(x=410, t="CAREY AND ASHLEY HOWE (TPD p410-412)")]
    p.append(_panel(20, 48, 385, 356, "BRASS WIRE, FIRST MOLAR TO FIRST MOLAR", "#38bdf8") + _arch34(212, 106, 1.25, {6: "#94a3b8", 7: "#94a3b8"}))
    p.append('<path d="M84 258 Q92 98 212 84 Q332 98 340 258" fill="none" stroke="#fbbf24" stroke-width="4"/>')
    p.append(_lines(212, 236, ["10 teeth added:", "5 to 5"], 16, 22, "#e2e8f0", "middle") + _lines(212, 386, ["Wire minus teeth = discrepancy"], 16, 18, "#fde68a", "middle"))
    p.append(_panel(415, 48, 385, 172, "DISCREPANCY (mm)", "#34d399"))
    for x, w, c, a, b in ((431, 117, "#34d399", "0 to 2.5", "strip"), (549, 117, "#fbbf24", "2.5 to 5", "extract 5s"), (667, 117, "#f43f5e", "over 5", "extract 4s")):
        p.append(f'<rect x="{x}" y="98" width="{w}" height="46" fill="{c}"/>' + _lines(x + w / 2, 127, [a], 16, 18, "#0b1329", "middle") + _lines(x + w / 2, 172, [b], 16, 18, "#ffffff", "middle"))
    p.append(_panel(415, 232, 385, 172, "HOWE: PMBAW / TOOTH MATERIAL x 100", "#f43f5e"))
    for x, w, c, a, b in ((431, 117, "#f43f5e", "under 37", "extract"), (549, 117, "#fbbf24", "37 to 44", "borderline"), (667, 117, "#34d399", "44", "ideal")):
        p.append(f'<rect x="{x}" y="280" width="{w}" height="46" fill="{c}"/>' + _lines(x + w / 2, 309, [a], 16, 18, "#0b1329", "middle") + _lines(x + w / 2, 350, [b], 16, 18, "#ffffff", "middle"))
    p.append(_lines(607, 386, ["PMD more than PMBAW: do not expand"], 15.5, 18, "#fde68a", "middle") + '</svg>')
    return "".join(p)


def _svg_ch34_bolton():
    p = [_SVG_OPEN.format(w=820, h=420), _TITLE.format(x=410, t="TOOTH SIZE RATIOS (TPD p411-412)")]
    for x, t, n, r, c in ((20, "OVERALL RATIO", 12, 91.3, "#38bdf8"), (285, "ANTERIOR RATIO", 6, 77.2, "#34d399")):
        p.append(_panel(x, 48, 250, 356, t, c))
        p.append(f'<rect x="{x + 20}" y="98" width="{210 * r / 100:.0f}" height="40" rx="5" fill="{c}"/><rect x="{x + 20}" y="152" width="210" height="40" rx="5" fill="#f8fafc"/>')
        p.append(_lines(x + 30, 124, [f"lower {n}"], 16, 18, "#0b1329") + _lines(x + 30, 178, [f"upper {n}"], 16, 18, "#0b1329"))
        p.append(_lines(x + 125, 232, [f"{r} percent"], 24, 26, "#fde68a", "middle") + _lines(x + 125, 276, ["Below this:", "upper teeth too big", "Above this:", "lower teeth too big"], 16, 27, "#e2e8f0", "middle"))
    p.append(_panel(550, 48, 250, 356, "PECK AND PECK", "#fbbf24") + '<rect x="620" y="110" width="110" height="86" rx="34" fill="#f8fafc" stroke="#475569" stroke-width="3"/><path d="M620 212 H730" stroke="#fbbf24" stroke-width="4"/><path d="M606 110 V196" stroke="#f472b6" stroke-width="4"/>')
    p.append(_lines(675, 232, ["MD"], 16, 18, "#fde68a", "middle") + _lines(598, 158, ["LL"], 16, 18, "#f9a8d4", "end") + _lines(675, 158, ["incisal view"], 14.5, 18, "#0b1329", "middle"))
    p.append(_lines(675, 270, ["MD / LL x 100", "Central: 88 to 92", "Lateral: 90 to 95", "Above: strip"], 16, 28, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


def _svg_ch34_mixed():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="PREDICTING UNERUPTED TEETH (TPD p413, p416)")]
    p.append(_panel(20, 48, 385, 366, "HUCKABA: CAST AND FILM", "#38bdf8"))
    p.append('<rect x="36" y="92" width="168" height="196" rx="8" fill="#5b2636"/><rect x="220" y="92" width="168" height="196" rx="8" fill="#020617" stroke="#64748b" stroke-width="2"/>')
    p.append(_tooth_side(120, 160, 72, "", False, 0, "#f8fafc", 44, 44) + _tooth_side(304, 158, 82, "", False, 0, "#cbd5e1", 50, 44) + _tooth_side(304, 244, 56, "", False, 0, "#94a3b8", 40, 26, False))
    p.append('<path d="M84 122 H156" stroke="#fbbf24" stroke-width="4"/><path d="M263 122 H345" stroke="#fbbf24" stroke-width="4"/><path d="M276 280 H332" stroke="#34d399" stroke-width="4"/>')
    p.append(_lines(166, 127, ["X1"], 17, 18, "#fde68a") + _lines(354, 127, ["X2"], 17, 18, "#fde68a") + _lines(342, 284, ["Y2"], 17, 18, "#6ee7b7") + _lines(120, 262, ["premolar hidden:", "Y1 = ?"], 15.5, 21, "#6ee7b7", "middle"))
    p.append(_lines(120, 312, ["cast"], 15.5, 18, "#e2e8f0", "middle") + _lines(304, 312, ["film, enlarged"], 15.5, 18, "#e2e8f0", "middle") + _box(66, 330, 293, 44, "#fbbf24", [("Y1 = X1 x Y2 / X2", "#fde68a", True)], 19) + _lines(212, 399, ["9.0 x 8.0 / 10.0 = 7.2 mm"], 15.5, 18, "#e2e8f0", "middle"))
    p.append(_panel(415, 48, 385, 366, "TANAKA-JOHNSTON", "#34d399") + "".join(f'<rect x="{x}" y="96" width="42" height="56" rx="12" fill="#fde68a" stroke="#475569" stroke-width="2"/>' for x in (516, 562, 608, 654)))
    p.append(_lines(607, 178, ["Add the four lower incisors, then halve"], 15.5, 18, "#e2e8f0", "middle") + _box(431, 196, 353, 44, "#38bdf8", [("Lower 3+4+5 = half + 10.5 mm", "#ffffff", True)], 17) + _box(431, 250, 353, 44, "#a78bfa", [("Upper 3+4+5 = half + 11.0 mm", "#ffffff", True)], 17))
    p.append(_lines(607, 326, ["One quadrant; double it for the arch", "Incisors 23: lower 22.0, upper 22.5", "Space = arch - (incisors + 2 x predicted)"], 15.5, 28, "#fde68a", "middle") + '</svg>')
    return "".join(p)


def _svg_ch34_moyers():
    p = [_SVG_OPEN.format(w=820, h=420), _TITLE.format(x=410, t="MOYER'S MIXED DENTITION ANALYSIS (TPD p413-414)")]
    p.append(_panel(20, 48, 385, 356, "LOWER ARCH", "#38bdf8"))
    for i, (dx, dy, r) in enumerate(_ARCH34[:6]):
        for s in (-1, 1):
            x, y = 212 + s * dx * 1.25, 108 + dy * 1.25
            if i in (2, 3, 4):
                p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 1.2:.1f}" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/><text x="{x:.1f}" y="{y + 5:.1f}" font-size="14" text-anchor="middle" fill="#cbd5e1">{i + 1}</text>')
            else:
                p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * 1.25:.1f}" fill="{"#fde68a" if i < 2 else "#f8fafc"}" stroke="#475569" stroke-width="2"/><text x="{x:.1f}" y="{y + 5:.1f}" font-size="14" font-weight="700" text-anchor="middle" fill="#0b1329">{i + 1}</text>')
    p.append('<path d="M112 124 L74 258 M312 124 L350 258" stroke="#34d399" stroke-width="4"/>')
    p.append(_lines(212, 212, ["space on", "each side"], 15.5, 20, "#6ee7b7", "middle") + _lines(212, 338, ["Yellow: add the four incisors", "Green: lateral to first molar"], 16, 28, "#e2e8f0", "middle"))
    p.append(_panel(415, 48, 385, 356, "READ AT 75 PERCENT", "#fbbf24"))
    rows = (("Incisors", "Lower", "Upper"), ("Boy 22.0", "21.4", "21.5"), ("Boy 23.0", "21.9", "22.0"), ("Girl 22.0", "20.8", "21.0"), ("Girl 23.0", "21.3", "21.3"))
    for i, r in enumerate(rows):
        y = 92 + i * 38
        p.append(f'<rect x="435" y="{y}" width="345" height="36" fill="{"#1e3a5f" if i == 0 else "#13223e"}" stroke="#475569"/>')
        for x, t in zip((495, 620, 722), r):
            p.append(_lines(x, y + 24, [t], 16, 18, "#fde68a" if i == 0 else "#ffffff", "middle"))
    p.append(_lines(607, 318, ["Predicted more than space: crowding", "75, not 50: the safe side", "One set of incisors serves both arches"], 16, 28, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


def _svg_ch34_total():
    p = [_SVG_OPEN.format(w=820, h=420), _TITLE.format(x=410, t="TOTAL SPACE ANALYSIS: LOWER ARCH (TPD p413, p415)")]
    p.append(_panel(20, 48, 330, 356, "THREE AREAS", "#38bdf8"))
    c = {1: "#7dd3fc", 2: "#7dd3fc", 3: "#7dd3fc", 4: "#fde68a", 5: "#fde68a", 6: "#fde68a", 7: "#fca5a5", 8: "#fca5a5"}
    p.append(_arch34(185, 102, 1.15, c) + "".join(f'<circle cx="{185 + s * 106}" cy="366" r="22" fill="#fca5a5" stroke="#475569" stroke-width="2"/><text x="{185 + s * 106}" y="371" font-size="14" font-weight="700" text-anchor="middle" fill="#0b1329">8</text>' for s in (-1, 1)))
    p.append(_lines(185, 178, ["anterior"], 16, 18, "#7dd3fc", "middle") + _lines(185, 240, ["middle"], 16, 18, "#fde68a", "middle") + _lines(185, 336, ["posterior"], 16, 18, "#fca5a5", "middle"))
    for y, t, col, rows in ((48, "ANTERIOR", "#38bdf8", ["Incisors and canines", "TMIA change x 0.8 = mm", "Lip thicker than chin: difference x 2"]), (170, "MIDDLE", "#fbbf24", ["Premolars and first molar", "Curve of occlusion, right and left", "Brass wire for space available"]), (292, "POSTERIOR", "#f43f5e", ["Second and third molars", "First molar to ramus", "Add 3 mm a year: girls 14, boys 16"])):
        p.append(_panel(365, y, 435, 112, t, col) + _lines(381, y + 48, rows, 16, 25))
    return "".join(p) + '</svg>'


def _plate37(cx, oy, k=1.0, bow=True):
    """Upper plate from the palatal side: acrylic, teeth, molar clasps, labial bow."""
    f = lambda dx, dy: f"{cx + dx * k:.1f} {oy + dy * k:.1f}"
    p = [f'<path d="M{f(-66, 150)} L{f(-68, 90)} Q{f(-56, 14)} {f(0, 12)} Q{f(56, 14)} {f(68, 90)} L{f(66, 150)} Q{f(0, 190)} {f(-66, 150)} Z" fill="#f472b6" fill-opacity="0.45" stroke="#f472b6" stroke-width="2"/>']
    for dx, dy, r in _ARCH34:
        for s in (-1, 1):
            p.append(f'<circle cx="{cx + s * dx * k:.1f}" cy="{oy + dy * k:.1f}" r="{r * k:.1f}" fill="#f8fafc" stroke="#475569" stroke-width="2"/>')
    if bow:
        p.append(f'<path d="M{f(-60, 54)} L{f(-84, 46)} Q{f(-94, 26)} {f(-72, 14)} Q{f(0, -48)} {f(72, 14)} Q{f(94, 26)} {f(84, 46)} L{f(60, 54)}" fill="none" stroke="#38bdf8" stroke-width="3.5"/>')
    for s in (-1, 1):
        p.append(f'<path d="M{f(s * 60, 120)} H{cx + s * 106 * k:.1f} L{f(s * 112, 128)} V{oy + 152 * k:.1f} L{f(s * 106, 161)} H{cx + s * 60 * k:.1f}" fill="none" stroke="#fbbf24" stroke-width="3.5"/>')
    return "".join(p)


def _svg_ch37_parts():
    p = [_SVG_OPEN.format(w=820, h=420), _TITLE.format(x=410, t="PARTS OF A REMOVABLE APPLIANCE (TPD p455-456)")]
    p.append(_panel(20, 48, 400, 356, "UPPER PLATE", "#38bdf8") + _plate37(220, 126, 1.25))
    p.append('<path d="M178 152 L200 204" fill="none" stroke="#34d399" stroke-width="4" stroke-linecap="round"/><circle cx="206" cy="212" r="9" fill="none" stroke="#34d399" stroke-width="4"/><path d="M212 219 L222 246" fill="none" stroke="#34d399" stroke-width="4" stroke-linecap="round"/>')
    p.append(_lines(220, 300, ["base plate"], 16, 18, "#ffffff", "middle") + _lines(40, 104, ["labial bow"], 15.5, 18, "#7dd3fc") + _lines(226, 208, ["spring"], 15.5, 18, "#6ee7b7") + _lines(36, 268, ["clasp"], 15.5, 18, "#fde68a"))
    for y, t, c, rows in ((48, "RETENTIVE: CLASP", "#fbbf24", ["Holds the appliance", "Engages undercuts, no active force"]), (170, "ACTIVE: BOW, SPRING, SCREW", "#38bdf8", ["Moves the teeth", "Tipping only, not bodily"]), (292, "BASE PLATE: ACRYLIC", "#f472b6", ["Usually self-curing", "Carries all parts and bite planes"])):
        p.append(_panel(435, y, 365, 112, t, c) + _lines(451, y + 58, rows, 16, 28))
    return "".join(p) + '</svg>'


def _pair37(x, y):
    """Two lower posterior teeth, buccal view."""
    return f'<rect x="{x - 66}" y="{y + 32}" width="132" height="40" rx="8" fill="#5b2636"/>' + _tooth_side(x - 31, y + 34, 58, "", False, 0, "#f8fafc", 40, 34) + _tooth_side(x + 31, y + 34, 58, "", False, 0, "#f8fafc", 40, 34)


def _svg_ch37_clasps():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="TYPES OF CLASPS (TPD p458)")]
    w = 'fill="none" stroke="#fbbf24" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"'
    cells = (("CIRCUMFERENTIAL (C)", ["0.7 mm wire", "Buccal cervical undercut"], "M{a} {t} Q{b} {m} {c} {l} Q{d} {n} {e} {k}"),
             ("JACKSON'S (U), 1906", ["0.7 mm wire", "Fully erupted teeth only"], "U"),
             ("TRIANGULAR", ["Between two back teeth", "Accessory clasp"], "T"),
             ("BALL END", ["0.7 mm, silver solder", "Extra retention"], "B"),
             ("SCHWARZ (ARROWHEAD)", ["Fills the vestibule", "Special pliers"], "S"),
             ("SOUTHEND", ["Front teeth", "Incisors not proclined"], "E"))
    for i, (t, rows, k) in enumerate(cells):
        x, y = 20 + (i % 3) * 265, 48 + (i // 3) * 216
        cx, ty = x + 125, y + 62
        p.append(_panel(x, y, 250, 204, t, "#38bdf8"))
        if k == "E":
            p.append(f'<rect x="{cx - 70}" y="{ty - 22}" width="140" height="40" rx="8" fill="#5b2636"/>' + "".join(_tooth_side(cx + s * 23, ty + 16, 44, "", True, crown=52, root=36, two=False) for s in (-1, 1)))
            p.append(f'<path d="M{cx - 46} {ty + 50} Q{cx - 48} {ty + 14} {cx - 24} {ty + 14} Q{cx - 6} {ty + 14} {cx} {ty + 32} Q{cx + 6} {ty + 14} {cx + 24} {ty + 14} Q{cx + 48} {ty + 14} {cx + 46} {ty + 50}" {w}/>')
        else:
            p.append(_pair37(cx, ty))
            if i == 0:
                p.append(f'<path d="M{cx + 1} {ty - 6} Q{cx + 2} {ty + 28} {cx + 30} {ty + 31} Q{cx + 48} {ty + 32} {cx + 54} {ty + 22}" {w}/>')
            elif i == 1:
                p.append(f'<path d="M{cx + 1} {ty - 6} Q{cx} {ty + 32} {cx + 31} {ty + 33} Q{cx + 62} {ty + 32} {cx + 61} {ty - 6}" {w}/>')
            elif i == 2:
                p.append(f'<path d="M{cx} {ty - 8} V{ty + 10} L{cx - 11} {ty + 32} H{cx + 11} L{cx} {ty + 10}" {w}/>')
            elif i == 3:
                p.append(f'<path d="M{cx} {ty - 8} V{ty + 22}" {w}/><circle cx="{cx}" cy="{ty + 27}" r="8" fill="#fbbf24"/>')
            else:
                p.append(f'<path d="M{cx - 66} {ty + 2} V{ty + 44} Q{cx - 64} {ty + 58} {cx - 40} {ty + 56} Q{cx - 14} {ty + 56} {cx - 12} {ty + 36} L{cx} {ty + 20} L{cx + 12} {ty + 36} Q{cx + 14} {ty + 56} {cx + 40} {ty + 56} Q{cx + 64} {ty + 58} {cx + 66} {ty + 2}" {w}/>')
        p.append(_lines(cx, y + 162, rows, 15.5, 25, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch37_adams():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="ADAM'S CLASP (TPD p457)")]
    p.append(_panel(20, 48, 385, 366, "FROM THE CHEEK SIDE", "#38bdf8") + '<rect x="50" y="252" width="324" height="70" rx="10" fill="#5b2636"/>' + _tooth_side(212, 256, 170, "", False, 0, "#f8fafc", 122, 60))
    p.append('<path d="M118 128 Q112 190 118 224 Q124 246 138 236 L150 200 H274 L286 236 Q300 246 306 224 Q312 190 306 128" fill="none" stroke="#fbbf24" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>')
    p.append(_lines(212, 190, ["bridge"], 17, 18, "#0b1329", "middle") + _lines(32, 276, ["arrowhead"], 15.5, 18, "#fde68a") + _arrow(92, 262, 122, 242, "#fde68a") + _lines(32, 112, ["retentive arm"], 15.5, 18, "#fde68a") + _arrow(80, 118, 112, 140, "#fde68a"))
    p.append(_lines(212, 352, ["Arrowheads in mesial and distal undercuts", "0.7 mm wire; 0.6 mm on deciduous molars"], 15.5, 28, "#e2e8f0", "middle"))
    p.append(_panel(415, 48, 385, 366, "FROM THE SIDE", "#34d399") + '<path d="M480 252 H590 V322 H480 Z" fill="#5b2636"/>' + _tooth_side(560, 256, 110, "", False, 0, "#f8fafc", 122, 56))
    p.append('<path d="M664 172 L632 204" stroke="#fbbf24" stroke-width="8" stroke-linecap="round"/><path d="M632 204 Q618 222 612 236" fill="none" stroke="#fbbf24" stroke-width="5"/><path d="M617 182 H646" stroke="#f472b6" stroke-width="3"/>')
    p.append(_lines(672, 160, ["bridge", "at 45 degrees"], 15.5, 20, "#fde68a") + _lines(660, 212, ["2 mm from", "the tooth"], 15.5, 20, "#f9a8d4"))
    p.append(_lines(607, 352, ["Midway between occlusal surface", "and gingival margin"], 15.5, 28, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


def _svg_ch37_springs():
    p = [_SVG_OPEN.format(w=820, h=520), _TITLE.format(x=410, t="SPRINGS AND CANINE RETRACTORS (TPD p459-460)")]
    w = 'fill="none" stroke="#fbbf24" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"'
    circ = lambda x, y, r=20: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f8fafc" stroke="#475569" stroke-width="2"/>'
    p.append(_panel(20, 48, 185, 200, "Z-SPRING", "#38bdf8") + circ(92, 118) + circ(134, 118) + f'<path d="M76 142 H112 L78 160 H112 V186" {w}/>' + _arrow(92, 97, 92, 80, "#34d399") + _lines(112, 212, ["incisor labially,", "rotation"], 15, 21, "#e2e8f0", "middle"))
    p.append(_panel(218, 48, 185, 200, "FINGER SPRING", "#38bdf8") + circ(278, 108) + circ(340, 108) + f'<path d="M256 92 V160" {w}/><circle cx="264" cy="164" r="9" fill="none" stroke="#fbbf24" stroke-width="4"/><path d="M272 168 V190" {w}/>' + _arrow(300, 108, 318, 108, "#34d399") + _lines(310, 212, ["tooth in line", "of the arch"], 15, 21, "#e2e8f0", "middle"))
    p.append(_panel(416, 48, 185, 200, "T SPRING", "#38bdf8") + circ(470, 128, 24) + f'<path d="M500 104 V152 M500 118 H530 V138 H500 M530 128 H566" {w}/>' + _arrow(446, 128, 428, 128, "#34d399") + _lines(508, 212, ["premolar, canine", "buccally"], 15, 21, "#e2e8f0", "middle"))
    p.append(_panel(614, 48, 186, 200, "COFFIN SPRING", "#38bdf8") + f'<path d="M640 88 H696 V188 H640 Z M718 88 H774 V188 H718 Z" fill="#f472b6" fill-opacity="0.45"/><path d="M680 116 Q694 104 694 124 Q664 180 707 182 Q750 180 720 124 Q720 104 734 116" {w}/>' + _arrow(660, 100, 634, 100, "#34d399") + _arrow(754, 100, 780, 100, "#34d399") + _lines(707, 212, ["expands the", "upper arch"], 15, 21, "#e2e8f0", "middle"))
    for x, t, rows, d in ((20, "U-LOOP", ["0.6 or 0.7 mm; 1 to 2 mm only", "Compress the loop"], 0), (285, "HELICAL", ["0.6 mm; 3 mm helix", "Open the helix 2 mm"], 1), (550, "BUCCAL SELF-SUPPORTED", ["0.7 mm; 3 mm helix", "Canine high on the cheek side"], 2)):
        p.append(_panel(x, 262, 250, 242, t, "#34d399") + f'<rect x="{x + 22}" y="296" width="206" height="76" rx="8" fill="#5b2636"/>')
        for dx, ww, h in ((52, 34, 46), (96, 40, 54), (152, 38, 44), (198, 38, 44)):
            p.append(_tooth_side(x + dx, 370, ww, "", True, crown=h, root=56, two=False))
        a = x + 96
        if d == 0:
            p.append(f'<path d="M{a - 20} 398 H{a + 20} V350 Q{a + 28} 334 {a + 37} 350 V414" {w}/>')
        elif d == 1:
            p.append(f'<path d="M{a - 20} 398 H{a + 20} V340" {w}/><circle cx="{a + 27}" cy="332" r="9" fill="none" stroke="#fbbf24" stroke-width="4"/><path d="M{a + 35} 336 V414" {w}/>')
        else:
            p.append(f'<path d="M{a - 20} 390 L{a + 16} 336" {w}/><circle cx="{a + 22}" cy="328" r="9" fill="none" stroke="#fbbf24" stroke-width="5"/><path d="M{a + 30} 334 Q{a + 76} 350 {a + 80} 414" {w}/>')
        p.append(_arrow(a - 6, 434, a + 34, 434, "#fde68a") + _lines(x + 125, 462, rows, 15.5, 26, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch37_bows():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="LABIAL BOWS, FRONT VIEW (TPD p461)")]
    w = 'fill="none" stroke="#fbbf24" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'
    data = (("SHORT", ["Minor overjet, retention"], 0), ("LONG", ["Space distal to canine"], 1), ("SPLIT", ["Midline diastema"], 2), ("ROBERT'S", ["Severe proclination"], 3), ("MILLS", ["Large overjet"], 4), ("HIGH WITH APRON SPRING", ["Large overjet, adults"], 5))
    for i, (t, rows, d) in enumerate(data):
        x, y = 20 + (i % 3) * 265, 48 + (i // 3) * 216
        c, g = x + 125, y + 104
        p.append(_panel(x, y, 250, 204, t, "#38bdf8") + f'<rect x="{x + 12}" y="{y + 42}" width="226" height="{62}" rx="8" fill="#5b2636"/>')
        for s in (-1, 1):
            for dx, ww, h in ((16, 31, 46), (45, 26, 40), (73, 28, 45), (100, 25, 38)):
                p.append(_tooth_side(c + s * dx, g, ww, "", True, crown=h, root=42, two=False))
        b = g + 20
        L, R = c - 73, c + 73
        if d == 0:
            p.append(f'<path d="M{L - 14} {g + 40} V{g - 14} Q{L - 6} {g - 32} {L + 4} {g - 14} V{b} H{R - 4} V{g - 14} Q{R + 6} {g - 32} {R + 14} {g - 14} V{g + 40}" {w}/>')
        elif d == 1:
            p.append(f'<path d="M{L - 41} {g + 36} V{g - 14} Q{L - 31} {g - 32} {L - 20} {g - 14} V{b} H{R + 20} V{g - 14} Q{R + 31} {g - 32} {R + 41} {g - 14} V{g + 36}" {w}/>')
        elif d == 2:
            p.append(f'<path d="M{L - 14} {g + 40} V{g - 14} Q{L - 6} {g - 32} {L + 4} {g - 14} V{b - 4} H{c + 30}" {w}/><path d="M{R + 14} {g + 40} V{g - 14} Q{R + 6} {g - 32} {R - 4} {g - 14} V{b + 6} H{c - 30}" fill="none" stroke="#38bdf8" stroke-width="4" stroke-linecap="round"/>')
        elif d == 3:
            p.append(f'<path d="M{L - 14} {g + 40} V{g - 20} M{L - 2} {g - 20} V{b} H{R + 2} V{g - 20} M{R + 14} {g - 20} V{g + 40}" {w}/>' + "".join(f'<circle cx="{q}" cy="{g - 27}" r="8" fill="none" stroke="#fbbf24" stroke-width="4"/>' for q in (L - 8, R + 8)))
        elif d == 4:
            p.append(f'<path d="M{L - 14} {g + 40} V{g - 20} Q{L - 12} {g - 38} {L + 10} {g - 38} H{c - 22} Q{c - 8} {g - 24} {c - 22} {g - 12} H{L + 12} Q{L - 6} {g + 6} {L + 12} {b} H{R - 12} Q{R + 6} {g + 6} {R - 12} {g - 12} H{c + 22} Q{c + 8} {g - 24} {c + 22} {g - 38} H{R - 10} Q{R + 12} {g - 38} {R + 14} {g - 20} V{g + 40}" {w}/>')
        else:
            p.append(f'<path d="M{L - 14} {g + 40} V{g - 20} Q{L - 8} {g - 42} {L + 14} {g - 42} H{R - 14} Q{R + 8} {g - 42} {R + 14} {g - 20} V{g + 40}" {w}/><path d="M{c - 38} {g - 42} V{b} H{c + 38} V{g - 42}" fill="none" stroke="#34d399" stroke-width="3.5"/>')
        p.append(_lines(c, y + 184, rows, 16, 25, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch37_hawley():
    p = [_SVG_OPEN.format(w=820, h=390), _TITLE.format(x=410, t="HAWLEY'S APPLIANCE AND MODIFICATIONS (TPD p462)")]
    for i, (t, c, rows) in enumerate((("PLAIN", "#38bdf8", ["Retainer, or", "minor tipping"]), ("ANTERIOR BITE PLANE", "#fbbf24", ["Deep bite", "1 to 2 mm gap behind"]), ("POSTERIOR BITE PLANE", "#34d399", ["Anterior crossbite", "with springs"]), ("TONGUE CRIB", "#f43f5e", ["Thumb sucking,", "tongue thrusting"]))):
        x = 15 + i * 200
        cx = x + 95
        p.append(_panel(x, 48, 190, 326, t, c) + _plate37(cx, 122, 0.76))
        if i == 1:
            p.append(f'<path d="M{cx - 40} 156 Q{cx - 32} 132 {cx} 130 Q{cx + 32} 132 {cx + 40} 156 Q{cx} 176 {cx - 40} 156 Z" fill="#fbbf24"/>')
        elif i == 2:
            p.append("".join(f'<rect x="{cx + s * 66 - 16}" y="166" width="32" height="112" rx="10" fill="#34d399" fill-opacity="0.85"/>' for s in (-1, 1)) + f'<path d="M{cx - 26} 142 H{cx - 8} L{cx - 24} 156 H{cx - 8} V176 M{cx + 26} 142 H{cx + 8} L{cx + 24} 156 H{cx + 8} V176" fill="none" stroke="#fde68a" stroke-width="3"/>')
        elif i == 3:
            p.append(f'<path d="M{cx - 30} 172 V146 Q{cx - 24} 136 {cx - 18} 146 V164 Q{cx - 12} 172 {cx - 6} 164 V146 Q{cx} 136 {cx + 6} 146 V164 Q{cx + 12} 172 {cx + 18} 164 V146 Q{cx + 24} 136 {cx + 30} 146 V172" fill="none" stroke="#fde68a" stroke-width="4"/>')
        p.append(_lines(cx, 322, rows, 15.5, 25, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch37_screen():
    p = [_SVG_OPEN.format(w=820, h=400), _TITLE.format(x=410, t="ORAL SCREEN FOR MOUTH BREATHING (TPD p462)")]
    for i, (t, n, c, rows) in enumerate((("START: ABOUT 50 HOLES", 50, "#38bdf8", ["ENT clearance first", "Child gets used to it"]), ("EVERY WEEK: CLOSE 10", 20, "#fbbf24", ["Example: 20 left", "after three visits"]), ("END: ALL SEALED", 0, "#34d399", ["Breathes through", "the nose"]))):
        x = 20 + i * 265
        p.append(_panel(x, 48, 250, 226, t, c) + f'<path d="M{x + 20} 118 Q{x + 125} 84 {x + 230} 118 Q{x + 240} 150 {x + 230} 182 Q{x + 125} 216 {x + 20} 182 Q{x + 10} 150 {x + 20} 118 Z" fill="#f472b6" fill-opacity="0.75" stroke="#f9a8d4" stroke-width="2"/>')
        for k in range(n):
            p.append(f'<circle cx="{x + 35 + (k % 10) * 20}" cy="{(124 if n == 50 else 138) + (k // 10) * (13 if n == 50 else 24)}" r="4.2" fill="#0b1329"/>')
        p.append(_lines(x + 125, 236, rows, 15.5, 23, "#e2e8f0", "middle"))
    p.append(_panel(20, 288, 780, 96, "HOW IT WORKS (TPD p460)", "#a78bfa") + _lines(410, 340, ["Force application: lip pressure reaches the front teeth", "Force elimination: lip is held off, so the tongue moves the teeth"], 16, 26, "#e2e8f0", "middle") + '</svg>')
    return "".join(p)


def _germ14(x, y, k, s=1.0):
    """Original drawing of a developing premolar at Nolla stage k (1 to 10), crown up, neck at (x, y)."""
    g = ""
    if k <= 6:
        g += '<ellipse cx="0" cy="-20" rx="27" ry="32" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,3"/>'
    crown = "M-18 0 Q-23 -22 -15 -36 L0 -46 L15 -36 Q23 -22 18 0 Z"
    if k >= 2:
        f = {2: 0.16, 3: 0.33, 4: 0.67, 5: 0.88}.get(k, 1)
        i = f"cp14{k}{int(x)}"
        g += f'<clipPath id="{i}"><rect x="-30" y="-48" width="60" height="{48 * f:.0f}"/></clipPath><path d="{crown}" fill="#f8fafc" stroke="#38bdf8" stroke-width="2" clip-path="url(#{i})"/>'
    if k >= 7:
        h, w = {7: (22, 12), 8: (42, 9), 9: (58, 5), 10: (66, 0)}[k]
        g += f'<path d="M-17 0 L{-w} {h} {"L" + str(w) + " " + str(h) if w else ""} L17 0 Z" fill="#fde68a" stroke="#fbbf24" stroke-width="2"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'


def _svg_ch14_nolla():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="NOLLA'S STAGES OF TOOTH DEVELOPMENT, 1952 (TOP p96)")]
    names = [("Crypt", "(printed absent)"), ("Calcification", "begins"), ("1/3 crown", ""), ("2/3 crown", ""), ("Crown almost", "complete"), ("CROWN", "COMPLETE"), ("1/3 root", ""), ("2/3 root", ""), ("Root almost", "complete"), ("APEX", "COMPLETE")]
    for i, (a, b) in enumerate(names):
        x, y = 20 + (i % 5) * 158, 50 + (i // 5) * 206
        c = "#f43f5e" if i in (5, 9) else "#38bdf8" if i < 6 else "#fbbf24"
        p.append(f'<rect x="{x}" y="{y}" width="148" height="196" rx="8" fill="#101a33" stroke="{c}" stroke-width="{2.6 if i in (5, 9) else 1.4}"/>')
        p.append(f'<text x="{x + 14}" y="{y + 28}" fill="{c}" font-size="20" font-weight="700">{i + 1}</text>')
        p.append(_germ14(x + 78, y + 76 if i > 5 else y + 100, i + 1, 1.0) + _lines(x + 74, y + 168, [a, b], 14, 18, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch14_phases():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="PATH OF AN ERUPTING TOOTH (TPD p140-143)")]
    cols = [("PRE-ERUPTIVE", "#38bdf8", ["Germ in its crypt,", "no root yet"]), ("ERUPTIVE", "#fbbf24", ["Root forming, cord", "guides the tooth"]), ("EMERGENCE", "#34d399", ["Stage III: tip cuts", "the fused epithelium"]), ("POSTERUPTIVE", "#f43f5e", ["Occlusal contact,", "slow movement goes on"])]
    for i, (t, c, n) in enumerate(cols):
        x = 20 + i * 198
        m = x + 93
        p.append(_panel(x, 48, 186, 384, t, c) + _gum(x + 8, 170, 170, 190))
        if i == 0:
            p.append(f'<ellipse cx="{m}" cy="280" rx="40" ry="44" fill="#0b1329" stroke="#94a3b8" stroke-width="2"/>' + _tooth_side(m, 304, 46, "", crown=40, root=6, two=False))
        elif i == 1:
            p.append(f'<path d="M{m - 24} 171 L{m + 24} 171 L{m + 8} 212 L{m - 8} 212 Z" fill="#fda4af" opacity="0.8"/><ellipse cx="{m}" cy="272" rx="36" ry="62" fill="#0b1329" stroke="#94a3b8" stroke-width="2"/>')
            p.append(_tooth_side(m, 258, 46, "", crown=40, root=36, two=False) + "".join(f'<line x1="{m - 20}" y1="{y}" x2="{m + 20}" y2="{y}" stroke="#cbd5e1" stroke-width="3"/>' for y in (306, 315, 324)))
            p.append(_lines(m, 156, ["gubernacular cord"], 13.5, 18, "#fda4af", "middle") + _lines(m, 351, ["bony ladder"], 13.5, 18, "#e2e8f0", "middle"))
        elif i == 2:
            p.append(_tooth_side(m, 200, 46, "", crown=42, root=62, two=False) + _arrow(m + 50, 158, m + 50, 112, "#34d399"))
        else:
            p.append(_tooth_side(m, 170, 46, "", crown=42, root=92, two=False) + _tooth_side(m, 80, 46, "", True, crown=38, root=0.1, two=False))
        p.append(_lines(m, 390, n, 14, 20, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch14_follicle():
    p = [_SVG_OPEN.format(w=820, h=420), _TITLE.format(x=410, t="THE DENTAL FOLLICLE MAKES THE PATHWAY (TPD p144)")]
    for i, (t, c, r, n) in enumerate([("TOOTH OUT, FOLLICLE LEFT", "#34d399", "PATHWAY FORMS", "Bone opens without a tooth"), ("FOLLICLE REMOVED", "#f43f5e", "NO PATHWAY", "Bone stays closed"), ("REPLICA + FOLLICLE", "#fbbf24", "REPLICA ERUPTS", "Metal or silicone tooth moves")]):
        x = 20 + i * 265
        m = x + 125
        p.append(_panel(x, 48, 250, 356, t, c) + _gum(x + 12, 116, 226, 190))
        if i != 1:
            p.append(f'<path d="M{m - 32} 125 L{m + 32} 125 L{m + 20} 210 L{m - 20} 210 Z" fill="#0b1329" stroke="{c}" stroke-width="1.5" stroke-dasharray="5,4"/>')
        p.append(f'<ellipse cx="{m}" cy="240" rx="42" ry="48" fill="#0b1329" stroke="{"#94a3b8" if i == 1 else "#fda4af"}" stroke-width="{2 if i == 1 else 7}"/>')
        if i == 1:
            p.append(_tooth_side(m, 262, 48, "", crown=42, root=12, two=False))
        if i == 2:
            p.append(_tooth_side(m, 246, 48, "", crown=42, root=26, two=False, fill="#94a3b8") + _arrow(m, 196, m, 138, "#fbbf24"))
        p.append(_lines(m, 342, [r], 17, 20, c, "middle") + _lines(m, 374, [n], 14.5, 20, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch14_shedding():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="PATTERN OF ROOT RESORPTION (TPD p145; TOP p101)")]
    p.append(_panel(20, 48, 385, 366, "ANTERIOR TOOTH, SIDE VIEW", "#38bdf8") + _gum(34, 170, 357, 170))
    p.append(_tooth_side(110, 170, 44, "", crown=50, root=110, two=False) + _tooth_side(152, 268, 44, "", False, -12, "#fde68a", 44, 16, False))
    p.append('<path d="M126 224 Q112 240 114 262" fill="none" stroke="#f43f5e" stroke-width="5"/>' + _lines(70, 110, ["1"], 20, 20, "#7dd3fc", "middle"))
    p.append(_tooth_side(300, 170, 44, "", crown=50, root=34, two=False) + _tooth_side(300, 272, 44, "", False, 0, "#fde68a", 44, 40, False) + '<path d="M282 208 H318" stroke="#f43f5e" stroke-width="5"/>' + _lines(256, 110, ["2"], 20, 20, "#7dd3fc", "middle") + _arrow(194, 200, 250, 200, "#94a3b8"))
    p.append(_lines(118, 366, ["Germ lingual to", "the apical third"], 14.5, 20, "#e2e8f0", "middle") + _lines(300, 366, ["Germ directly apical:", "horizontal resorption"], 14.5, 20, "#e2e8f0", "middle"))
    p.append(_panel(417, 48, 383, 366, "PRIMARY MOLAR", "#fbbf24") + _gum(431, 170, 355, 170))
    p.append(_tooth_side(520, 170, 96, "", crown=48, root=112) + _tooth_side(520, 266, 40, "", False, 0, "#fde68a", 38, 12, False) + _lines(456, 110, ["1"], 20, 20, "#fde68a", "middle"))
    p.append('<path d="M508 208 H532" stroke="#f43f5e" stroke-width="5"/>')
    p.append(_tooth_side(700, 170, 96, "", crown=48, root=30) + _tooth_side(700, 262, 40, "", False, 0, "#fde68a", 40, 46, False) + '<path d="M672 204 H728" stroke="#f43f5e" stroke-width="5"/>' + _lines(636, 110, ["2"], 20, 20, "#fde68a", "middle") + _arrow(592, 200, 634, 200, "#94a3b8"))
    p.append(_lines(520, 366, ["Bone between the", "roots goes first"], 14.5, 20, "#e2e8f0", "middle") + _lines(700, 366, ["Then the inner", "root surfaces"], 14.5, 20, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch14_timeline():
    p = [_SVG_OPEN.format(w=820, h=400), _TITLE.format(x=410, t="ERUPTION OF THE PRIMARY TEETH IN MONTHS (TPD p147)")]
    X = lambda m: 70 + (m - 5) * 36
    p.append(f'<line x1="{X(5)}" y1="205" x2="{X(25)}" y2="205" stroke="#94a3b8" stroke-width="4"/>')
    for m in range(6, 25, 2):
        p.append(f'<line x1="{X(m)}" y1="197" x2="{X(m)}" y2="213" stroke="#e2e8f0" stroke-width="2"/>')
    n = {"A": "central", "B": "lateral", "C": "canine", "D": "1st molar", "E": "2nd molar"}
    for t, m, d in (("A", 7.5, "7 1/2"), ("B", 9, "9"), ("D", 14, "14"), ("C", 18, "18"), ("E", 24, "24")):
        x, b = X(m) + (-8 if t == "A" else 14 if t == "B" else 0), 60 if t in "DE" else 34
        p.append(_tooth_side(x, 130, b, t, True, crown=40, root=36, two=t in "DE") + _arrow(x, 176, X(m), 199, "#38bdf8") + _lines(x, 86, [d], 17, 18, "#7dd3fc", "middle"))
    for t, m, d in (("A", 6, "6"), ("B", 7, "7"), ("D", 12, "12"), ("C", 16, "16"), ("E", 20, "20")):
        x, b = X(m) + (-14 if t == "A" else 14 if t == "B" else 0), 60 if t in "DE" else 34
        p.append(_tooth_side(x, 282, b, t, False, crown=40, root=36, two=t in "DE") + _arrow(x, 236, X(m), 212, "#fbbf24") + _lines(x, 340, [d], 17, 18, "#fde68a", "middle"))
    p.append(_lines(24, 66, ["UPPER"], 15, 18, "#7dd3fc") + _lines(24, 366, ["LOWER"], 15, 18, "#fde68a"))
    p.append(_lines(430, 384, ["A central | B lateral | C canine | D first molar | E second molar. Order: A, B, D, C, E"], 14.5, 18, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch14_dental_age():
    p = [_SVG_OPEN.format(w=820, h=400), _TITLE.format(x=410, t="ESTIMATING DENTAL AGE FROM FOUR TEETH (TOP p102)")]
    for x, t, c, up, lo in ((20, "BIRTH TO 9 YEARS", "#38bdf8", ("11", 40), ("46", "44", "43")), (417, "10 YEARS ONWARDS", "#fbbf24", ("13", 36), ("47", "44", "43"))):
        p.append(_panel(x, 48, 383, 220, t, c))
        p.append(_tooth_side(x + 300, 128, up[1], up[0], True, crown=42, root=36, two=False) + _lines(x + 230, 124, ["UPPER"], 14, 18, "#94a3b8", "middle") + _lines(x + 340, 214, ["LOWER"], 14, 18, "#94a3b8", "middle"))
        for k, n in enumerate(lo):
            p.append(_tooth_side(x + 70 + k * 88, 214, 70 if k == 0 else 42, n, False, crown=42, root=40, two=k == 0))
    for i, (a, b) in enumerate((("1. STAGE", "Read each tooth on the OPG"), ("2. AGE", "Look up the age for each stage"), ("3. MEAN", "Average the four ages"))):
        p.append(_box(20 + i * 265, 286, 250, 58, "#34d399", [(a, "#6ee7b7", True), (b, "#e2e8f0", False)], 15))
        if i:
            p.append(_arrow(4 + i * 265, 315, 19 + i * 265, 315, "#34d399"))
    p.append(_lines(410, 376, ["Leave out any tooth with a closed apex. Left or right side makes no difference."], 15, 18, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch15_signs():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="SIGNS OF TEETHING (TPD p152; TOP p100-101)")]
    p.append('<ellipse cx="410" cy="232" rx="118" ry="140" fill="#f5cfae" stroke="#b4805a" stroke-width="2.5"/>')
    p.append('<ellipse cx="290" cy="232" rx="17" ry="30" fill="#f5cfae" stroke="#b4805a" stroke-width="2.5"/><ellipse cx="530" cy="232" rx="17" ry="30" fill="#fb7185" stroke="#b4805a" stroke-width="2.5"/>')
    p.append('<path d="M396 98 Q410 74 428 94" fill="none" stroke="#7c5a3a" stroke-width="5"/>')
    for x in (362, 458):
        p.append(f'<path d="M{x - 18} 208 Q{x} 192 {x + 18} 208" fill="none" stroke="#5b3a22" stroke-width="4"/><path d="M{x - 18} 184 L{x + 18} {190 if x < 410 else 178}" stroke="#7c5a3a" stroke-width="3"/>')
    p.append('<circle cx="470" cy="262" r="26" fill="#f43f5e" opacity="0.55"/><ellipse cx="410" cy="306" rx="52" ry="33" fill="#fb7185" opacity="0.45"/>')
    p.append('<ellipse cx="410" cy="302" rx="36" ry="21" fill="#4c0519" stroke="#9f1239" stroke-width="3"/><path d="M380 309 Q410 296 440 309 Q410 330 380 309 Z" fill="#fb7185"/><path d="M419 303 q8 -9 16 1 l-2 6 h-13 Z" fill="#fecdd3"/>')
    p.append('<path d="M388 322 q-7 24 0 33 q9 -7 5 -33 Z" fill="#7dd3fc" opacity="0.9"/><path d="M405 236 Q410 252 416 236" fill="none" stroke="#b4805a" stroke-width="3"/>')
    def tag(x, y, x2, y2, a, b, c, anc):
        return f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="2"/>' + _lines(x + (8 if anc == "start" else -8), y - 2, [a, b], 15, 19, "#e2e8f0", anc)
    p.append(tag(600, 150, 542, 214, "Ear rubbed on the", "side of the tooth", "#fda4af", "start") + tag(600, 262, 496, 262, "Red, flushed cheek", "", "#fda4af", "start") + tag(600, 352, 432, 308, "Swollen, red gum", "over the tooth", "#fda4af", "start"))
    p.append(tag(220, 150, 350, 188, "Irritable, crying,", "poor sleep", "#7dd3fc", "end") + tag(220, 272, 362, 298, "Circumoral rash", "", "#7dd3fc", "end") + tag(220, 360, 386, 345, "Drooling", "", "#7dd3fc", "end"))
    p.append(_lines(410, 422, ["Symptoms pass on the day of eruption or the day after. Severe illness: refer to a physician."], 15, 18, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch15_ladder():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="MANAGEMENT OF TEETHING, STEWARD'S STEPS (TPD p153-154)")]
    for i, (t, a, b, c) in enumerate((("1. COLD OBJECT TO BITE", "Chilled solid ring, cucumber,", "sugar-free rusk; reassure", "#38bdf8"), ("2. PARACETAMOL ELIXIR", "Sugar-free, every 4 to 6 hours,", "maximum four doses in 24 hours", "#fbbf24"), ("3. LIGNOCAINE GEL", "7.5 mm, 20 minutes apart,", "maximum six times a day", "#f43f5e"))):
        x, y = 20 + i * 90, 296 - i * 118
        p.append(_box(x, y, 316, 96, c, [(t, c, True), (a, "#e2e8f0", False), (b, "#e2e8f0", False)], 16.5))
        if i:
            p.append(_arrow(x + 30, y + 116, x + 30, y + 98, c))
    p.append(_box(20, 60, 160, 104, "#94a3b8", [("PARACETAMOL", "#fde68a", True), ("3-12 mo: 60-120 mg", "#e2e8f0", False), ("1-5 yr: 120-250 mg", "#e2e8f0", False)], 14.5))
    p.append(_panel(560, 60, 240, 332, "NEVER", "#f43f5e"))
    for i, (a, b) in enumerate((("Ring tied to the neck", "strangulation"), ("Honey, sugar or jam", "caries"), ("Alcohol on the gums", "hypoglycemia"), ("Medicine in the bottle", "unknown dose"))):
        y = 118 + i * 70
        p.append(f'<path d="M578 {y - 12} l16 16 M594 {y - 12} l-16 16" stroke="#f43f5e" stroke-width="4"/>' + _lines(606, y, [a, b], 15, 21, "#e2e8f0"))
    return "".join(p) + '</svg>'


def _svg_ch15_problems():
    p = [_SVG_OPEN.format(w=820, h=420), _TITLE.format(x=410, t="ERUPTION HEMATOMA AND ERUPTION SEQUESTRUM (TPD p154-155)")]
    for i, (t, c, n) in enumerate((("ERUPTION HEMATOMA", "#a78bfa", ["Bluish purple, blood-filled", "Primary second or first permanent molar", "Self-limited: observe"]), ("ERUPTION SEQUESTRUM", "#fbbf24", ["Cementum-like hard fragment", "First permanent molar, central fossa", "Remove only if it irritates"]))):
        x = 20 + i * 397
        m = x + 191
        p.append(_panel(x, 48, 383, 356, t, c) + _gum(x + 14, 170, 355, 130))
        if i == 0:
            p.append(f'<path d="M{m - 74} 176 Q{m - 60} 98 {m} 98 Q{m + 60} 98 {m + 74} 176 Z" fill="#6d28d9" stroke="#c4b5fd" stroke-width="3"/>' + _tooth_side(m, 222, 96, "", crown=50, root=56) + _lines(m, 134, ["blood"], 16, 18, "#ffffff", "middle"))
        else:
            p.append(_tooth_side(m, 216, 96, "", crown=54, root=60) + f'<path d="M{m - 60} 171 Q{m} 140 {m + 60} 171 Z" fill="#e07a8d"/><path d="M{m - 13} 166 l5 -9 l13 -1 l8 8 l-10 5 Z" fill="#fde68a" stroke="#92400e" stroke-width="1.8"/>' + _arrow(m + 96, 118, m + 18, 156, "#fbbf24") + _lines(m + 100, 110, ["fragment"], 16, 18, "#fde68a", "middle"))
        p.append(_lines(m, 334, n, 15, 24, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch15_hebling():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="NATAL AND NEONATAL TEETH: HEBLING'S CATEGORIES, 1997 (TPD p156)")]
    for i, (t, n) in enumerate((("CATEGORY 1", ["Shell-like crown,", "no root"]), ("CATEGORY 2", ["Solid crown, little", "or no root"]), ("CATEGORY 3", ["Incisal edge", "just erupted"]), ("CATEGORY 4", ["Swelling, tooth", "felt beneath"]))):
        x = 20 + i * 198
        m = x + 93
        c = ("#38bdf8", "#34d399", "#fbbf24", "#f43f5e")[i]
        p.append(_panel(x, 48, 186, 266, t, c) + _gum(x + 8, 160, 170, 84))
        if i < 2:
            p.append(f'<path d="M{m - 24} 168 L{m - 27} 112 Q{m} 104 {m + 27} 112 L{m + 24} 168 Z" fill="{"none" if i == 0 else "#f8fafc"}" stroke="#f8fafc" stroke-width="{6 if i == 0 else 2}"/><path d="M{m - 42} 168 Q{m - 32} 152 {m - 25} 164 M{m + 42} 168 Q{m + 32} 152 {m + 25} 164" stroke="#e07a8d" stroke-width="8" fill="none"/>')
            if i == 1:
                p.append(f'<path d="M{m - 20} 170 L{m - 12} 186 H{m + 12} L{m + 20} 170 Z" fill="#fde68a"/>')
        elif i == 2:
            p.append(f'<path d="M{m - 24} 214 L{m - 27} 148 Q{m} 140 {m + 27} 148 L{m + 24} 214 Z" fill="#f8fafc"/><rect x="{m - 40}" y="160" width="80" height="9" fill="#e07a8d"/><path d="M{m - 27} 159 L{m - 27} 148 Q{m} 140 {m + 27} 148 L{m + 27} 159 Z" fill="#f8fafc"/>')
        else:
            p.append(f'<path d="M{m - 56} 169 Q{m} 92 {m + 56} 169 Z" fill="#e07a8d"/><path d="M{m - 22} 204 L{m - 25} 146 Q{m} 138 {m + 25} 146 L{m + 22} 204 Z" fill="#f8fafc" opacity="0.8" stroke="#475569" stroke-dasharray="4,3" stroke-width="2"/>')
        p.append(_lines(m, 274, n, 15, 21, "#e2e8f0", "middle"))
    p.append(_box(20, 330, 383, 84, "#34d399", [("STABLE: LEAVE IT", "#6ee7b7", True), ("Grind a sharp edge; explain to the parents", "#e2e8f0", False)], 15.5) + _box(417, 330, 383, 84, "#f43f5e", [("MAY BE ASPIRATED: EXTRACT", "#fda4af", True), ("Then curette the socket", "#e2e8f0", False)], 15.5))
    return "".join(p) + '</svg>'


def _svg_ch16_gumpads():
    from math import cos, sin, pi
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="GUM PADS AT BIRTH (TPD p160-161; TOP p60-61)")]
    p.append(_panel(20, 48, 440, 386, "UPPER PAD, SEEN FROM BELOW", "#f43f5e") + _panel(476, 48, 324, 386, "SIDE VIEW: INFANTILE OPEN BITE", "#38bdf8"))
    cx, cy, rx, ry = 240, 290, 130, 170
    pt = lambda a, k: (cx + rx * k * cos(a), cy - ry * k * sin(a))
    arc = lambda k, a0=0.0, a1=pi: "M" + " L".join("%.1f %.1f" % pt(a0 + (a1 - a0) * i / 40, k) for i in range(41))
    p.append(f'<path d="{arc(0.8)}" fill="none" stroke="#e07a8d" stroke-width="64" stroke-linecap="round"/>')
    p.append(f'<path d="{arc(0.86)}" fill="none" stroke="#7f1d1d" stroke-width="3" stroke-dasharray="6,4"/><path d="{arc(0.565)}" fill="none" stroke="#38bdf8" stroke-width="3.5"/>')
    for i in range(1, 10):
        a = pi * i / 10
        (x1, y1), (x2, y2) = pt(a, 0.62), pt(a, 1.0)
        s = i in (2, 8)
        p.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{"#fbbf24" if s else "#9f1239"}" stroke-width="{7 if s else 2}"/>')
    for i, n in enumerate("EDCBAABCDE"):
        x, y = pt(pi - pi * (i + 0.5) / 10, 0.95)
        p.append(f'<text x="{x:.0f}" y="{y + 5:.0f}" fill="#0b1329" font-size="15" font-weight="700" text-anchor="middle">{n}</text>')
    p.append(_lines(240, 268, ["PALATE"], 15, 18, "#94a3b8", "middle"))
    for y, c, t in ((348, "#fbbf24", "Lateral sulcus: between C and D segments"), (376, "#38bdf8", "Gingival groove: pad meets palate"), (404, "#fca5a5", "Dental groove (dashed): splits the pad in two")):
        p.append(f'<line x1="44" y1="{y - 5}" x2="70" y2="{y - 5}" stroke="{c}" stroke-width="5"/>' + _lines(80, y, [t], 15, 18, "#e2e8f0"))
    p.append('<path d="M520 122 H770 V206 Q740 214 700 202 Q650 172 600 176 Q548 184 520 150 Z" fill="#e07a8d" stroke="#fda4af" stroke-width="2"/><path d="M560 262 Q590 240 640 230 Q700 208 770 210 V290 H560 Z" fill="#c75a70" stroke="#fda4af" stroke-width="2"/>')
    p.append(_lines(648, 156, ["UPPER"], 15, 18, "#0b1329", "middle") + _lines(690, 264, ["LOWER"], 15, 18, "#0b1329", "middle") + _lines(496, 226, ["space"], 15, 18, "#7dd3fc") + _arrow(540, 221, 574, 212, "#38bdf8"))
    p.append(_lines(638, 330, ["Contact only in the molar region", "Upper pad wider and longer", "Lower lateral sulcus lies distal", "Normal: helps suckling"], 15, 26, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch16_spaces():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="PRIMATE SPACES AND ARCH DIMENSIONS (TPD p161-164; TOP p118)")]
    p.append(_panel(20, 48, 460, 376, "PRIMATE SPACES, SIDE VIEW", "#fbbf24") + _panel(496, 48, 304, 376, "ARCH DIMENSIONS", "#38bdf8"))
    p.append(_gum(34, 140, 432, 46, True) + _gum(34, 262, 432, 46))
    for x, w, n in ((66, 40, "A"), (108, 34, "B"), (178, 38, "C"), (240, 58, "D"), (314, 70, "E")):
        p.append(_tooth_side(x + 30, 141, w, n, True, crown=48, root=26, two=n in "DE"))
    for x, w, n in ((62, 30, "A"), (96, 30, "B"), (132, 34, "C"), (216, 62, "D"), (294, 76, "E")):
        p.append(_tooth_side(x + 30, 261, w, n, False, crown=48, root=26, two=n in "DE"))
    p.append('<rect x="158" y="142" width="28" height="52" fill="#fbbf24" opacity="0.85"/><rect x="182" y="210" width="30" height="52" fill="#fbbf24" opacity="0.85"/>')
    p.append(_lines(250, 340, ["Upper: between B and C (mesial to the canine)", "Lower: between C and D (distal to the canine)", "Physiologic space: average 4 mm upper, 3 mm lower"], 15, 28, "#e2e8f0", "middle"))
    p.append(_palate(648, 210, 1.35))
    p.append('<line x1="648" y1="92" x2="648" y2="280" stroke="#fbbf24" stroke-width="3"/><line x1="580" y1="138" x2="716" y2="138" stroke="#38bdf8" stroke-width="3"/><line x1="550" y1="262" x2="746" y2="262" stroke="#34d399" stroke-width="3"/>')
    for y, c, t in ((326, "#fbbf24", "Arch length"), (352, "#38bdf8", "Bicanine width"), (378, "#34d399", "Bimolar width"), (404, "#f8fafc", "Perimeter: along the edges, E to E")):
        p.append(f'<line x1="514" y1="{y - 5}" x2="538" y2="{y - 5}" stroke="{c}" stroke-width="5"/>' + _lines(548, y, [t], 15, 18, "#e2e8f0"))
    return "".join(p) + '</svg>'


def _svg_ch16_planes():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="TERMINAL PLANES AND THEIR FATE (TPD p162-166)")]
    for i, (t, c, d, pc, r) in enumerate((("FLUSH", "#fbbf24", 0, "74 percent", ["Molars erupt end to end", "Shift 2 to 3 mm: Class I (56%)", "No shift: Class II (44%)"]), ("MESIAL STEP", "#34d399", -26, "14 percent", ["Lower molar is ahead", "Straight into Class I", "More growth: Class III"]), ("DISTAL STEP", "#f43f5e", 26, "10 percent", ["Lower molar is behind", "Class II", "Does not improve with age"]))):
        x = 20 + i * 265
        m = x + 112
        p.append(_panel(x, 48, 250, 366, t, c) + _tooth_side(m, 138, 84, "E", True, crown=54, root=46) + _tooth_side(m + d, 252, 84, "E", False, crown=54, root=46))
        u, l = m + 45, m + d + 45
        p.append(f'<path d="M{u} 92 V195 H{l} V298" fill="none" stroke="{c}" stroke-width="4"/>')
        p.append(_lines(x + 16, 110, ["front"], 13, 18, "#94a3b8") + _lines(x + 125, 324, [pc], 16, 20, c, "middle") + _lines(x + 125, 352, r, 14.5, 23, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch16_leeway():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="LEEWAY SPACE AND INCISOR LIABILITY (TPD p166-167)")]
    p.append(_panel(20, 48, 420, 376, "LEEWAY SPACE OF NANCE, ONE SIDE", "#34d399") + _panel(456, 48, 344, 376, "INCISOR LIABILITY", "#f43f5e"))
    x = 46
    for n, w in (("C", 72), ("D", 108), ("E", 130)):
        p.append(f'<rect x="{x}" y="92" width="{w}" height="66" rx="14" fill="#f8fafc" stroke="#475569" stroke-width="2"/><text x="{x + w / 2}" y="132" fill="#0b1329" font-size="20" font-weight="700" text-anchor="middle">{n}</text>')
        x += w
    x = 46
    for n, w in (("3", 90), ("4", 88), ("5", 88)):
        p.append(f'<rect x="{x}" y="172" width="{w}" height="66" rx="14" fill="#fde68a" stroke="#475569" stroke-width="2"/><text x="{x + w / 2}" y="212" fill="#0b1329" font-size="20" font-weight="700" text-anchor="middle">{n}</text>')
        x += w
    p.append('<rect x="314" y="172" width="42" height="66" fill="#34d399" opacity="0.8"/>' + _arrow(400, 268, 340, 240, "#34d399") + _lines(424, 288, ["spare space"], 15.5, 18, "#6ee7b7", "end"))
    p.append(_lines(230, 324, ["Maxilla 1.8 mm (0.9 mm each side)", "Mandible 3.4 mm (1.7 mm each side)", "E wider than 5: E-space"], 16, 28, "#e2e8f0", "middle") + _lines(230, 408, ["Teeth not to scale"], 13, 18, "#94a3b8", "middle"))
    p.append(_box(474, 86, 148, 64, "#f43f5e", [("MAXILLA", "#fda4af", True), ("short by 7 mm", "#ffffff", True)], 16) + _box(634, 86, 148, 64, "#f43f5e", [("MANDIBLE", "#fda4af", True), ("short by 5 mm", "#ffffff", True)], 16))
    p.append(_lines(628, 184, ["MADE UP BY"], 15, 18, "#6ee7b7", "middle"))
    for i, (a, b) in enumerate((("1. Spaces between primary incisors", "4 mm upper, 3 mm lower"), ("2. Wider intercanine distance", "boys 6 and 4 mm, girls 4.5 and 4 mm"), ("3. Longer anterior arch", "incisors erupt further forward"), ("4. Proclination", "interincisal angle 150 to 123 degrees"))):
        p.append(_lines(474, 214 + i * 54, [a, b], 15, 21, "#e2e8f0"))
    return "".join(p) + '</svg>'


def _svg_ch16_duckling():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="UGLY DUCKLING STAGE, BROADBENT 1937 (TPD p168)")]
    for i, (t, c, n) in enumerate((("8 TO 11 YEARS", "#f43f5e", ["Canines press on the lateral roots", "Roots go mesially, crowns flare", "Midline space opens"]), ("AFTER THE CANINES ERUPT", "#34d399", ["Canines press on the crowns", "Incisors straighten", "Space closes without treatment"]))):
        x = 20 + i * 397
        m = x + 191
        p.append(_panel(x, 48, 383, 376, t, c) + _gum(x + 14, 222, 355, 134, True))
        for s in (-1, 1):
            if i == 0:
                p.append(_tooth_side(m + s * 28, 220, 46, "1", True, -s * 7, crown=62, root=92, two=False) + _tooth_side(m + s * 86, 218, 36, "2", True, -s * 15, crown=52, root=86, two=False))
                p.append(_tooth_side(m + s * 118, 126, 42, "3", True, s * 8, "#fde68a", 44, 28, False) + _arrow(m + s * 104, 178, m + s * 84, 180, "#f43f5e"))
            else:
                p.append(_tooth_side(m + s * 23, 220, 46, "1", True, 0, crown=62, root=92, two=False) + _tooth_side(m + s * 64, 220, 36, "2", True, 0, crown=54, root=86, two=False) + _tooth_side(m + s * 104, 220, 42, "3", True, 0, "#fde68a", 60, 96, False) + _arrow(m + s * 150, 252, m + s * 128, 252, "#34d399"))
        if i == 0:
            p.append(_arrow(m, 322, m, 288, "#fbbf24") + _lines(m, 340, ["gap"], 15, 18, "#fde68a", "middle"))
        p.append(_lines(m, 364, n, 15.5, 23, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch16_keys():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="ANDREWS' SIX KEYS OF OCCLUSION (TPD p169-171)")]
    K = (("1. MOLAR RELATION", "Upper MB cusp in the", "groove of the lower 6"), ("2. ANGULATION (TIP)", "Gingival part of the", "crown axis is distal"), ("3. INCLINATION", "Upper incisor positive,", "lower incisor negative"), ("4. NO ROTATION", "A rotated molar", "takes more space"), ("5. TIGHT CONTACTS", "No gaps between", "neighbouring teeth"), ("6. CURVE OF SPEE", "Nearly flat, not more", "than 1.5 mm"))
    for i, (t, a, b) in enumerate(K):
        x, y = 20 + (i % 3) * 265, 48 + (i // 3) * 218
        c = ("#38bdf8", "#34d399", "#fbbf24", "#f43f5e", "#a78bfa", "#22d3ee")[i]
        m, h = x + 125, y + 100
        p.append(_panel(x, y, 250, 208, t, c))
        if i == 0:
            p.append(_tooth_side(m + 12, y + 58, 74, "6", True, crown=42, root=16) + f'<path d="M{m - 44} {y + 146} L{m - 42} {y + 110} L{m - 26} {y + 100} L{m - 12} {y + 114} L{m + 4} {y + 102} L{m + 18} {y + 113} L{m + 32} {y + 104} L{m + 44} {y + 114} L{m + 44} {y + 146} Z" fill="#f8fafc" stroke="#475569" stroke-width="2"/><path d="M{m - 12} {y + 114} V{y + 134} M{m + 18} {y + 113} V{y + 130}" stroke="#475569" stroke-width="2"/>' + _lines(m + 3, y + 143, ["6"], 13, 14, "#0b1329", "middle"))
        elif i == 1:
            p.append(_tooth_side(m, y + 88, 46, "", True, 10, crown=48, root=40, two=False) + f'<line x1="{m + 10}" y1="{y + 34}" x2="{m - 12}" y2="{y + 150}" stroke="#34d399" stroke-width="3"/><line x1="{m}" y1="{y + 34}" x2="{m}" y2="{y + 150}" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5,4"/>' + _lines(m - 88, y + 98, ["mesial"], 14, 18, "#94a3b8", "middle") + _lines(m + 84, y + 98, ["distal"], 14, 18, "#94a3b8", "middle"))
        elif i == 2:
            p.append(f'<g transform="translate({m - 58},{y + 48}) rotate(16)"><path d="M-12 0 Q-16 54 -8 88 L2 88 Q14 44 13 0 Z" fill="#f8fafc" stroke="#475569" stroke-width="2"/></g><g transform="translate({m + 52},{y + 142}) rotate(7)"><path d="M-12 0 Q-13 -46 -5 -84 L3 -84 Q13 -46 12 0 Z" fill="#f8fafc" stroke="#475569" stroke-width="2"/></g>')
            p.append(_lines(m - 58, y + 154, ["upper +"], 14, 18, "#fde68a", "middle") + _lines(m + 86, y + 100, ["lower -"], 14, 18, "#fde68a", "middle") + _lines(m - 108, y + 100, ["lip"], 13, 18, "#94a3b8", "middle"))
        elif i == 3:
            for k, (dx, r) in enumerate(((-62, 0), (50, 45))):
                p.append(f'<g transform="translate({m + dx},{h - 6}) rotate({r})"><rect x="-26" y="-34" width="52" height="68" rx="12" fill="#f8fafc" stroke="#475569" stroke-width="2"/><path d="M-12 0 H12 M0 -16 V16" stroke="#475569" stroke-width="2.5"/></g>')
            p.append(f'<path d="M{m - 88} {y + 148} H{m - 36}" stroke="#34d399" stroke-width="5"/><path d="M{m + 11} {y + 148} H{m + 89}" stroke="#f43f5e" stroke-width="5"/>')
        elif i == 4:
            p.append("".join(_tooth_side(m + dx, y + 104, w, "", False, crown=50, root=34, two=w > 42) for dx, w in ((-76, 34), (-42, 34), (-6, 38), (36, 46), (88, 58))))
        else:
            p.append(f'<path d="M{m - 96} {h - 16} Q{m} {h + 8} {m + 96} {h - 16}" fill="none" stroke="#22d3ee" stroke-width="5"/><path d="M{m - 96} {h - 16} H{m + 96}" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5,4"/>' + _arrow(m, h - 48, m, h - 18, "#fbbf24") + _arrow(m, h + 34, m, h, "#fbbf24") + _lines(m + 44, h + 34, ["1.5 mm"], 15, 18, "#fde68a", "middle"))
        p.append(_lines(m, y + 176, [a, b], 14.5, 20, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch17_anterior():
    p = [_SVG_OPEN.format(w=820, h=560), _TITLE.format(x=410, t="PRIMARY ANTERIOR TEETH, LABIAL VIEW (TPD p175-177)")]
    st = 'fill="#f8fafc" stroke="#475569" stroke-width="2.5" stroke-linejoin="round"'
    rt = 'fill="#fde68a" stroke="#475569" stroke-width="2.5" stroke-linejoin="round"'
    # crowns drawn with the cervical line at y=0 and the incisal edge at positive y; mesial is to the left
    T = (("UPPER CENTRAL", "#38bdf8", "M-24 0 Q0 -8 24 0 L36 34 Q34 48 26 50 L-36 52 Q-38 26 -24 0 Z", "M-22 -2 Q-12 -70 0 -84 Q12 -70 22 -2 Z", ["Wider than tall", "Mesial angle acute"]),
         ("UPPER LATERAL", "#34d399", "M-17 0 Q0 -7 17 0 L25 28 Q22 46 8 50 L-24 52 Q-26 24 -17 0 Z", "M-15 -2 Q-8 -78 2 -92 Q10 -78 15 -2 Z", ["Smaller", "Distal angle rounded"]),
         ("UPPER CANINE", "#fbbf24", "M-20 0 Q0 -7 20 0 L36 30 L8 62 L-36 26 Z", "M-19 -2 Q-26 -20 -17 -44 Q-8 -92 2 -100 Q12 -90 18 -44 Q26 -20 19 -2 Z", ["Mesial edge longer", "Root widens at the neck"]),
         ("LOWER CENTRAL", "#f43f5e", "M-14 0 Q0 -6 14 0 L20 46 L-20 46 Z", "M-13 -2 Q-6 -82 0 -92 Q6 -82 13 -2 Z", ["Symmetric", "Edge straight"]),
         ("LOWER LATERAL", "#a78bfa", "M-15 0 Q0 -6 15 0 L23 38 Q20 44 14 45 L-22 54 Z", "M-14 -2 Q-6 -78 12 -100 Q14 -70 14 -2 Z", ["Edge slopes distally", "Apex bends distally"]),
         ("LOWER CANINE", "#22d3ee", "M-16 0 Q0 -6 16 0 L26 24 L-8 62 L-24 34 Z", "M-15 -2 Q-7 -86 1 -98 Q9 -84 15 -2 Z", ["Distal edge longer", "Slender crown"]))
    for i, (t, c, cr, ro, n) in enumerate(T):
        x, y = 20 + (i % 3) * 265, 48 + (i // 3) * 246
        lower = i > 2
        m, cy = x + 125, y + (97 if lower else 134)
        f = ' scale(1,-1)' if lower else ''
        p.append(_panel(x, y, 250, 236, t, c) + f'<g transform="translate({m},{cy}){f}"><path d="{ro}" {rt}/><path d="{cr}" {st}/>')
        if i == 2:
            p.append('<path d="M-36 26 L8 62" stroke="#f43f5e" stroke-width="5"/>')
        if i == 5:
            p.append('<path d="M26 24 L-8 62" stroke="#f43f5e" stroke-width="5"/>')
        p.append('</g>' + _lines(x + 14, y + 124, ["mesial"], 14, 18, "#94a3b8") + _lines(x + 236, y + 124, ["distal"], 14, 18, "#94a3b8", "end"))
        p.append(_lines(m, y + 212, [n[0]], 14.5, 20, "#e2e8f0", "middle") + _lines(m, y + 229, [n[1]], 14.5, 20, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch17_molars():
    p = [_SVG_OPEN.format(w=820, h=520), _TITLE.format(x=410, t="PRIMARY MOLARS, OCCLUSAL VIEW (TPD p177-179)")]
    # buccal at the top, mesial to the left
    T = (("UPPER FIRST: TRIANGULAR", "#38bdf8", "M-62 -46 Q0 -60 62 -44 Q66 -10 34 36 Q0 60 -30 40 Q-66 0 -62 -46 Z", (("MB", -26, -24, 25), ("DB", 40, -24, 14), ("ML", -4, 20, 28)), ["Mesiolingual cusp largest", "MB cusp: 2/3 of buccal surface"]),
         ("UPPER SECOND: LIKE UPPER 6", "#34d399", "M-60 -50 Q0 -62 60 -48 Q70 0 56 46 Q0 60 -52 50 Q-72 0 -60 -50 Z", (("MB", -32, -26, 21), ("DB", 30, -26, 21), ("ML", -22, 22, 27), ("DL", 38, 24, 14)), ["Four cusps, three pits", "Distolingual cusp smallest"]),
         ("LOWER FIRST: RHOMBOID", "#f43f5e", "M-72 -44 Q-10 -58 46 -44 Q66 -30 72 40 Q20 54 -42 42 Q-68 20 -72 -44 Z", (("MB", -34, -20, 25), ("DB", 28, -22, 17), ("ML", -18, 24, 19), ("DL", 40, 22, 14)), ["Heavy transverse ridge (red)", "Central pit most prominent"]),
         ("LOWER SECOND: LIKE LOWER 6", "#fbbf24", "M-76 -42 Q-10 -60 66 -42 Q84 -10 66 40 Q0 56 -66 44 Q-88 0 -76 -42 Z", (("MB", -46, -20, 20), ("DB", 4, -22, 23), ("D", 52, -14, 14), ("ML", -32, 24, 18), ("DL", 28, 24, 18)), ["Three buccal, two lingual cusps", "Distobuccal is the largest buccal"]))
    for i, (t, c, o, cu, n) in enumerate(T):
        x, y = 20 + (i % 2) * 397, 48 + (i // 2) * 232
        m, h = x + 191, y + 104
        p.append(_panel(x, y, 383, 222, t, c) + f'<g transform="translate({m},{h}) scale(1.05)"><path d="{o}" fill="#f8fafc" stroke="#475569" stroke-width="3"/>')
        if i == 2:
            p.append('<path d="M-34 -20 L-18 24" stroke="#f43f5e" stroke-width="13" stroke-linecap="round"/>')
        for k, cx, cy, r in cu:
            p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fde68a" fill-opacity="0.85" stroke="#b45309" stroke-width="1.5"/><text x="{cx}" y="{cy + 5}" fill="#0b1329" font-size="14" font-weight="700" text-anchor="middle">{k}</text>')
        if i == 2:
            p.append('<path d="M-30 -5 L-27 6" stroke="#f43f5e" stroke-width="9" stroke-linecap="round"/>')
        p.append('</g>' + _lines(x + 16, h - 26, ["buccal"], 14, 18, "#94a3b8") + _lines(x + 16, h + 40, ["lingual"], 14, 18, "#94a3b8") + _lines(x + 16, h + 7, ["mesial"], 14, 18, "#94a3b8") + _lines(x + 367, h + 7, ["distal"], 14, 18, "#94a3b8", "end"))
        p.append(_lines(m, y + 192, n, 15, 20, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch17_number():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="ALTERATIONS OF NUMBER AND SIZE (TOP p104-106)")]
    p.append(_panel(20, 48, 370, 376, "EXTRA TEETH IN THE UPPER ARCH", "#f43f5e") + _panel(406, 48, 394, 376, "THREE TYPES OF MICRODONTIA", "#38bdf8"))
    p.append(_palate(205, 218, 1.35))
    for x, y in ((205, 90), (322, 226), (300, 306)):
        p.append(f'<circle cx="{x}" cy="{y}" r="10" fill="#fbbf24" stroke="#0b1329" stroke-width="2"/>')
    p.append(_lines(222, 88, ["Mesiodens"], 15, 18, "#fde68a") + _lines(384, 206, ["Paramolar"], 15, 18, "#fde68a", "end") + _lines(284, 326, ["Distomolar"], 15, 18, "#fde68a", "end"))
    p.append(_lines(205, 358, ["Rudimentary or normal in size", "Too little lamina: hypodontia", "Overactive lamina: hyperdontia"], 15, 24, "#e2e8f0", "middle"))
    for i, (t, w, tw, n) in enumerate((("TRUE GENERALIZED", 150, [17] * 6, "all teeth small"), ("RELATIVE", 178, [23] * 6, "teeth normal, jaw large"), ("SINGLE TOOTH", 150, [24, 24, 12, 24, 24, 24], "upper lateral, third molar"))):
        y = 92 + i * 110
        p.append(f'<rect x="424" y="{y}" width="{w}" height="30" rx="12" fill="#e07a8d" stroke="#fda4af"/>')
        g = (w - sum(tw)) / 7.0
        x = 424 + g
        for k in tw:
            p.append(f'<rect x="{x:.1f}" y="{y + 18}" width="{k}" height="{int(k * 1.7)}" rx="5" fill="{"#fbbf24" if k == 12 else "#f8fafc"}" stroke="#475569" stroke-width="1.5"/>')
            x += k + g
        p.append(_lines(612, y + 20, [t], 15, 18, "#7dd3fc") + _lines(612, y + 42, [n], 14.5, 18, "#e2e8f0"))
    p.append(_lines(603, 410, ["No specific treatment"], 15, 18, "#94a3b8", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch17_shape():
    p = [_SVG_OPEN.format(w=820, h=520), _TITLE.format(x=410, t="ALTERATIONS OF SHAPE (TOP p106-109)")]
    e = 'fill="#f8fafc" stroke="#475569" stroke-width="2.5" stroke-linejoin="round"'
    pu = 'fill="#f43f5e" stroke="none"'
    one = "M-24 -52 Q0 -58 24 -52 Q28 -20 18 -4 Q12 40 0 62 Q-12 40 -18 -4 Q-28 -20 -24 -52 Z"
    A = (("GEMINATION", "#38bdf8", f'<path d="M-40 -54 Q-20 -62 0 -36 Q20 -62 40 -54 Q44 -20 24 0 Q14 44 0 62 Q-14 44 -24 0 Q-44 -20 -40 -54 Z" {e}/><path d="M-22 -34 Q-8 -10 0 -12 Q8 -10 22 -34 Q14 0 4 14 L0 50 L-4 14 Q-14 0 -22 -34 Z" {pu}/>', ["One bud divides", "Bifid crown, one canal"]),
         ("FUSION", "#34d399", f'<path d="M-44 -54 Q-20 -60 0 -44 Q20 -60 44 -54 Q46 -20 38 0 Q32 40 24 62 Q10 44 0 14 Q-10 44 -24 62 Q-32 40 -38 0 Q-46 -20 -44 -54 Z" {e}/><path d="M-28 -34 Q-18 -30 -18 0 L-24 48 Q-32 0 -28 -34 Z" {pu}/><path d="M28 -34 Q18 -30 18 0 L24 48 Q32 0 28 -34 Z" {pu}/>', ["Two buds, dentin confluent", "Two canals"]),
         ("CONCRESCENCE", "#fbbf24", f'<g transform="translate(-28,0) rotate(-3)"><path d="{one}" {e}/><path d="M-6 -30 H6 L0 46 Z" {pu}/></g><g transform="translate(28,0) rotate(3)"><path d="{one}" {e}/><path d="M-6 -30 H6 L0 46 Z" {pu}/></g><path d="M-14 8 Q0 2 14 8 L20 48 Q0 60 -20 48 Z" fill="#d97706" opacity="0.9"/>', ["Joined by cementum only", "Crowns separate"]),
         ("TALON CUSP", "#f43f5e", f'<path d="M-6 56 Q-26 20 -22 -6 Q-20 -40 -2 -62 Q8 -40 10 -24 Q30 -36 34 -40 Q32 -16 20 0 Q16 30 -6 56 Z" transform="scale(1,1)" {e}/>', ["Side view: extra cusp from the", "cingulum, half crown height"]),
         ("TAURODONTISM", "#a78bfa", f'<path d="M-40 -48 Q-20 -58 0 -46 Q20 -58 40 -48 Q42 0 36 36 Q30 58 20 62 Q12 52 0 46 Q-12 52 -20 62 Q-30 58 -36 36 Q-42 0 -40 -48 Z" {e}/><path d="M-22 -30 Q0 -20 22 -30 Q24 10 22 32 L20 52 L14 36 H-14 L-20 52 L-22 32 Q-24 10 -22 -30 Z" {pu}/>', ["Long body, short roots", "Big pulp, no cervical neck"]),
         ("DILACERATION", "#22d3ee", f'<path d="M-24 -54 Q0 -60 24 -54 Q28 -24 18 -6 Q16 12 26 26 L46 52 Q20 50 2 30 Q-14 12 -18 -6 Q-28 -24 -24 -54 Z" {e}/><path d="M-6 -34 H6 Q6 6 14 26 L32 44 Q8 34 0 14 Q-6 0 -6 -34 Z" {pu}/>', ["Root bent by injury", "Permanent upper incisors"]))
    for i, (t, c, s, n) in enumerate(A):
        x, y = 20 + (i % 3) * 265, 48 + (i // 3) * 232
        p.append(_panel(x, y, 250, 222, t, c) + f'<g transform="translate({x + 125},{y + 102})">{s}</g>' + _lines(x + 125, y + 192, n, 14.5, 20, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch17_structure():
    p = [_SVG_OPEN.format(w=820, h=400), _TITLE.format(x=410, t="ALTERATIONS OF STRUCTURE (TOP p109-111)")]
    D = "M-34 -30 Q-18 -46 0 -34 Q18 -46 34 -30 Q36 10 28 34 L22 92 L8 42 H-8 L-22 92 L-28 34 Q-36 10 -34 -30 Z"
    E = "M-48 28 Q-54 -30 -40 -56 Q-18 -70 0 -52 Q18 -70 40 -56 Q54 -30 48 28 L32 34 Q38 -10 32 -28 Q16 -42 0 -32 Q-16 -42 -32 -28 Q-38 -10 -32 34 Z"
    N = "M-39 28 Q-44 -20 -37 -38 Q-18 -54 0 -40 Q18 -54 37 -38 Q44 -20 39 28 L32 34 Q38 -10 32 -28 Q16 -42 0 -32 Q-16 -42 -32 -28 Q-38 -10 -32 34 Z"
    pulp = '<path d="M-16 -14 Q0 -4 16 -14 L15 26 L20 70 L6 32 H-6 L-20 70 L-15 26 Z" fill="#f43f5e"/>'
    S = (("NORMAL", "#94a3b8", E, "#f8fafc", "#fde68a", 1, ["Full enamel", "Normal pulp"]),
         ("HYPOPLASTIC", "#38bdf8", N, "#f8fafc", "#fde68a", 1, ["Thin, pitted", "or ridged"]),
         ("HYPOMATURATION", "#fbbf24", E, "#d6b98c", "#fde68a", 1, ["Mottled, soft,", "chips off"]),
         ("HYPOCALCIFIED", "#fb923c", "", "", "#fde68a", 1, ["Enamel lost,", "dentin cores"]),
         ("DENTINOGENESIS", "#a78bfa", "", "", "#8b9dc3", 0, ["Blue-brown dentin,", "pulp obliterated"]))
    for i, (t, c, en, ef, df, pl, n) in enumerate(S):
        x = 14 + i * 160
        m = x + 76
        p.append(f'<rect x="{x}" y="48" width="152" height="296" rx="12" fill="#111c33" stroke="{c}" stroke-width="2"/>' + _lines(m, 74, [t], 13.5, 18, c, "middle") + f'<g transform="translate({m},172)"><path d="{D}" fill="{df}" stroke="#475569" stroke-width="2"/>')
        if en:
            p.append(f'<path d="{en}" fill="{ef}" stroke="#475569" stroke-width="2"/>')
        if i == 1:
            p.append("".join(f'<circle cx="{a}" cy="{b}" r="2.6" fill="#475569"/>' for a, b in ((-38, 0), (-36, -22), (-18, -43), (18, -43), (36, -22), (38, 4))))
        if i == 2:
            p.append('<path d="M-46 -20 L-38 -16 M-20 -60 L-16 -46 M22 -58 L16 -46 M48 -8 L38 -4" stroke="#7c2d12" stroke-width="3"/>' + "".join(f'<circle cx="{a}" cy="{b}" r="4" fill="#f8fafc"/>' for a, b in ((-42, 8), (-34, -46), (32, -46), (43, 14))))
        if i == 3:
            p.append('<path d="M-46 30 Q-50 6 -44 -8 L-35 -4 Q-36 14 -31 33 Z" fill="#fb923c" stroke="#7c2d12" stroke-width="1.5"/>')
        if i == 4:
            p.append('<path d="M46 28 Q50 0 42 -20 L35 -14 Q37 8 31 33 Z" fill="#f8fafc" stroke="#475569" stroke-width="1.5"/><path d="M-4 26 L0 0 L4 26 Z" fill="#f43f5e"/>')
        p.append((pulp if pl else '') + '</g>' + _lines(m, 304, n, 14.5, 21, "#e2e8f0", "middle"))
    p.append(_lines(410, 376, ["Hypoplastic, hypomaturation and hypocalcified are the three basic forms of amelogenesis imperfecta"], 15, 20, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _baby_head(x, y, r=12):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f5cfae" stroke="#b4805a" stroke-width="1.6"/><path d="M{x - r} {y - 2} Q{x} {y - r * 1.9:.1f} {x + r} {y - 2} Q{x} {y - r * .7:.1f} {x - r} {y - 2} Z" fill="#7c5a3a"/>'


def _limb(d, w=9):
    return f'<path d="{d}" fill="none" stroke="#b4805a" stroke-width="{w + 2.5}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#f5cfae" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def _svg_ch10_ladder():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="GROSS MOTOR LADDER (TPD Table 10.1, p87)")]
    steps = (("3", "Neck", "holding"), ("5", "Sits with", "support"), ("8", "Sits", "alone"), ("9", "Stands with", "support"), ("12", "Stands", "alone"), ("13", "Walks", "alone"))
    for i, (m, a, b) in enumerate(steps):
        x, y = 20 + i * 131, 318 - i * 34
        c = ("#38bdf8", "#38bdf8", "#34d399", "#34d399", "#fbbf24", "#f43f5e")[i]
        p.append(f'<rect x="{x}" y="{y}" width="125" height="{404 - y}" fill="#13223e" stroke="{c}" stroke-width="2"/>')
        p.append(f'<text x="{x + 62}" y="{y + 27}" fill="{c}" font-size="18" font-weight="700" text-anchor="middle">{m} mo</text>' + _lines(x + 62, y + 48, [a, b], 15, 18, "#e2e8f0", "middle"))
        g, m2 = y - 6, x + 62
        if i == 0:
            p.append(_limb(f"M{m2 - 44} {g} L{m2 - 6} {g - 4} L{m2 + 14} {g - 20}", 12) + _limb(f"M{m2 + 10} {g - 16} L{m2 + 22} {g}") + _baby_head(m2 + 24, g - 34))
        elif i in (1, 2):
            p.append(_limb(f"M{m2 + 34} {g} L{m2 - 4} {g - 2} L{m2 - 6} {g - 34}", 12) + _limb(f"M{m2 - 6} {g - 30} L{m2 + 16} {g - 18}") + _baby_head(m2 - 5, g - 52))
            if i == 1:
                p.append(f'<path d="M{m2 - 46} {g + 3} V{g - 44} H{m2 - 22}" fill="none" stroke="#94a3b8" stroke-width="5"/>')
        else:
            sp = 15 if i == 5 else 6
            p.append(_limb(f"M{m2 - sp} {g - 2} L{m2} {g - 30} L{m2 + sp} {g - 2}") + _limb(f"M{m2} {g - 30} L{m2} {g - 54}", 12) + _baby_head(m2, g - 72))
            if i == 3:
                p.append(_limb(f"M{m2} {g - 50} L{m2 + 26} {g - 42}", 7) + f'<path d="M{m2 + 22} {g - 36} H{m2 + 54} M{m2 + 50} {g - 36} V{g + 3}" stroke="#94a3b8" stroke-width="5" fill="none"/>')
            else:
                p.append(_limb(f"M{m2 - 22} {g - 60} L{m2} {g - 50} L{m2 + 22} {g - 60}", 7))
    p.append(_lines(410, 432, ["Then: runs 18 months, walks upstairs 24 months, rides a tricycle 36 months. Head first, legs last."], 15.5, 18, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch10_language_social():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="LANGUAGE ABOVE, SOCIAL BELOW (TPD Tables 10.3 and 10.4, p92)")]
    p.append('<rect x="30" y="212" width="760" height="22" rx="11" fill="#1e293b" stroke="#64748b" stroke-width="1.6"/>')
    xs = {2: 60, 3: 148, 6: 256, 9: 364, 12: 472, 18: 580, 24: 670, 36: 760}
    for m, x in xs.items():
        p.append(f'<circle cx="{x}" cy="223" r="15" fill="#0b1329" stroke="#fde68a" stroke-width="2"/><text x="{x}" y="228" fill="#fde68a" font-size="14.5" font-weight="700" text-anchor="middle">{m}</text>')
    for m, r, h in ((3, ["Cooing"], 150), (6, ["Mono-", "syllables"], 84), (9, ["Bisyllables", "mama, baba"], 150), (12, ["Two words", "with meaning"], 84), (18, ["Ten words"], 150), (24, ["Simple", "sentence"], 84), (36, ["Tells a", "story"], 150)):
        p.append(f'<line x1="{xs[m]}" y1="208" x2="{xs[m]}" y2="{h + len(r) * 18 - 10}" stroke="#7dd3fc" stroke-width="2"/>' + _lines(xs[m], h, r, 15.5, 18, "#bae6fd", "middle"))
    for m, r, h in ((2, ["Social", "smile"], 296), (3, ["Recognizes", "mother"], 358), (6, ["Smiles at", "mirror"], 296), (9, ["Waves", "bye-bye"], 358), (12, ["Simple ball", "game"], 296), (36, ["Knows", "gender"], 296)):
        p.append(f'<line x1="{xs[m]}" y1="238" x2="{xs[m]}" y2="{h - 16}" stroke="#fda4af" stroke-width="2"/>' + _lines(xs[m], h, r, 15.5, 18, "#fecdd3", "middle"))
    p.append(_lines(625, 330, ["15 mo: empathy", "24 mo: masks emotions"], 15, 20, "#c4b5fd", "middle"))
    p.append(_lines(410, 420, ["Age in months. Present from birth: crying, bonding, and the emotions anger, joy and fear."], 15.5, 18, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch10_reflex_bars():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="NEONATAL REFLEXES: APPEARANCE AND EXIT (TPD p95)")]
    x0, xb, x1 = 190, 420, 790
    pre, post = (xb - x0) / 40, (x1 - xb) / 12
    p.append(f'<line x1="{xb}" y1="52" x2="{xb}" y2="392" stroke="#fde68a" stroke-width="3"/><text x="{xb}" y="412" fill="#fde68a" font-size="15.5" font-weight="700" text-anchor="middle">BIRTH</text>')
    for w in (10, 20, 30):
        p.append(f'<line x1="{x0 + w * pre}" y1="56" x2="{x0 + w * pre}" y2="392" stroke="#1e3a5f" stroke-width="1"/><text x="{x0 + w * pre}" y="412" fill="#94a3b8" font-size="14.5" text-anchor="middle">{w} wk</text>')
    for m in (3, 6, 9, 12):
        p.append(f'<line x1="{xb + m * post}" y1="56" x2="{xb + m * post}" y2="392" stroke="#1e3a5f" stroke-width="1"/><text x="{xb + m * post}" y="412" fill="#94a3b8" font-size="14.5" text-anchor="middle">{m} mo</text>')
    rows = (("Moro", 8.5, 3.7, "#f43f5e", "16 wk"), ("Palmar", 11, 2.5, "#fb923c", "2-3 mo"), ("Babinski", 18, 6, "#fbbf24", "6 mo"), ("Tonic neck", 18, 6, "#34d399", "6 mo"), ("Galant", 20, 9, "#38bdf8", "9 mo"), ("Sucking", 28, 1.2, "#a78bfa", "exit not given"), ("Rooting", 40, 9, "#f472b6", "6-12 mo"), ("Landau", None, 12, "#94a3b8", "12 mo"))
    for i, (n, a, b, c, t) in enumerate(rows):
        y = 62 + i * 41
        xa = xb + 3 * post if a is None else x0 + a * pre
        xz = xb + b * post
        p.append(f'<text x="176" y="{y + 19}" fill="#e2e8f0" font-size="16" text-anchor="end">{n}</text><rect x="{xa:.0f}" y="{y}" width="{xz - xa:.0f}" height="26" rx="6" fill="{c}" opacity="0.88"/>')
        p.append(f'<text x="{xz - 8 if n == "Landau" else xz + 8:.0f}" y="{y + 19}" fill="{"#0b1329" if n == "Landau" else "#e2e8f0"}" font-size="14.5" text-anchor="{"end" if n == "Landau" else "start"}">{t}</text>')
    p.append(_lines(410, 438, ["Tonic labyrinthine: in utero to 4 months. Text of the chapter gives Moro up to 6 months (p88)."], 15, 18, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch10_shapes():
    p = [_SVG_OPEN.format(w=820, h=390), _TITLE.format(x=410, t="SHAPES A CHILD CAN COPY OR DRAW (TPD p100-102)")]
    shp = ('<circle cx="{m}" cy="150" r="44" {s}/>', '<rect x="{a}" y="108" width="84" height="84" {s}/>', '<path d="M{m} 102 L{b} 194 H{c} Z" {s}/>', '<path d="M{m} 96 L{b} 150 L{m} 204 L{c} 150 Z" {s}/>')
    info = (("3 YEARS", "Circle", ["75% intelligible", "200+ words", "Independent eating"]), ("4 YEARS", "Square", ["100% intelligible", "300 to 1,000 words", "Brushes alone"]), ("5 YEARS", "Triangle", ["Skips", "2,000 words", "Dresses alone"]), ("6 YEARS", "Diamond", ["Reads", "10,000 words", "Ties shoes"]))
    for i, (t, n, r) in enumerate(info):
        x, c = 20 + i * 198, ("#38bdf8", "#34d399", "#fbbf24", "#f43f5e")[i]
        m = x + 93
        p.append(_panel(x, 50, 186, 278, t, c))
        p.append(shp[i].format(m=m, a=m - 42, b=m + 50, c=m - 50, s=f'fill="none" stroke="{c}" stroke-width="5" stroke-linejoin="round"'))
        p.append(f'<text x="{m}" y="236" fill="#ffffff" font-size="18" font-weight="700" text-anchor="middle">{n}</text>' + _lines(m, 262, r, 15.5, 22, "#e2e8f0", "middle"))
    p.append(_lines(410, 360, ["Cube tower: 2 at 12 months, 4 at 18 months, 8 at 30 months, 9 to 10 at 33 months"], 16, 18, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch10_velocity():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="HEIGHT VELOCITY AT PUBERTY (after TOP p71-72)")]
    X = lambda a: 80 + (a - 6) * 58
    p.append('<path d="M80 60 V350 H780" fill="none" stroke="#94a3b8" stroke-width="2.5"/>')
    for a in range(6, 19, 2):
        p.append(f'<text x="{X(a)}" y="372" fill="#94a3b8" font-size="15" text-anchor="middle">{a}</text>')
    p.append(f'<rect x="{X(10)}" y="60" width="{X(12) - X(10)}" height="290" fill="#f472b6" opacity="0.13"/><rect x="{X(13)}" y="60" width="{X(14) - X(13)}" height="290" fill="#38bdf8" opacity="0.16"/>')
    p.append(f'<path d="M{X(6)} 262 C{X(8)} 272 {X(9)} 262 {X(10)} 190 C{X(10.6)} 136 {X(11.4)} 136 {X(12)} 196 C{X(13)} 290 {X(14)} 340 {X(16)} 346" fill="none" stroke="#f472b6" stroke-width="4.5"/>')
    p.append(f'<path d="M{X(6)} 258 C{X(9)} 284 {X(11.4)} 290 {X(12.4)} 196 C{X(13)} 92 {X(14)} 92 {X(14.6)} 190 C{X(15.4)} 300 {X(16.4)} 340 {X(18)} 347" fill="none" stroke="#38bdf8" stroke-width="4.5"/>')
    p.append(_lines(X(8.9), 126, ["GIRLS", "10 to 12 years", "lower peak"], 16, 20, "#fbcfe8", "middle") + _lines(X(15.7), 104, ["BOYS", "13 to 14 years", "higher peak"], 16, 20, "#bae6fd", "middle"))
    p.append(_arrow(X(12.35), 318, X(12.35), 236, "#fde68a") + _lines(X(12.35), 336, ["menarche"], 15, 18, "#fde68a", "middle"))
    p.append(_lines(430, 396, ["Age in years"], 15, 18, "#94a3b8", "middle") + _lines(410, 420, ["Maximum growth in a girl comes the year before menarche. Curve shapes are schematic."], 15, 18, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch11_enlow_v():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="ENLOW'S EXPANDING V, AND DRIFT VERSUS DISPLACEMENT")]
    p.append(_panel(20, 48, 440, 366, "V PRINCIPLE (TPD p108)"))
    p.append('<path d="M112 196 L240 372 L368 196" fill="none" stroke="#475569" stroke-width="20" stroke-linejoin="round" stroke-dasharray="9,6"/>')
    p.append('<path d="M92 128 L240 322 L388 128" fill="none" stroke="#fde68a" stroke-width="22" stroke-linejoin="round"/>')
    for x, y in ((136, 156), (168, 198), (200, 240), (344, 156), (312, 198), (280, 240)):
        p.append(f'<text x="{x + (12 if x < 240 else -12)}" y="{y}" fill="#34d399" font-size="28" font-weight="700" text-anchor="middle">+</text>')
    for x, y in ((104, 196), (138, 240), (172, 284), (376, 196), (342, 240), (308, 284)):
        p.append(f'<rect x="{x - 9 + (-8 if x < 240 else 8)}" y="{y - 3}" width="18" height="5" fill="#f87171"/>')
    p.append(_arrow(240, 226, 240, 108, "#7dd3fc") + _lines(240, 96, ["moves toward the wide end"], 15, 18, "#bae6fd", "middle"))
    p.append(_lines(34, 372, ["+ deposition,", "inner side"], 15, 19, "#6ee7b7") + _lines(446, 372, ["- resorption,", "outer side"], 15, 19, "#fca5a5", "end"))
    p.append(_panel(474, 48, 326, 176, "DRIFT (TOP p75)", "#34d399"))
    p.append('<path d="M500 128 Q637 104 774 128 L774 150 Q637 126 500 150 Z" fill="#fde68a"/><path d="M500 128 Q637 104 774 128" fill="none" stroke="#f87171" stroke-width="4" stroke-dasharray="6,5"/><path d="M500 152 Q637 128 774 152" fill="none" stroke="#34d399" stroke-width="6"/>')
    p.append(_lines(637, 98, ["nasal side: resorption"], 15, 18, "#fca5a5", "middle") + _lines(637, 172, ["oral side: deposition"], 15, 18, "#6ee7b7", "middle") + _lines(637, 206, ["The palate migrates downward"], 15, 18, "#e2e8f0", "middle"))
    p.append(_panel(474, 236, 326, 178, "DISPLACEMENT (TOP p75)", "#38bdf8"))
    p.append('<rect x="512" y="284" width="84" height="44" rx="8" fill="#fde68a" opacity="0.35"/><rect x="668" y="316" width="84" height="44" rx="8" fill="#fde68a"/>' + _arrow(600, 308, 662, 334, "#38bdf8"))
    p.append(_lines(637, 394, ["The whole bone is carried along"], 15, 18, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch11_septum():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="THREE VIEWS OF MIDFACE GROWTH (TPD p105-106)")]
    p.append('<path d="M62 176 Q70 74 210 66 Q356 62 384 176 Q390 226 352 250 L318 262 L300 226 L214 206 L118 206 Q84 206 62 176 Z" fill="#e8dcc0" stroke="#a8936a" stroke-width="2.5"/>')
    p.append('<path d="M118 206 L300 226" stroke="#7c6a45" stroke-width="3"/><circle cx="168" cy="226" r="22" fill="#0b1329" stroke="#a8936a" stroke-width="3"/>')
    p.append('<path d="M110 214 L126 216 L138 246 L196 256 L262 232 L270 262 L254 318 L128 318 L108 292 Z" fill="#fde68a" stroke="#a8936a" stroke-width="2.5"/>')
    p.append('<path d="M118 214 L240 226 L222 286 L112 286 L96 262 Z" fill="#38bdf8" opacity="0.62" stroke="#7dd3fc" stroke-width="2"/>')
    for i in range(6):
        p.append(f'<rect x="{128 + i * 20}" y="318" width="17" height="21" rx="4" fill="#f8fafc" stroke="#94a3b8"/>')
    p.append('<path d="M272 236 L286 262 M266 256 L280 284" stroke="#f43f5e" stroke-width="5"/>')
    p.append(_arrow(116, 284, 58, 374, "#7dd3fc") + _lines(40, 394, ["downward and forward"], 15.5, 18, "#bae6fd"))
    p.append(_lines(126, 274, ["nasal septum"], 15, 18, "#ffffff", "start") + f'<line x1="288" y1="264" x2="330" y2="318" stroke="#fda4af" stroke-width="2"/>' + _lines(300, 338, ["suture: bone", "fills behind"], 15, 19, "#fda4af"))
    for i, (t, c, r) in enumerate((("GENETIC: Brodie 1941", "#a78bfa", ["Genes control all growth", "Against: similar karyotypes, different species"]), ("CARTILAGE: Scott 1953", "#38bdf8", ["Septum pushes the midface", "Against: condyle does not grow in culture"]), ("SUTURE: Sicher 1955", "#f43f5e", ["Sutural tissue pushes bones apart", "Against: transplant does not grow; cleft palate"]))):
        p.append(_box(430, 58 + i * 120, 372, 106, c, [(t, c, True), (r[0], "#e2e8f0", False), (r[1], "#fde68a", False)], 16))
    p.append(_lines(616, 428, ["Sutures are growth sites, not determinants."], 15.5, 18, "#6ee7b7", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch11_matrix_tree():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="FUNCTIONAL CRANIAL COMPONENT, MOSS 1962 (TPD p106-107)")]
    ln = lambda d: f'<path d="{d}" fill="none" stroke="#64748b" stroke-width="2.5"/>'
    p.append(ln("M410 100 V122 M248 142 V122 H686 V142 M248 184 V206 M116 226 V206 H396 V226 M396 294 V316 M290 336 V316 H476 V336 M686 184 V206 M606 226 V206 H742 V226"))
    p.append(_box(260, 54, 300, 46, "#fda4af", [("Functional cranial component", "#ffffff", True)], 17))
    p.append(_box(128, 142, 240, 42, "#38bdf8", [("Functional matrix", "#7dd3fc", True)], 17) + _box(590, 142, 192, 42, "#fbbf24", [("Skeletal unit", "#fde68a", True)], 17))
    p.append(_box(20, 226, 200, 104, "#34d399", [("Periosteal matrix", "#6ee7b7", True), ("direct, active", "#e2e8f0", False), ("TRANSFORMATION", "#ffffff", True)], 16))
    p.append(_box(296, 226, 200, 68, "#38bdf8", [("Capsular matrix", "#7dd3fc", True), ("indirect, passive", "#e2e8f0", False)], 16))
    p.append(_box(530, 226, 134, 78, "#fbbf24", [("Micro", "#fde68a", True), ("mandible", "#e2e8f0", False)], 16) + _box(674, 226, 134, 78, "#fbbf24", [("Macro", "#fde68a", True), ("maxilla", "#e2e8f0", False)], 16))
    p.append(_box(200, 336, 178, 72, "#38bdf8", [("Neurocranial", "#7dd3fc", True), ("skin to dura mater", "#e2e8f0", False)], 15.5) + _box(388, 336, 178, 72, "#38bdf8", [("Orofacial", "#7dd3fc", True), ("oronasopharynx", "#e2e8f0", False)], 15.5))
    p.append(_lines(584, 366, ["TRANSLATION: bone moves", "with the expanding capsule"], 15.5, 21, "#bae6fd"))
    p.append(_lines(410, 438, ["Bone, cartilage and tendon respond; soft tissue and functioning spaces lead."], 15.5, 18, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch11_limborgh():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="VAN LIMBORGH'S FIVE FACTORS, 1970 (TPD p107)")]
    p.append(_box(20, 128, 134, 60, "#a78bfa", [("GENOME", "#ddd6fe", True)], 17) + _box(20, 318, 134, 60, "#fb923c", [("ENVIRONMENT", "#fed7aa", True)], 16))
    rows = (("Intrinsic genetic", "the bone's own genes", "#a78bfa"), ("Local epigenetic", "brain, eyes", "#a78bfa"), ("General epigenetic", "growth and sex hormones", "#a78bfa"), ("Local environmental", "habits, muscle forces", "#fb923c"), ("General environmental", "nutrition, oxygen", "#fb923c"))
    for i, (a, b, c) in enumerate(rows):
        y = 54 + i * 73
        p.append(_box(228, y, 262, 60, c, [(a, "#ffffff", True), (b, "#e2e8f0", False)], 16))
        p.append(_arrow(154, 158 if i < 3 else 348, 226, y + 30, c) + _arrow(490, y + 30, 566, 176 + i * 16, c))
    p.append('<path d="M574 196 Q574 82 686 80 Q800 82 800 186 Q800 236 764 252 L758 280 L700 288 L686 262 L636 262 Q574 246 574 196 Z" fill="#e8dcc0" stroke="#a8936a" stroke-width="2.5" transform="translate(1374 0) scale(-1 1)"/>')
    p.append('<circle cx="628" cy="222" r="19" fill="#0b1329" stroke="#a8936a" stroke-width="3"/><path d="M618 296 L690 292 L736 262 L750 282 L716 322 L628 336 L612 318 Z" fill="#e8dcc0" stroke="#a8936a" stroke-width="2.5"/>')
    p.append(_lines(690, 150, ["growing", "skull"], 16, 20, "#4c0519", "middle") + _lines(686, 372, ["Cartilage: intrinsic genes", "Sutures, periosteum: environment"], 15, 21, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch12_timeline():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="PRENATAL TIME LINE, 40 WEEKS (TPD p110-117; TOP p44-51)")]
    X = lambda w: 30 + w * 19
    for a, b, t, c in ((0, 1, "", "#a78bfa"), (1, 8, "EMBRYO", "#f43f5e"), (8, 40, "FETUS", "#38bdf8")):
        p.append(f'<rect x="{X(a)}" y="196" width="{X(b) - X(a) - 2}" height="38" rx="4" fill="{c}"/>' + (f'<text x="{(X(a) + X(b)) / 2}" y="221" fill="#0b1329" font-size="16" font-weight="700" text-anchor="middle">{t}</text>' if t else ""))
    p.append(_lines(30, 184, ["OVUM"], 15, 18, "#ddd6fe"))
    for w in (1, 4, 8, 12, 24, 40):
        p.append(f'<text x="{X(w)}" y="254" fill="#94a3b8" font-size="14.5" text-anchor="middle">{w}</text>')
    for w, y, r in ((4, 74, ["4 wk: dental lamina"]), (6, 104, ["6 wk: primary tooth buds, primary palate"]), (8.5, 134, ["8.5 wk: palatal shelves meet"]), (14, 164, ["13 to 15 wk: primary incisors calcify"])):
        p.append(f'<line x1="{X(w)}" y1="{y - 5}" x2="{X(w)}" y2="196" stroke="#fde68a" stroke-width="2"/><circle cx="{X(w)}" cy="{y - 5}" r="4.5" fill="#fde68a"/>' + _lines(X(w) + 12, y, r, 16, 18, "#e2e8f0"))
    p.append(f'<line x1="{X(28)}" y1="150" x2="{X(28)}" y2="196" stroke="#6ee7b7" stroke-width="2"/>' + _lines(X(28), 142, ["28 wk: viable"], 16, 18, "#6ee7b7", "middle"))
    for a, b, t, r, c in ((0, 12, "FIRST TRIMESTER", ["Insults cause", "malformation"], "#f43f5e"), (12, 24, "SECOND", ["Relatively safe for", "dental treatment"], "#34d399"), (24, 40, "THIRD", ["Risk of hypoxia at the end:", "utmost care"], "#fbbf24")):
        p.append(_box(X(a), 276, X(b) - X(a) - 6, 100, c, [(t, "#ffffff", True), (r[0], "#e2e8f0", False), (r[1], "#e2e8f0", False)], 16))
    p.append(_lines(410, 412, ["7th week: facial blood supply passes from internal to external carotid, the critical period."], 15.5, 18, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch12_face():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="FACIAL PROCESSES AND THE PALATAL SHELVES (TPD p113-117)")]
    p.append('<path d="M110 120 Q130 62 220 62 Q310 62 330 120 L330 250 Q330 390 220 396 Q110 390 110 250 Z" fill="#f5cfae" stroke="#b4805a" stroke-width="2.5"/>')
    p.append('<path d="M150 74 Q220 50 290 74 L272 190 Q220 214 168 190 Z" fill="#fde68a" stroke="#b4805a" stroke-width="1.8"/>')
    for s in (1, -1):
        m = lambda x: 220 + s * x
        p.append(f'<ellipse cx="{m(48)}" cy="204" rx="21" ry="30" fill="#7dd3fc" stroke="#0369a1" stroke-width="2"/><ellipse cx="{m(26)}" cy="214" rx="16" ry="28" fill="#34d399" stroke="#047857" stroke-width="2"/><ellipse cx="{m(38)}" cy="212" rx="8" ry="15" fill="#4c0519"/>')
        p.append(f'<path d="M{m(110)} 214 Q{m(76)} 218 {m(44)} 246 Q{m(38)} 262 {m(60)} 268 L{m(110)} 280 Z" fill="#fb7185" stroke="#9f1239" stroke-width="2"/><circle cx="{m(98)}" cy="176" r="12" fill="#0b1329" stroke="#e2e8f0" stroke-width="2"/>')
        p.append(f'<path d="M220 292 Q{m(70)} 288 {m(108)} 286 Q{m(100)} 352 220 358 Z" fill="#c4b5fd" stroke="#6d28d9" stroke-width="2"/>')
    p.append('<path d="M150 276 Q220 254 290 276 Q220 300 150 276 Z" fill="#4c0519"/>')
    for x, y, x2, y2, t, c, a in ((18, 92, 158, 106, "Frontonasal", "#fde68a", "start"), (424, 150, 282, 192, "Lateral nasal", "#7dd3fc", "end"), (426, 206, 252, 222, "Medial nasal", "#6ee7b7", "end"), (18, 238, 128, 244, "Maxillary", "#fda4af", "start"), (18, 340, 150, 322, "Mandibular", "#ddd6fe", "start"), (426, 304, 262, 278, "Stomatodeum", "#e2e8f0", "end")):
        w = len(t) * 9.2
        p.append(f'<line x1="{x + w if a == "start" else x - w}" y1="{y - 5}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="1.8"/>' + _lines(x, y, [t], 15.5, 18, c, a))
    p.append(_lines(220, 432, ["Upper lip: maxillary at the sides, frontonasal in the middle"], 15, 18, "#fde68a", "middle"))
    for i, (t, sub) in enumerate((("7 WEEKS: shelves hang down", "tongue lies between them"), ("8.5 WEEKS: shelves fused", "tongue has moved down"))):
        y = 48 + i * 202
        p.append(_panel(452, y, 348, 192, t, ("#fbbf24", "#34d399")[i]))
        p.append(f'<rect x="506" y="{y + 40}" width="240" height="112" rx="26" fill="#4c0519" stroke="#b4805a" stroke-width="7"/><rect x="621" y="{y + 42}" width="10" height="{34 if i == 0 else 44}" fill="#fde68a"/>')
        if i == 0:
            p.append(f'<ellipse cx="626" cy="{y + 118}" rx="42" ry="36" fill="#fb7185"/>')
            for s in (1, -1):
                p.append(f'<path d="M{626 + s * 116} {y + 68} Q{626 + s * 72} {y + 74} {626 + s * 62} {y + 136} Q{626 + s * 84} {y + 140} {626 + s * 116} {y + 100} Z" fill="#f5cfae" stroke="#b4805a" stroke-width="2"/>')
        else:
            p.append(f'<rect x="510" y="{y + 84}" width="232" height="17" fill="#f5cfae" stroke="#b4805a" stroke-width="2"/><line x1="626" y1="{y + 84}" x2="626" y2="{y + 101}" stroke="#9f1239" stroke-width="2.5"/><ellipse cx="626" cy="{y + 130}" rx="72" ry="18" fill="#fb7185"/>')
        p.append(_lines(626, y + 178, [sub], 15.5, 18, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch12_maxilla():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="POSTNATAL GROWTH OF THE MAXILLA (TPD p118; TOP p76-79)")]
    p.append('<path d="M96 262 L120 170 L150 84 L188 76 L196 134 Q246 170 312 146 L372 140 L394 170 L352 192 Q384 220 382 288 L366 316 L130 316 L98 296 Z" fill="#e8dcc0" stroke="#a8936a" stroke-width="3"/>')
    p.append('<path d="M196 134 Q246 170 312 146 Q300 96 246 92 Q206 96 196 134 Z" fill="#0b1329" stroke="#a8936a" stroke-width="2"/><path d="M118 252 Q240 236 366 252" fill="none" stroke="#a8936a" stroke-width="2.5" stroke-dasharray="7,5"/>')
    for i in range(8):
        p.append(f'<path d="M{124 + i * 30} 314 h25 l-4 32 q-8 7 -17 0 Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>')
    pl = lambda x, y: f'<path d="M{x - 8} {y} h16 M{x} {y - 8} v16" stroke="#15803d" stroke-width="4.5"/>'
    mi = lambda x, y: f'<path d="M{x - 8} {y} h16" stroke="#dc2626" stroke-width="4.5"/>'
    p.append("".join(pl(366, y) for y in (232, 258, 284)) + "".join(pl(x, 268) for x in (170, 220, 270, 320)) + "".join(pl(x, 302) for x in (150, 200, 250, 300, 344)) + "".join(mi(x, 230) for x in (170, 220, 270, 320)) + "".join(mi(x, y) for x, y in ((126, 200), (116, 238), (110, 276))) + "".join(pl(x, 168) for x in (228, 260, 290)))
    p.append(_arrow(100, 330, 30, 398, "#7dd3fc") + _lines(24, 420, ["displaced downward and forward"], 15.5, 18, "#bae6fd"))
    p.append(_arrow(396, 262, 436, 262, "#6ee7b7") + _lines(300, 382, ["+ deposition"], 16, 18, "#6ee7b7") + _lines(300, 404, ["- resorption"], 16, 18, "#fca5a5"))
    for i, (t, a, b, c) in enumerate((("TUBEROSITY", "Bone added behind: 3rd molar room,", "primary displacement forward", "#34d399"), ("CRANIAL BASE", "Pushes the complex: secondary", "displacement downward, forward", "#38bdf8"), ("SUTURES", "Median suture gives most of the width;", "frontal and zygomatic give height", "#fbbf24"), ("PALATE", "Nasal side resorbs, oral side gains:", "the palate moves down", "#f43f5e"))):
        p.append(_box(448, 52 + i * 94, 356, 84, c, [(t, "#ffffff", True), (a, "#e2e8f0", False), (b, "#e2e8f0", False)], 16))
    return "".join(p) + '</svg>'


def _svg_ch12_mandible():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="POSTNATAL GROWTH OF THE MANDIBLE (TPD p118-120; TOP p60, p80)")]
    p.append('<path d="M60 246 Q48 300 74 336 Q180 368 330 350 Q408 340 424 300 L452 112 Q456 78 426 74 Q396 76 398 106 L384 138 Q362 152 344 130 L334 82 Q318 72 312 96 L300 232 Q180 252 60 246 Z" fill="#e8dcc0" stroke="#a8936a" stroke-width="3"/>')
    for i in range(8):
        p.append(f'<path d="M{70 + i * 28} {248 - i * .8:.0f} q-1 -28 5 -31 h13 q6 3 5 31 Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>')
    pl = lambda x, y: f'<path d="M{x - 8} {y} h16 M{x} {y - 8} v16" stroke="#15803d" stroke-width="4.5"/>'
    mi = lambda x, y: f'<path d="M{x - 8} {y} h16" stroke="#dc2626" stroke-width="4.5"/>'
    p.append("".join(pl(x, y) for x, y in ((436, 134), (430, 172), (424, 210), (418, 248), (410, 286), (426, 92), (364, 156), (120, 334), (180, 344), (240, 346), (300, 340), (110, 262), (160, 264), (210, 262), (260, 256))) + "".join(mi(x, y) for x, y in ((322, 122), (319, 156), (315, 190), (312, 222), (72, 276), (72, 296))))
    p.append('<circle cx="366" cy="222" r="8" fill="#4c0519"/><circle cx="150" cy="304" r="7" fill="#4c0519"/>' + _lines(360, 246, ["foramen"], 14.5, 18, "#4c0519", "middle") + _lines(164, 310, ["mental foramen"], 14.5, 18, "#4c0519"))
    p.append(_arrow(456, 172, 486, 172, "#6ee7b7") + _arrow(70, 354, 24, 396, "#7dd3fc") + _lines(20, 418, ["displaced downward and forward"], 15.5, 18, "#bae6fd"))
    p.append(_lines(300, 396, ["+ deposition"], 16, 18, "#6ee7b7") + _lines(300, 418, ["- resorption"], 16, 18, "#fca5a5") + _lines(256, 66, ["ramus moves back"], 15, 18, "#e2e8f0", "middle"))
    p.append(_panel(500, 48, 304, 196, "ANGLE (TOP p80)", "#fbbf24"))
    p.append('<path d="M526 190 L622 190 L668 124" fill="none" stroke="#fda4af" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><path d="M686 190 L764 190 L778 106" fill="none" stroke="#7dd3fc" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(_lines(590, 170, ["135"], 18, 18, "#ffffff", "middle") + _lines(734, 170, ["100"], 18, 18, "#ffffff", "middle") + _lines(590, 222, ["newborn"], 16, 18, "#fecdd3", "middle") + _lines(734, 222, ["adult"], 16, 18, "#bae6fd", "middle"))
    p.append(_panel(500, 256, 304, 176, "MANDIBULAR FORAMEN AND OCCLUSAL PLANE", "#38bdf8"))
    p.append('<line x1="516" y1="350" x2="788" y2="350" stroke="#fde68a" stroke-width="3" stroke-dasharray="9,6"/>')
    for x, y, a in ((560, 372, "very young"), (652, 350, "primary teeth"), (748, 322, "adult")):
        p.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#f43f5e" stroke="#ffffff" stroke-width="2"/>' + _lines(x, 410, [a], 15, 18, "#e2e8f0", "middle"))
    p.append(_lines(736, 308, ["7 mm above"], 15, 18, "#ffffff", "middle") + _lines(520, 342, ["occlusal plane"], 14.5, 18, "#fde68a"))
    return "".join(p) + '</svg>'


def _svg_ch12_fontanelles():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="FONTANELLES OF THE NEWBORN SKULL AND THEIR CLOSURE (TOP p57-59)")]
    p.append(_panel(20, 48, 383, 332, "FROM ABOVE") + _panel(417, 48, 383, 332, "FROM THE SIDE", "#38bdf8"))
    p.append('<path d="M212 88 Q286 90 298 190 Q312 292 270 332 Q212 362 154 332 Q112 292 126 190 Q138 90 212 88 Z" fill="#e8dcc0" stroke="#a8936a" stroke-width="3"/>')
    p.append('<path d="M212 90 V142 M212 190 V292 M124 194 Q168 164 184 166 M240 166 Q256 164 300 194 M212 306 Q176 318 146 326 M212 306 Q248 318 278 326" fill="none" stroke="#7c5a3a" stroke-width="3.5"/>')
    p.append('<path d="M212 130 L246 166 L212 206 L178 166 Z" fill="#f43f5e" stroke="#ffffff" stroke-width="2"/><path d="M212 286 L228 312 H196 Z" fill="#fbbf24" stroke="#ffffff" stroke-width="2"/>')
    p.append(_lines(34, 112, ["ANTERIOR", "18 to 24 mo"], 15.5, 19, "#fda4af") + '<line x1="126" y1="130" x2="184" y2="158" stroke="#fda4af" stroke-width="2"/>')
    p.append(_lines(34, 352, ["POSTERIOR", "2 months"], 15.5, 19, "#fde68a") + '<line x1="134" y1="342" x2="196" y2="310" stroke="#fde68a" stroke-width="2"/>')
    p.append(_lines(392, 104, ["metopic"], 15, 18, "#e2e8f0", "end") + '<line x1="334" y1="100" x2="216" y2="106" stroke="#e2e8f0" stroke-width="1.5"/>' + _lines(392, 172, ["coronal"], 15, 18, "#e2e8f0", "end") + '<line x1="338" y1="168" x2="272" y2="172" stroke="#e2e8f0" stroke-width="1.5"/>' + _lines(392, 246, ["sagittal"], 15, 18, "#e2e8f0", "end") + '<line x1="334" y1="242" x2="216" y2="242" stroke="#e2e8f0" stroke-width="1.5"/>' + _lines(392, 356, ["lambdoid"], 15, 18, "#e2e8f0", "end") + '<line x1="326" y1="350" x2="256" y2="322" stroke="#e2e8f0" stroke-width="1.5"/>')
    p.append('<path d="M478 206 Q484 98 604 92 Q748 92 752 206 Q750 262 700 276 L648 280 L560 276 L540 322 L492 318 L484 282 L470 262 Z" fill="#e8dcc0" stroke="#a8936a" stroke-width="3"/><path d="M500 326 L552 330 L604 286 L614 298 L566 346 L504 346 Z" fill="#e8dcc0" stroke="#a8936a" stroke-width="2.5"/><circle cx="510" cy="240" r="21" fill="#0b1329" stroke="#a8936a" stroke-width="3"/>')
    p.append('<path d="M572 94 Q556 150 566 206 M714 128 Q684 182 682 238 M574 216 Q628 176 676 240" fill="none" stroke="#7c5a3a" stroke-width="3.5"/><circle cx="566" cy="218" r="14" fill="#34d399" stroke="#ffffff" stroke-width="2"/><circle cx="684" cy="248" r="14" fill="#38bdf8" stroke="#ffffff" stroke-width="2"/>')
    p.append(_lines(618, 316, ["SPHENOID: 3 months"], 15.5, 19, "#6ee7b7") + '<path d="M640 302 L574 232" stroke="#6ee7b7" stroke-width="2"/>' + _lines(618, 346, ["MASTOID: 12 months"], 15.5, 19, "#7dd3fc") + '<path d="M776 336 Q802 290 700 252" fill="none" stroke="#7dd3fc" stroke-width="2"/>')
    p.append(_lines(410, 408, ["Depressed fontanelle: dehydration. Raised fontanelle: increased intracranial pressure."], 16, 20, "#fde68a", "middle") + _lines(410, 434, ["Neonate 45 skull bones, adult 22. Calvaria to face 8:1 at birth."], 15.5, 20, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch12_swallow():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="INFANTILE AND MATURE SWALLOW (TOP p65)")]
    for i, (t, c, n) in enumerate((("INFANTILE SWALLOW", "#f43f5e", ["Jaws apart, tongue thrust forward", "Lips and cheeks work: orbicularis oris, buccinator", "Until the primary molars erupt"]), ("MATURE SWALLOW", "#34d399", ["Teeth together, no tongue thrust", "Muscles of mastication work", "From 18 months"]))):
        x = 20 + i * 397
        p.append(_panel(x, 48, 383, 366, t, c))
        p.append(f'<path d="M{x + 74} 96 Q{x + 44} 150 {x + 50} 172 Q{x + 28} 190 {x + 54} 206 Q{x + 34} 226 {x + 62} 244 Q{x + 52} 280 {x + 96} 300 L{x + 340} 300 L{x + 340} 96 Z" fill="#f5cfae" stroke="#b4805a" stroke-width="2.5"/>')
        p.append(f'<path d="M{x + 68} 178 Q{x + 180} 120 {x + 300} 176 L{x + 316} 250 L{x + 70} 250 Z" fill="#4c0519"/>')
        if i == 0:
            p.append(f'<path d="M{x + 78} 178 h130 v13 h-130 Z M{x + 82} 238 h126 v13 h-126 Z" fill="#fda4af"/><path d="M{x + 60} 214 Q{x + 64} 196 {x + 130} 198 Q{x + 250} 184 {x + 306} 214 L{x + 312} 250 L{x + 210} 238 L{x + 84} 234 Q{x + 62} 230 {x + 60} 214 Z" fill="#fb7185" stroke="#9f1239" stroke-width="2"/>')
            p.append(_arrow(x + 170, 216, x + 84, 216, "#ffffff"))
        else:
            p.append(f'<path d="M{x + 98} 214 Q{x + 104} 174 {x + 180} 162 Q{x + 262} 158 {x + 304} 204 L{x + 312} 250 L{x + 110} 246 Z" fill="#fb7185" stroke="#9f1239" stroke-width="2"/>')
            for k in range(6):
                p.append(f'<rect x="{x + 74 + k * 24}" y="184" width="21" height="27" rx="5" fill="#f8fafc" stroke="#64748b"/><rect x="{x + 77 + k * 24}" y="211" width="21" height="27" rx="5" fill="#e2e8f0" stroke="#64748b"/>')
            p.append(_lines(x + 262, 200, ["tongue"], 15, 18, "#ffffff", "middle"))
        p.append(_lines(x + 191, 336, n, 15, 25, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _smooth(pts, col, dash=""):
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        m = (x0 + x1) / 2
        d += f" C{m:.1f} {y0:.1f} {m:.1f} {y1:.1f} {x1:.1f} {y1:.1f}"
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4" stroke-dasharray="{dash}"/>'


def _svg_ch13_factors():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="FACTORS AFFECTING GROWTH AND THE HORMONE GROUPS (TPD p121-123)")]
    p.append(_panel(20, 48, 270, 232, "INHERITED AND BEFORE BIRTH", "#a78bfa") + _panel(530, 48, 270, 232, "AFTER BIRTH", "#fbbf24"))
    p.append(_lines(38, 98, ["Genes: size and rate of onset", "Birth size: 18% fetal genome,", "20% maternal genome", "Size and placenta of the mother", "Race", "Family size and birth order", "Adult physique"], 15.5, 26, "#e2e8f0"))
    p.append(_lines(548, 98, ["Nutrition: catch-up growth", "Muscles: broad or poor arches", "Illness, stress", "Socioeconomic status", "Climate and season", "Pressure on the skull", "Exercise: no effect on height"], 15.5, 26, "#e2e8f0"))
    p.append(_baby_head(410, 108, 34))
    p.append('<path d="M382 146 Q410 136 438 146 L444 218 H376 Z" fill="#38bdf8"/><path d="M384 152 L352 198 M436 152 L468 198" stroke="#f5cfae" stroke-width="13" stroke-linecap="round"/><path d="M396 218 V266 M424 218 V266" stroke="#f5cfae" stroke-width="15" stroke-linecap="round"/>')
    p.append(_arrow(294, 246, 366, 246, "#a78bfa") + _arrow(526, 246, 454, 246, "#fbbf24"))
    for i, (t, a, b, c) in enumerate((("GROUP I", "Skeletal growth", "GH, insulin, thyrotropic", "#34d399"), ("GROUP II", "Ossification", "Parathormone", "#38bdf8"), ("GROUP III", "Pubertal spurt", "Sex hormones", "#f43f5e"), ("GROUP IV", "Milk synthesis", "Prolactin", "#fbbf24"))):
        p.append(_box(20 + i * 197, 300, 189, 92, c, [(t, "#ffffff", True), (a, "#e2e8f0", False), (b, "#e2e8f0", False)], 15.5))
    p.append(_lines(410, 426, ["Growth hormone acts through somatomedin, which grows cartilage (TOP p76)."], 16, 18, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch13_scammon():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="SCAMMON'S CURVES OF GROWTH, SCHEMATIC (TPD p124-125; TOP p73)")]
    X = lambda a: 80 + a * 25
    Y = lambda v: 400 - v * 1.65
    for v in (0, 50, 100, 150, 200):
        p.append(f'<line x1="80" y1="{Y(v)}" x2="580" y2="{Y(v)}" stroke="#334155" stroke-width="{2 if v in (0, 100) else 1}"/><text x="72" y="{Y(v) + 5}" fill="#94a3b8" font-size="14.5" text-anchor="end">{v}</text>')
    for a in (0, 5, 10, 15, 20):
        p.append(f'<text x="{X(a)}" y="420" fill="#94a3b8" font-size="14.5" text-anchor="middle">{a}</text>')
    p.append(_lines(330, 444, ["Age in years (y axis: percent of adult size)"], 15, 18, "#cbd5e1", "middle"))
    for pts, c in ((((0, 5), (5, 120), (11, 195), (18, 105), (20, 100)), "#34d399"), (((0, 25), (3, 78), (7, 96), (20, 100)), "#38bdf8"), (((0, 6), (3, 30), (9.5, 47), (15, 82), (20, 100)), "#fbbf24"), (((0, 2), (11, 9), (15, 60), (20, 100)), "#f43f5e")):
        p.append(_smooth([(X(a), Y(v)) for a, v in pts], c))
    p.append(_lines(X(11), Y(195) - 8, ["LYMPHOID"], 15, 18, "#6ee7b7", "middle") + _lines(X(9), Y(100) - 6, ["NEURAL"], 15, 18, "#7dd3fc", "middle") + _lines(X(7), Y(50) - 8, ["GENERAL"], 15, 18, "#fde68a", "middle") + _lines(X(8), Y(12) - 4, ["GENITAL"], 15, 18, "#fda4af", "middle"))
    for i, (t, a, b, c) in enumerate((("LYMPHOID", "Almost 200%, then", "involutes by 18 years", "#34d399"), ("NEURAL", "Adult size by", "6 to 7 years", "#38bdf8"), ("GENERAL", "S shaped, ends at", "18 to 20 years", "#fbbf24"), ("GENITAL", "Waits for puberty", "", "#f43f5e"))):
        p.append(_box(602, 52 + i * 92, 200, 82, c, [(t, "#ffffff", True), (a, "#e2e8f0", False)] + ([(b, "#e2e8f0", False)] if b else []), 16))
    return "".join(p) + '</svg>'


def _svg_ch13_spurts():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="GROWTH VELOCITY AND TWEED'S TRENDS (TPD p125-127; TOP p74)")]
    X = lambda a: 62 + a * 21
    Y = lambda v: 392 - v * 16
    for v in (5, 10, 15, 20):
        p.append(f'<line x1="62" y1="{Y(v)}" x2="482" y2="{Y(v)}" stroke="#334155"/><text x="54" y="{Y(v) + 5}" fill="#94a3b8" font-size="14.5" text-anchor="end">{v}</text>')
    p.append('<path d="M62 58 V392 H486" fill="none" stroke="#94a3b8" stroke-width="2"/>' + _lines(72, 70, ["cm per year"], 15, 18, "#cbd5e1"))
    for a in (2, 7, 10, 12, 14, 20):
        p.append(f'<text x="{X(a)}" y="412" fill="#94a3b8" font-size="14.5" text-anchor="middle">{a}</text>')
    p.append(_lines(272, 436, ["Age in years; schematic, after Bjork 1975"], 15, 18, "#cbd5e1", "middle"))
    p.append(_smooth([(X(a), Y(v)) for a, v in ((.4, 19.5), (2, 10), (6, 6.2), (11.2, 4.5), (14, 8.7), (17.5, 1.2), (20, .2))], "#38bdf8") + _smooth([(X(a), Y(v)) for a, v in ((6, 6.3), (10, 4.8), (12, 6.8), (15.4, 1), (18, .2))], "#f472b6", "7,5"))
    p.append(_lines(X(14) + 4, Y(8.7) - 28, ["BOYS peak 14"], 15.5, 18, "#7dd3fc") + _lines(X(12) - 6, Y(6.8) - 46, ["GIRLS peak 12"], 15.5, 18, "#f9a8d4", "end") + f'<line x1="{X(12) - 20}" y1="{Y(6.8) - 40}" x2="{X(12)}" y2="{Y(6.8) - 8}" stroke="#f9a8d4" stroke-width="2"/>')
    p.append(_lines(178, 96, ["Adolescent spurt: boys 14 to 16, girls 11 to 13", "Mixed dentition: boys 8 to 11, girls 7 to 9", "Appliances in the spurt, surgery after it"], 15, 22, "#fde68a"))
    for i, (t, u, l, a, b, c) in enumerate((("TYPE A", 40, 40, "Jaws grow together", "ANB unchanged", "#38bdf8"), ("TYPE B", 62, 30, "Maxilla grows more", "ANB rises: poor", "#f43f5e"), ("TYPE C", 30, 62, "Mandible grows more", "ANB falls: favorable", "#34d399"))):
        y = 48 + i * 132
        p.append(_panel(506, y, 298, 124, t, c))
        p.append(f'<rect x="{606 - u}" y="{y + 44}" width="{u + 10}" height="20" rx="5" fill="#e8dcc0"/><rect x="{606 - l}" y="{y + 84}" width="{l + 10}" height="20" rx="5" fill="#e8dcc0"/>' + _arrow(606 - u - 2, y + 54, 606 - u - 26, y + 54, "#fde68a") + _arrow(606 - l - 2, y + 94, 606 - l - 26, y + 94, "#fde68a"))
        p.append(_lines(628, y + 62, [a, b], 15.5, 36, "#e2e8f0"))
    return "".join(p) + '</svg>'


def _svg_ch13_methods():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="STUDY DESIGNS AND VITAL STAINING (TOP p82-84)")]
    for i, (t, a, c) in enumerate((("LONGITUDINAL", ["Same children, many times", "Individual pattern is seen", "Slow, costly, dropouts"], "#34d399"), ("CROSS-SECTIONAL", ["Different ages, once", "Needs many subjects", "Hides the pubertal spurt"], "#f43f5e"), ("SEMI LONGITUDINAL", ["Overlapping age groups", "Followed only until the", "next group's age"], "#fbbf24"))):
        x = 20 + i * 264
        p.append(_panel(x, 48, 252, 214, t, c))
        p.append(f'<path d="M{x + 30} 88 V166 H{x + 236}" fill="none" stroke="#94a3b8" stroke-width="2"/>' + _lines(x + 234, 184, ["age"], 14.5, 18, "#94a3b8", "end"))
        seg = [[(k, 100 + r * 22) for k in range(6)] for r in range(3)] if i == 0 else [[(k, 152 - k * 10)] for k in range(6)] if i == 1 else [[(k + r * 2 - (r > 0) * 0, 146 - r * 20) for k in range(2 if r == 2 else 3)] for r in range(3)]
        for s in seg:
            q = [(x + 48 + k * 34, y) for k, y in s]
            p.append(f'<path d="M{q[0][0]} {q[0][1]} L{q[-1][0]} {q[-1][1]}" stroke="{c}" stroke-width="3"/>' + "".join(f'<circle cx="{u}" cy="{v}" r="6" fill="{c}"/>' for u, v in q))
        p.append(_lines(x + 126, 208, a, 15, 20, "#e2e8f0", "middle"))
    p.append(_panel(20, 274, 384, 154, "VITAL STAINING: BELCHIER 1736"))
    for k in range(6):
        p.append(f'<rect x="{38 + k * 22}" y="314" width="22" height="92" fill="{"#dc2626" if k % 2 else "#f1e3c6"}"/>')
    p.append('<rect x="38" y="314" width="132" height="92" fill="none" stroke="#a8936a" stroke-width="2.5"/>' + _lines(186, 330, ["Alizarin from madder", "Red band: dye was fed", "Pale band: dye stopped", "Shows site, amount, timing"], 15.5, 23, "#e2e8f0"))
    p.append(_panel(416, 274, 384, 154, "OTHER METHODS", "#38bdf8") + _lines(434, 330, ["Implants: movement versus remodelling", "Cephalometry: two-dimensional", "99mTc: areas of rapid bone growth", "Natural markers: arrested growth lines"], 15.5, 26, "#e2e8f0"))
    return "".join(p) + '</svg>'


def _svg_ch13_somatotypes():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="SHELDON'S SOMATOTYPES AND KROGMAN'S AGES (TPD p127-128; TOP p84)")]
    for i, (t, w, h, b, n, c) in enumerate((("ENDOMORPH", 46, 0, 26, ["Stocky, more fat", "Matures EARLY"], "#fbbf24"), ("MESOMORPH", 38, 14, 19, ["Athletic, muscular", "In between"], "#34d399"), ("ECTOMORPH", 21, 18, 11, ["Tall, thin, fragile", "Matures LATE"], "#38bdf8"))):
        x = 20 + i * 180
        cx = x + 85
        p.append(_panel(x, 48, 170, 384, t, c))
        y = 118 - h
        waist = w * (1.15 if i == 0 else .68 if i == 1 else .8)
        hy = y + 122 + h * .5
        p.append(f'<circle cx="{cx}" cy="{y + 2}" r="{22 if i < 2 else 19}" fill="#f5cfae"/><path d="M{cx - w} {y + 40} Q{cx} {y + 18} {cx + w} {y + 40} L{cx + waist} {hy - 20} L{cx + w * .82} {hy + 18} H{cx - w * .82} L{cx - waist} {hy - 20} Z" fill="{c}"/>')
        for s in (1, -1):
            p.append(f'<path d="M{cx + s * w} {y + 46} L{cx + s * (w + 16)} {hy}" stroke="#f5cfae" stroke-width="{b * .72:.0f}" stroke-linecap="round"/><path d="M{cx + s * w * .42} {hy + 18} V346" stroke="#f5cfae" stroke-width="{b}" stroke-linecap="round"/>')
        p.append(_lines(cx, 392, n, 15.5, 22, "#e2e8f0", "middle"))
    p.append(_panel(562, 48, 242, 384, "TYPES OF AGE (KROGMAN)", "#a78bfa"))
    p.append(_lines(580, 104, ["1. Chronologic", "2. Biologic:", "- morphologic", "- skeletal", "- dental", "- circumpubertal", "3. Behavioral", "4. Mental", "5. Self concept"], 16, 27, "#e2e8f0"))
    p.append(_lines(580, 366, ["Skeletal age matches", "development best.", "Facial age is the goal."], 15.5, 23, "#fde68a"))
    return "".join(p) + '</svg>'


def _svg_ch13_hand():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="HAND-WRIST LANDMARKS OF THE PUBERTAL SPURT (TPD p129-131)")]
    bone = lambda x, y, w, h, c="#e8dcc0": f'<rect x="{x - w / 2:.1f}" y="{y}" width="{w}" height="{h}" rx="{w * .32:.1f}" fill="{c}" stroke="#a8936a" stroke-width="1.6"/>'
    for x, top, k in ((176, 104, 1), (226, 70, 1.06), (276, 92, 1), (324, 142, .82)):
        y = top
        for n, h in enumerate((36 * k, 48 * k, 66 * k)):
            hot = x == 226 and n == 1
            p.append(bone(x, y, 19 + n * 2, h, "#f43f5e" if hot else "#e8dcc0"))
            y += h
            p.append(f'<rect x="{x - 10 - n}" y="{y + 3:.1f}" width="{20 + 2 * n}" height="6" rx="3" fill="#fde68a"/>')
            y += 13
        p.append(bone(x, y, 22, 332 - y))
    p.append('<g transform="rotate(-38 120 330)">' + bone(120, 182, 20, 38) + bone(120, 226, 23, 48) + bone(120, 280, 24, 62) + '</g><circle cx="106" cy="262" r="8" fill="#34d399" stroke="#ffffff" stroke-width="2"/>')
    for x, y, n, c in ((158, 350, "Tm", "#cbd5e1"), (196, 348, "Td", "#cbd5e1"), (238, 352, "C", "#cbd5e1"), (286, 352, "H", "#fbbf24"), (172, 390, "S", "#cbd5e1"), (218, 394, "L", "#cbd5e1"), (262, 392, "Tq", "#cbd5e1"), (302, 390, "P", "#fbbf24")):
        p.append(f'<ellipse cx="{x}" cy="{y}" rx="20" ry="17" fill="{c}" stroke="#64748b" stroke-width="1.6"/><text x="{x}" y="{y + 5}" fill="#0b1329" font-size="14.5" font-weight="700" text-anchor="middle">{n}</text>')
    p.append('<rect x="152" y="418" width="70" height="8" rx="4" fill="#38bdf8"/><path d="M152 430 H222 L210 486 H166 Z M242 432 H298 L290 486 H250 Z" fill="#e8dcc0" stroke="#a8936a" stroke-width="2"/>' + _lines(188, 464, ["RADIUS"], 14.5, 18, "#4c0519", "middle") + _lines(270, 464, ["ULNA"], 14.5, 18, "#4c0519", "middle"))
    p.append(_lines(24, 98, ["4: ULNAR", "SESAMOID"], 15, 18, "#6ee7b7") + '<line x1="64" y1="124" x2="101" y2="254" stroke="#6ee7b7" stroke-width="2"/>')
    p.append(_lines(366, 84, ["5: capping, middle", "phalanx, 3rd finger"], 15, 18, "#fda4af") + '<line x1="362" y1="88" x2="238" y2="134" stroke="#fda4af" stroke-width="2"/>')
    p.append(_lines(366, 356, ["3: hamate (H),", "pisiform (P)"], 15, 18, "#fde68a") + '<line x1="362" y1="358" x2="308" y2="354" stroke="#fde68a" stroke-width="2"/>')
    p.append(_lines(366, 424, ["9: radius fuses,", "growth ends"], 15, 18, "#7dd3fc") + '<line x1="362" y1="424" x2="226" y2="422" stroke="#7dd3fc" stroke-width="2"/>')
    p.append(_lines(20, 366, ["S scaphoid", "L lunate", "Tq triquetral", "Tm trapezium", "Td trapezoid", "C capitate"], 14.5, 19, "#cbd5e1"))
    p.append(_panel(530, 48, 274, 208, "EPIPHYSIS AND DIAPHYSIS"))
    for i, t in enumerate(("EQUAL", "CAPPED", "FUSED")):
        x = 578 + i * 88
        p.append(f'<path d="M{x - 21} {128 if i < 2 else 116} h42 l-9 40 v44 h-24 v-44 Z" transform="translate(0 {0 if i < 2 else -2})" fill="#e8dcc0" stroke="#a8936a" stroke-width="2"/>')
        if i == 0:
            p.append(f'<rect x="{x - 21}" y="110" width="42" height="11" rx="5" fill="#f43f5e"/>')
        elif i == 1:
            p.append(f'<path d="M{x - 29} 138 Q{x - 30} 106 {x} 106 Q{x + 30} 106 {x + 29} 138 L{x + 23} 138 Q{x + 22} 122 {x} 122 Q{x - 22} 122 {x - 23} 138 Z" fill="#f43f5e"/>')
        p.append(_lines(x, 240, [t], 15, 18, "#ffffff", "middle"))
    p.append(_panel(530, 268, 274, 216, "THE SPURT (BOYS / GIRLS)", "#34d399"))
    p.append(_lines(546, 324, ["Begins: stage 4, 13.0 / 10.6", "Peak: stage 5, 14.0 / 11.0", "Ends: stage 6, 15.0 / 13.0", "Fusion, middle finger: distal,", "then proximal, then middle", "Radius: 18.5 / 16.0"], 15.5, 28, "#e2e8f0"))
    return "".join(p) + '</svg>'


def _svg_ch13_demirjian():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="DEMIRJIAN'S STAGES A TO H IN A MOLAR (TPD p133)")]
    notes = (("A", ["Calcification", "points"]), ("B", ["Cusps fuse", "together"]), ("C", ["Enamel complete,", "dentin begins"]), ("D", ["CROWN COMPLETE", "to the CEJ"]), ("E", ["Root shorter", "than crown"]), ("F", ["Root equal to or", "longer than crown"]), ("G", ["Canals parallel,", "apex open"]), ("H", ["APEX CLOSED,", "even membrane"]))
    for i, (t, n) in enumerate(notes):
        x, y = 20 + (i % 4) * 197, 48 + (i // 4) * 180
        cx = x + 94
        p.append(_panel(x, y, 189, 172, "STAGE " + t, "#34d399" if t in "DH" else "#f43f5e"))
        e, d, k = "#f8fafc", "#e8c88a", "#9f1239"
        top = y + 38
        if i == 0:
            p.append(f'<ellipse cx="{cx}" cy="{top + 38}" rx="38" ry="34" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5,4"/><path d="M{cx - 22} {top + 26} l8 -8 l8 8 Z M{cx + 6} {top + 26} l8 -8 l8 8 Z" fill="{e}"/>')
        elif i == 1:
            p.append(f'<ellipse cx="{cx}" cy="{top + 38}" rx="38" ry="34" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5,4"/><path d="M{cx - 28} {top + 32} Q{cx - 14} {top + 6} {cx} {top + 22} Q{cx + 14} {top + 6} {cx + 28} {top + 32} Q{cx} {top + 24} {cx - 28} {top + 32} Z" fill="{e}"/>')
        else:
            c = 32 if i == 2 else 38
            p.append(f'<path d="M{cx - 31} {top + c} Q{cx - 38} {top + 8} {cx - 16} {top + 2} Q{cx} {top + 12} {cx + 16} {top + 2} Q{cx + 38} {top + 8} {cx + 31} {top + c} Z" fill="{e}" stroke="#94a3b8" stroke-width="1.5"/>')
            r = {2: 0, 3: 7, 4: 24, 5: 42, 6: 50, 7: 54}[i]
            if i == 2:
                p.append(f'<path d="M{cx - 24} {top + 32} Q{cx} {top + 14} {cx + 24} {top + 32} Z" fill="{d}"/>')
            elif i == 3:
                p.append(f'<path d="M{cx - 30} {top + 38} l3 9 l5 -9 Z M{cx + 30} {top + 38} l-3 9 l-5 -9 Z" fill="{d}"/><path d="M{cx - 16} {top + 38} L{cx - 11} {top + 22} L{cx + 11} {top + 22} L{cx + 16} {top + 38} Z" fill="{k}"/>')
            else:
                tip = {4: 13, 5: 11, 6: 8, 7: 3}[i]
                for s in (1, -1):
                    p.append(f'<path d="M{cx + s * 31} {top + 38} Q{cx + s * 32} {top + 38 + r * .6:.0f} {cx + s * (17 + tip)} {top + 38 + r} L{cx + s * (17 - tip)} {top + 38 + r} Q{cx + s * 7} {top + 38 + r * .5:.0f} {cx} {top + 48} V{top + 38} Z" fill="{d}" stroke="#a8936a" stroke-width="1.5"/>')
                    cw = {4: 9, 5: 7, 6: 4, 7: 1.5}[i]
                    p.append(f'<path d="M{cx + s * 21} {top + 34} L{cx + s * (17 + cw)} {top + 38 + r - (7 if i == 7 else 0)} H{cx + s * (17 - cw)} L{cx + s * 12} {top + 34} Z" fill="{k}"/>')
                p.append(f'<path d="M{cx - 21} {top + 38} L{cx - 14} {top + 20} L{cx + 14} {top + 20} L{cx + 21} {top + 38} Z" fill="{k}"/>')
        p.append(_lines(cx, y + 147, n, 15, 17, "#e2e8f0", "middle"))
    p.append(_lines(410, 432, ["Each stage gets a score; the total, 0 to 100, is converted to dental age by table."], 16, 18, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch13_forecast():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="RICKETTS GROWTH PREDICTION LINES (TPD p135-136)")]
    p.append('<path d="M96 60 Q60 110 72 150 Q34 206 40 222 Q48 232 70 230 Q58 250 68 262 Q58 282 72 296 Q56 330 84 368 Q104 392 160 388" fill="none" stroke="#f5cfae" stroke-width="3"/>')
    p.append('<path d="M360 192 Q386 184 390 208 L372 324 Q362 360 320 364 Q200 392 118 366 Q92 346 104 306 Q190 322 270 296 L292 214 Q310 200 318 226 Q336 236 348 214 Z" fill="#e8dcc0" fill-opacity=".9" stroke="#a8936a" stroke-width="2.5"/><path d="M108 206 L180 190 L262 204 L258 262 L112 270 Q96 240 108 206 Z" fill="#cdbf9f" stroke="#a8936a" stroke-width="2.5"/>')
    L = lambda a, b, c, d, col, w=3.5: f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{col}" stroke-width="{w}"/>'
    p.append(L(100, 128, 440, 214, "#38bdf8") + L(370, 197, 330, 296, "#dc2626") + L(330, 296, 102, 346, "#15803d") + L(100, 128, 98, 372, "#fbbf24", 2.5))
    for x, y, t, tx, ty, a in ((100, 128, "N", 108, 116, "start"), (440, 214, "Ba", 440, 240, "middle"), (370, 197, "DC", 378, 180, "start"), (330, 296, "Xi", 340, 314, "start"), (108, 240, "A", 122, 246, "start"), (102, 346, "Pog", 92, 408, "middle")):
        p.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#ffffff" stroke="#0b1329" stroke-width="2"/>' + _lines(tx, ty, [t], 16, 18, "#4c0519" if t in ("Xi", "A") else "#ffffff", a))
    p.append(_arrow(88, 125, 62, 118, "#7dd3fc") + _arrow(448, 216, 474, 223, "#7dd3fc"))
    for i, (t, a, b, c) in enumerate((("Ba-N: CRANIAL BASE", "Grows 2 mm a year:", "1 mm at each end", "#38bdf8"), ("DC-Xi: CONDYLAR AXIS", "Xi moves down", "1 mm a year", "#f43f5e"), ("Xi-Pog: CORPUS AXIS", "Grows 2 mm a year", "Large angle: forward growth", "#34d399"), ("N-Pog: FACIAL PLANE", "Point A ahead: convex", "Point A behind: concave", "#fbbf24"))):
        p.append(_box(520, 50 + i * 94, 284, 84, c, [(t, "#ffffff", True), (a, "#e2e8f0", False), (b, "#e2e8f0", False)], 16))
    p.append(_lines(410, 438, ["To the A-Pog line: lower incisor 1 mm, upper incisor 3.5 mm; interincisal angle 130 degrees."], 15.5, 18, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch60_ppe():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="PROTECTIVE EQUIPMENT AND HANDWASH SEQUENCE (TPD p697-699)")]
    p.append(_panel(20, 48, 400, 406, "GOWN FIRST, THEN MASK AND EYEWEAR"))
    p.append('<path d="M142 446 Q134 300 160 250 Q186 226 220 226 Q254 226 280 250 Q306 300 298 446 Z" fill="#0f766e" stroke="#5eead4" stroke-width="2.5"/><path d="M160 256 L104 344 L160 374 L176 344 L150 334 L176 296 Z M280 256 L336 344 L280 374 L264 344 L290 334 L264 296 Z" fill="#0f766e" stroke="#5eead4" stroke-width="2.5"/>')
    p.append('<rect x="200" y="196" width="40" height="38" fill="#e8b890"/><ellipse cx="220" cy="150" rx="46" ry="56" fill="#f5cfae" stroke="#b4805a" stroke-width="2"/><path d="M172 140 Q174 84 220 84 Q266 84 268 140 Q246 108 220 110 Q194 108 172 140 Z" fill="#38bdf8" stroke="#0369a1" stroke-width="2"/>')
    p.append('<rect x="178" y="132" width="38" height="24" rx="8" fill="#bae6fd" fill-opacity=".75" stroke="#0b1329" stroke-width="2.5"/><rect x="224" y="132" width="38" height="24" rx="8" fill="#bae6fd" fill-opacity=".75" stroke="#0b1329" stroke-width="2.5"/><path d="M216 142 h8" stroke="#0b1329" stroke-width="2.5"/>')
    p.append('<path d="M182 164 Q220 154 258 164 L250 198 Q220 214 190 198 Z" fill="#f8fafc" stroke="#64748b" stroke-width="2"/><path d="M188 176 Q220 168 252 176 M190 187 Q220 181 250 187" stroke="#94a3b8" stroke-width="1.5" fill="none"/>')
    p.append('<circle cx="170" cy="366" r="19" fill="#c4b5fd" stroke="#6d28d9" stroke-width="2"/><circle cx="270" cy="366" r="19" fill="#c4b5fd" stroke="#6d28d9" stroke-width="2"/>')
    for x, y, a, r, x1, y1, x2, y2, c in ((34, 104, "start", ["EYEWEAR", "side-shields"], 126, 108, 178, 138, "#bae6fd"), (406, 176, "end", ["MASK", "3 layers"], 334, 178, 256, 182, "#f8fafc"), (34, 256, "start", ["GOWN", "long sleeves"], 122, 262, 156, 284, "#5eead4"), (406, 408, "end", ["GLOVES", "over the cuffs"], 322, 398, 286, 376, "#ddd6fe")):
        p.append(_lines(x, y, r, 16, 20, c, a) + f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="1.8"/>')
    p.append(_panel(434, 48, 366, 406, "HANDWASH", "#38bdf8"))
    st = [("1. Remove jewelry, inspect hands", "#94a3b8"), ("2. Warm water and soap", "#38bdf8"), ("3. Rub 30 to 60 seconds", "#fbbf24"), ("4. Rinse, dry with paper towel", "#38bdf8"), ("5. Look for cuts, treat them", "#94a3b8"), ("6. Put on disposable gloves", "#34d399")]
    for i, (t, c) in enumerate(st):
        p.append(_box(456, 82 + i * 52, 322, 38, c, [(t, "#e2e8f0", i == 2)], 16) + (_arrow(617, 120 + i * 52, 617, 134 + i * 52) if i < 5 else ""))
    p.append(_lines(617, 418, ["Surgical scrub: to the elbow,", "2 to 6 minutes"], 16, 21, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch60_cycle():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="INSTRUMENT PROCESSING CYCLE AND STERILIZER SETTINGS (TPD p701-704)")]
    st = [("1. RECEIVE", "sort in one area", "#94a3b8"), ("2. CLEAN", "ultrasonic 8-10 min", "#38bdf8"), ("3. INSPECT", "dry, no debris", "#38bdf8"), ("4. PACK", "hinges open, indicator", "#fbbf24"), ("5. STERILIZE", "full cycle", "#f43f5e"), ("6. DRY, STORE", "date on the pack", "#34d399")]
    for i, (a, b, c) in enumerate(st):
        x = 24 + (i if i < 3 else 5 - i) * 262
        y = 56 if i < 3 else 160
        p.append(_box(x, y, 224, 66, c, [(a, "#ffffff", True), (b, "#e2e8f0", False)], 17))
    p.append(_arrow(250, 89, 284, 89) + _arrow(512, 89, 546, 89) + _arrow(660, 124, 660, 158) + _arrow(546, 193, 512, 193) + _arrow(284, 193, 250, 193) + _arrow(136, 158, 136, 124))
    p.append(_lines(150, 146, ["next patient"], 14.5, 18, "#94a3b8"))
    for i, (t, r, c) in enumerate((("AUTOCLAVE", ["121 C, 15 psi", "15 to 20 min", "Fast: 134 C, 3 to 5 min", "Corrodes carbon steel"], "#f43f5e"), ("CHEMICLAVE", ["131 C, 20 psi", "30 min", "Under 15% water", "No corrosion"], "#a78bfa"), ("DRY HEAT", ["160 C, 120 min", "170 C, 60 min", "190 C, 6 to 12 min", "No corrosion"], "#fbbf24"))):
        x = 24 + i * 262
        p.append(_panel(x, 246, 248, 142, t, c) + _lines(x + 124, 296, r, 16.5, 25, "#e2e8f0", "middle"))
    p.append(_lines(410, 420, ["Gauge: first sign of trouble.  Tape: pack was exposed."], 16.5, 24, "#e2e8f0", "middle") + _lines(410, 448, ["Spore test: the most accepted proof."], 16.5, 24, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch60_waste():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="COLOR CODED DENTAL WASTE (TPD p706-707)")]
    bins = [("YELLOW", "#facc15", "#1c1917", ["Extracted teeth", "Biopsy tissue", "Bloody gauze", "Gutta-percha"], ["Incinerate,", "deep burial"]), ("RED", "#dc2626", "#ffffff", ["Towels, aprons", "OT gown", "Surgical", "instruments"], ["Autoclave;", "never incinerate"]), ("BLUE / WHITE", "#3b82f6", "#ffffff", ["Burs", "LA cartridges", "Endo files", "Gloves, syringes"], ["Autoclave,", "then shred"]), ("BLACK", "#1f2937", "#f8fafc", ["Alginate", "Old casts", "Acrylic", "Old medicines"], ["Secured", "landfill"])]
    for i, (n, c, tc, items, tr) in enumerate(bins):
        x = 20 + i * 158
        p.append(f'<path d="M{x + 4} 92 H{x + 142} L{x + 130} 300 H{x + 16} Z" fill="{c}" stroke="#e2e8f0" stroke-width="2"/><rect x="{x}" y="78" width="146" height="16" rx="5" fill="{c}" stroke="#e2e8f0" stroke-width="2"/>')
        p.append(f'<text x="{x + 73}" y="124" fill="{tc}" font-size="17" font-weight="700" text-anchor="middle">{n}</text>' + _lines(x + 73, 166, items, 15, 30, tc, "middle"))
        p.append(_arrow(x + 73, 306, x + 73, 334, "#e2e8f0") + _lines(x + 73, 356, tr, 15.5, 21, "#fde68a", "middle"))
    p.append('<path d="M668 130 H792 V300 H668 Z" fill="#f8fafc" stroke="#dc2626" stroke-width="3"/><rect x="662" y="112" width="136" height="20" rx="4" fill="#dc2626"/><rect x="668" y="173" width="124" height="127" fill="#fecaca"/><path d="M668 173 H792" stroke="#dc2626" stroke-width="3" stroke-dasharray="8,5"/>')
    p.append('<path d="M690 286 L738 206 M706 290 L770 226 M740 290 L776 270 M684 236 L722 270" stroke="#475569" stroke-width="3.5"/>')
    p.append(_lines(730, 98, ["SHARPS BOX"], 16, 18, "#fca5a5", "middle") + _lines(730, 160, ["stop at 3/4"], 16, 18, "#991b1b", "middle") + _lines(730, 336, ["Never recap", "with two hands:", "one hand scoop"], 15.5, 21, "#fde68a", "middle"))
    p.append(_lines(410, 428, ["Hepatitis B vaccine for all staff. Water line limit: under 500 CFU/mL."], 16.5, 20, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch61_molecule():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="LOCAL ANESTHETIC MOLECULE AND THE SODIUM CHANNEL (TPD p709-711; TOP p470)")]
    p.append(_panel(20, 48, 780, 148, "THREE PARTS OF THE MOLECULE"))
    p.append('<path d="M120 90 L150 106 V140 L120 156 L90 140 V106 Z" fill="none" stroke="#fbbf24" stroke-width="4"/><circle cx="120" cy="123" r="17" fill="none" stroke="#fbbf24" stroke-width="2.5"/><path d="M152 123 H296 M500 123 H610 M640 108 L672 90 M640 138 L672 156" stroke="#e2e8f0" stroke-width="4"/>')
    p.append(_box(298, 100, 202, 46, "#38bdf8", [("COO  or  NHCO", "#ffffff", True)], 19) + '<circle cx="626" cy="123" r="21" fill="#34d399"/><text x="626" y="131" fill="#0b1329" font-size="22" font-weight="700" text-anchor="middle">N</text>')
    p.append(_lines(120, 182, ["Aromatic: lipophilic"], 16, 18, "#fde68a", "middle") + _lines(399, 172, ["Chain: ester or amide"], 16, 18, "#bae6fd", "middle") + _lines(650, 182, ["Amine: hydrophilic"], 16, 18, "#6ee7b7", "middle"))
    for i, (t, c) in enumerate((("OPEN: sodium enters, impulse travels", "#38bdf8"), ("BLOCKED: drug sits on its receptor", "#f43f5e"))):
        x = 20 + i * 396
        p.append(_panel(x, 208, 384, 226, t, c))
        for a, b in ((x + 20, x + 146), (x + 238, x + 364)):
            for k in range(a + 10, b, 20):
                p.append(f'<circle cx="{k}" cy="306" r="8" fill="#f5cfae"/><circle cx="{k}" cy="358" r="8" fill="#f5cfae"/><path d="M{k - 3} 315 v14 M{k + 3} 315 v14 M{k - 3} 349 v-14 M{k + 3} 349 v-14" stroke="#b4805a" stroke-width="2"/>')
        p.append(f'<rect x="{x + 150}" y="292" width="26" height="80" rx="11" fill="#7c3aed"/><rect x="{x + 208}" y="292" width="26" height="80" rx="11" fill="#7c3aed"/>')
        p.append("".join(f'<circle cx="{x + 192 + dx}" cy="{y}" r="13" fill="#38bdf8"/><text x="{x + 192 + dx}" y="{y + 5}" fill="#0b1329" font-size="13" font-weight="700" text-anchor="middle">Na</text>' for dx, y in (((0, 262), (0, 330), (0, 398)) if i == 0 else ((-34, 262), (0, 262), (34, 262)))))
        if i == 0:
            p.append(_arrow(x + 192, 278, x + 192, 314, "#ffffff") + _arrow(x + 192, 346, x + 192, 382, "#ffffff"))
        else:
            p.append(f'<rect x="{x + 176}" y="336" width="32" height="26" rx="6" fill="#f43f5e" stroke="#ffffff" stroke-width="2"/><text x="{x + 192}" y="355" fill="#ffffff" font-size="15" font-weight="700" text-anchor="middle">LA</text>')
            p.append(_lines(x + 192, 424, ["Strichartz 1987: most accepted theory"], 15.5, 18, "#fecdd3", "middle"))
        p.append(_lines(x + 24, 268, ["outside"], 15, 18, "#94a3b8") + _lines(x + 24, 390, ["axoplasm"], 15, 18, "#94a3b8"))
    return "".join(p) + '</svg>'


def _svg_ch61_doses():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="MAXIMUM DOSE IN mg/kg (TPD p713-716; TOP p477)")]
    rows = [("Bupivacaine", 1.3, "90 mg", 1.2, "#94a3b8"), ("Lidocaine, plain", 4.4, "300 mg", 4, "#38bdf8"), ("Mepivacaine", 4.4, "300 mg", None, "#a78bfa"), ("Articaine, child", 5, "500 mg", None, "#34d399"), ("Prilocaine", 6, "400 mg", 6, "#fbbf24"), ("Lidocaine + adrenaline", 7, "500 mg", 4, "#f43f5e")]
    X = lambda v: 226 + v * 60
    p.append("".join(f'<line x1="{X(v)}" y1="66" x2="{X(v)}" y2="354" stroke="#26375c" stroke-width="1.5"/><text x="{X(v)}" y="374" fill="#94a3b8" font-size="15" text-anchor="middle">{v}</text>' for v in range(8)))
    for i, (n, v, cap, top, c) in enumerate(rows):
        y = 72 + i * 47
        p.append(_lines(214, y + 21, [n], 16.5, 18, "#e2e8f0", "end") + f'<rect x="{X(0)}" y="{y}" width="{v * 60}" height="31" rx="5" fill="{c}"/><text x="{X(0) + 10}" y="{y + 22}" fill="#0b1329" font-size="17" font-weight="700">{v}</text>')
        p.append(_lines(692, y + 21, ["limit " + cap], 16, 18, "#e2e8f0"))
        if top:
            p.append(f'<path d="M{X(top)} {y - 5} v41" stroke="#ffffff" stroke-width="4"/>')
    p.append('<path d="M226 396 v20" stroke="#ffffff" stroke-width="4"/>' + _lines(238, 412, ["White line: limit in TOP Reference"], 16, 18, "#ffffff"))
    p.append(_lines(238, 436, ["Bupivacaine is not recommended in young children"], 16, 18, "#fde68a"))
    return "".join(p) + '</svg>'


def _svg_ch61_palate():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="MAXILLARY INJECTION SITES AND AREAS (TPD p718-720)")]
    p.append('<path d="M232 66 Q350 66 372 210 Q386 330 368 442 L96 442 Q78 330 92 210 Q114 66 232 66 Z" fill="#fda4af" stroke="#9f1239" stroke-width="2.5"/>')
    p.append('<path d="M232 118 Q292 118 312 196 L232 214 L152 196 Q172 118 232 118 Z" fill="#fbbf24" fill-opacity=".85"/><path d="M152 200 L230 218 V430 H138 Q128 310 152 200 Z" fill="#34d399" fill-opacity=".8"/><path d="M312 200 L234 218 V430 H326 Q336 310 312 200 Z" fill="#34d399" fill-opacity=".8"/>')
    for s in (1, -1):
        for dx, y, rx, ry in ((18, 92, 16, 12), (50, 101, 14, 12), (78, 124, 13, 13), (98, 160, 14, 15), (109, 198, 15, 16), (117, 248, 19, 25), (119, 306, 19, 25), (116, 360, 17, 22)):
            p.append(f'<ellipse cx="{232 + s * dx}" cy="{y}" rx="{rx}" ry="{ry}" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>')
    p.append('<ellipse cx="232" cy="130" rx="8" ry="13" fill="#be123c" stroke="#ffffff" stroke-width="2"/><circle cx="284" cy="336" r="9" fill="#0b1329" stroke="#ffffff" stroke-width="2.5"/><circle cx="180" cy="336" r="9" fill="#0b1329" stroke="#ffffff" stroke-width="2.5"/><path d="M286 352 H330" stroke="#0b1329" stroke-width="2.5"/>')
    p.append(_lines(306, 372, ["1 cm"], 15.5, 18, "#0b1329", "middle"))
    for y, h, t, r, c, tx, ty in ((52, 92, "NASOPALATINE", ["Incisive papilla; 0.25 mL labially first,", "then 0.25 to 0.5 mL, 0.5 cm deep"], "#fbbf24", 242, 128), (156, 92, "INFRAORBITAL (ASA, MSA)", ["Incisors to bicuspids, and the", "mesiobuccal root of the first molar"], "#38bdf8", 348, 186), (260, 92, "POSTERIOR SUPERIOR ALVEOLAR", ["Molars except that root; needle up,", "in and back, 1/2 to 3/4 inch"], "#a78bfa", 368, 306), (364, 92, "GREATER PALATINE", ["Between 2nd and 3rd molars, from the", "opposite side; numbs to the 1st bicuspid"], "#34d399", 294, 340)):
        p.append(_box(440, y, 364, h, c, [(t, "#ffffff", True), (r[0], "#e2e8f0", False), (r[1], "#e2e8f0", False)], 16.5) + f'<line x1="440" y1="{y + h / 2}" x2="{tx}" y2="{ty}" stroke="{c}" stroke-width="2.5"/>')
    return "".join(p) + '</svg>'


def _svg_ch61_foramen():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="MANDIBULAR FORAMEN AND NEEDLE LEVEL BY AGE (TOP p472, p474)")]
    for i, (age, t, sub, c, top, fy) in enumerate((("3 YEARS", "BELOW", "about 0.5 cm lower", "#f43f5e", 128, 262), ("6 YEARS", "AT", "same level", "#fbbf24", 108, 226), ("12 YEARS", "ABOVE", "needle higher", "#34d399", 84, 184))):
        x = 20 + i * 264
        p.append(_panel(x, 48, 252, 330, age, c))
        p.append(f'<path d="M{x + 16} 236 H{x + 128} Q{x + 146} 232 {x + 150} 200 L{x + 154} {top + 14} Q{x + 160} {top} {x + 170} {top + 14} Q{x + 184} {top + 40} {x + 202} {top + 14} Q{x + 210} {top - 6} {x + 224} {top + 8} L{x + 218} 296 Q{x + 212} 326 {x + 180} 328 H{x + 16} Z" fill="#e8dcc0" stroke="#a8936a" stroke-width="3"/>')
        n = (3, 4, 5)[i]
        w = 104 / n
        p.append("".join(f'<rect x="{x + 20 + k * w:.0f}" y="226" width="{w - 3:.0f}" height="24" rx="5" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>' for k in range(n)))
        p.append(f'<line x1="{x + 8}" y1="226" x2="{x + 244}" y2="226" stroke="#0369a1" stroke-width="3" stroke-dasharray="8,6"/>')
        p.append(f'<ellipse cx="{x + 188}" cy="{fy}" rx="8" ry="10" fill="#4c0519"/><path d="M{x + 14} {fy} H{x + 178}" stroke="{c}" stroke-width="3.5"/><rect x="{x + 10}" y="{fy - 9}" width="58" height="18" rx="4" fill="#bae6fd" stroke="#0b1329" stroke-width="1.5"/>')
        p.append(_lines(x + 126, 352, [f"{t} the occlusal plane"], 16.5, 20, "#ffffff", "middle") + _lines(x + 126, 371, [sub], 15, 20, "#cbd5e1", "middle"))
    p.append(_lines(410, 402, ["Dashed line: occlusal plane. Touch bone, withdraw 1 mm, deposit 1 to 1.8 mL slowly."], 16, 22, "#fde68a", "middle") + _lines(410, 426, ["Add lingual and long buccal for molar surgery (TPD p722)."], 16, 22, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch61_wand():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="THE WAND AND THE EMLA TIME LINE (TPD p724-725; TOP p474)")]
    p.append(_panel(20, 48, 780, 226, "COMPUTER CONTROLLED DELIVERY, 1997"))
    p.append('<rect x="54" y="104" width="180" height="104" rx="12" fill="#e2e8f0" stroke="#64748b" stroke-width="3"/><rect x="72" y="122" width="82" height="32" rx="4" fill="#0f766e"/><text x="113" y="144" fill="#ffffff" font-size="15" font-weight="700" text-anchor="middle">1.8 mL</text><circle cx="86" cy="182" r="8" fill="#34d399"/><circle cx="112" cy="182" r="8" fill="#fbbf24"/><rect x="180" y="84" width="24" height="86" rx="5" fill="#bae6fd" stroke="#0369a1" stroke-width="2.5"/><rect x="180" y="84" width="24" height="12" rx="4" fill="#94a3b8"/>')
    p.append('<path d="M192 84 Q196 66 250 82 Q320 108 350 150 Q374 184 424 172" fill="none" stroke="#7dd3fc" stroke-width="4"/><path d="M424 172 L538 128" stroke="#f8fafc" stroke-width="16" stroke-linecap="round"/><path d="M546 125 L614 98" stroke="#cbd5e1" stroke-width="3"/><path d="M110 210 Q120 250 268 238" fill="none" stroke="#64748b" stroke-width="4"/><path d="M262 226 h70 l10 24 h-90 Z" fill="#475569" stroke="#e2e8f0" stroke-width="2"/>')
    p.append(_lines(108, 88, ["cartridge"], 15, 18, "#bae6fd") + _lines(400, 116, ["microtubing"], 15, 18, "#bae6fd", "middle") + _lines(486, 194, ["pen-like handpiece, can be rotated"], 15, 18, "#e2e8f0", "middle") + _lines(356, 246, ["foot control"], 15, 18, "#cbd5e1"))
    p.append(_box(632, 90, 150, 68, "#34d399", [("SLOW", "#ffffff", True), ("0.5 mL/min", "#6ee7b7", False)], 18) + _box(632, 176, 150, 68, "#fbbf24", [("FAST", "#ffffff", True), ("1.8 mL/min", "#fde68a", False)], 18))
    p.append(_panel(20, 288, 780, 138, "EMLA: LIDOCAINE AND PRILOCAINE 1:1, FOR INTACT SKIN", "#38bdf8"))
    p.append('<rect x="60" y="342" width="270" height="22" fill="#38bdf8"/><rect x="330" y="342" width="400" height="22" fill="#34d399"/><path d="M60 334 v38 M330 334 v38 M730 334 v38" stroke="#ffffff" stroke-width="3"/>')
    p.append(_lines(195, 359, ["1 hour under dressing"], 15.5, 18, "#0b1329", "middle") + _lines(530, 359, ["numb for 1 to 2 hours after removal"], 15.5, 18, "#0b1329", "middle"))
    p.append(_lines(60, 394, ["apply"], 15.5, 18, "#e2e8f0", "middle") + _lines(330, 394, ["remove, begin"], 15.5, 18, "#e2e8f0", "middle") + _lines(410, 416, ["Not under 6 months; not in amide sensitivity"], 15.5, 18, "#fecdd3", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch61_toxicity():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="LOCAL ANESTHETIC TOXICITY LADDER (TOP p476-477)")]
    st = [("Light headed, numb tongue", "4", "#34d399"), ("Vision and hearing disturbed", "4-8", "#a3e635"), ("Muscular twitching", "8-12", "#fbbf24"), ("Unconsciousness", "12", "#fb923c"), ("Convulsions", "12-16", "#f97316"), ("Coma", "16-20", "#ef4444"), ("Cardiovascular depression", "20-24", "#be123c")]
    for i, (t, v, c) in enumerate(st):
        y = 366 - i * 50
        x = 84 + i * 26
        p.append(f'<rect x="{x}" y="{y}" width="272" height="42" rx="6" fill="{c}"/>' + _lines(x + 136, y + 27, [t], 16.5, 18, "#ffffff" if i > 4 else "#0b1329", "middle") + _lines(x - 10, y + 27, [v], 16, 18, "#e2e8f0", "end"))
    p.append(_lines(20, 436, ["Plasma level, mcg/mL (approximate positions)"], 15.5, 18, "#94a3b8"))
    p.append(_panel(544, 52, 256, 176, "FOUR CAUSES", "#fbbf24") + _lines(560, 106, ["1. Dose too large", "2. Injected into a vessel", "3. Slow breakdown", "4. Slow elimination"], 16.5, 32, "#e2e8f0"))
    p.append(_panel(544, 244, 256, 176, "PREVENT", "#34d399") + _lines(560, 298, ["Weigh the child", "Aspirate", "Inject slowly", "Stop at the first sign"], 16.5, 32, "#e2e8f0"))
    return "".join(p) + '</svg>'


def _svg_ch62_decision():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="EXTRACT, WAIT OR DO NOT EXTRACT (TPD p727-728; TOP p478-479)")]
    cols = [("EXTRACT", "#34d399", ["Unrestorable caries", "Decay in the bifurcation", "Sinus opening", "Retained tooth deflecting", "the successor", "Mesiodens", "Before radiation therapy", "Abscess with cellulitis:", "at once, with antibiotics"]),
            ("WAIT OR CONSULT", "#fbbf24", ["Herpetic stomatitis", "Vincent's infection", "Acute childhood infection", "Blood dyscrasia", "Heart or kidney disease", "Diabetes: same diet", "After irradiation: 1 year", "After infarction: 6 months"]),
            ("ABSOLUTE: DO NOT PULL", "#f43f5e", ["Haemangioma", "Arteriovenous fistula"])]
    for i, (t, c, rows) in enumerate(cols):
        x = 20 + i * 264
        p.append(_panel(x, 48, 252, 372, t, c) + _lines(x + 18, 108, rows, 16.5, 34, "#e2e8f0"))
    p.append(_lines(674, 208, ["Rubber band extraction"], 16.5, 20, "#fecdd3", "middle"))
    p.append('<path d="M564 262 H640 V400 H564 Z M708 262 H784 V400 H708 Z" fill="#e8dcc0"/><path d="M646 238 Q640 222 658 222 H690 Q708 222 702 238 L698 272 Q694 350 674 376 Q654 350 650 272 Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/><rect x="644" y="266" width="60" height="9" rx="4" fill="#f43f5e"/>')
    p.append(_arrow(728, 254, 728, 222, "#fbbf24") + _lines(602, 252, ["band"], 15, 18, "#fecdd3", "middle") + '<path d="M620 250 L644 268" stroke="#fecdd3" stroke-width="2"/>')
    return "".join(p) + '</svg>'


def _svg_ch62_principles():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="THREE MECHANICAL PRINCIPLES OF EXTRACTION (TPD p728-729)")]
    for i, (t, c, a, b) in enumerate((("1. EXPANSION OF THE SOCKET", "#34d399", "Tooth dilates the socket", "Forceps"), ("2. LEVER AND FULCRUM", "#fbbf24", "Path of least resistance", "Alveolar crest is the fulcrum"), ("3. INSERTION OF A WEDGE", "#38bdf8", "Between root and bone", "Tooth rises; small root tips"))):
        x = 20 + i * 264
        m = x + 126
        p.append(_panel(x, 48, 252, 360, t, c))
        p.append(f'<path d="M{x + 14} 190 H{m - 32} Q{m - 28} 300 {m} 326 Q{m + 28} 300 {m + 32} 190 H{x + 238} V346 H{x + 14} Z" fill="#e8dcc0" stroke="#a8936a" stroke-width="2"/>')
        rot = ("", f' transform="rotate(9 {m} 300) translate(0 -8)"', ' transform="translate(6 -16)"')[i]
        if i < 2:
            p.append(f'<path d="M{m - 28} 178 Q{m - 36} 126 {m - 16} 122 Q{m} 130 {m + 16} 122 Q{m + 36} 126 {m + 28} 178 Q{m + 22} 286 {m} 312 Q{m - 22} 286 {m - 28} 178 Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"{rot}/>')
        else:
            p.append(f'<path d="M{m - 22} 226 L{m - 6} 214 L{m + 8} 224 L{m + 24} 212 Q{m + 22} 286 {m + 4} 308 Q{m - 16} 286 {m - 22} 226 Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"{rot}/>')
        if i == 0:
            p.append(f'<path d="M{m - 18} 92 Q{m - 58} 124 {m - 34} 206 M{m + 18} 92 Q{m + 58} 124 {m + 34} 206" fill="none" stroke="#94a3b8" stroke-width="9" stroke-linecap="round"/>' + _arrow(m - 40, 250, m - 84, 250, "#be123c") + _arrow(m + 40, 250, m + 84, 250, "#be123c"))
        elif i == 1:
            p.append(f'<path d="M{x + 22} 116 L{m - 24} 214" stroke="#94a3b8" stroke-width="10" stroke-linecap="round"/><circle cx="{m - 40}" cy="196" r="9" fill="#f43f5e" stroke="#ffffff" stroke-width="2"/>' + _arrow(m + 52, 160, m + 66, 112, "#fbbf24") + _lines(x + 22, 238, ["fulcrum"], 15, 18, "#9f1239"))
        else:
            p.append(f'<path d="M{m - 74} 92 L{m - 38} 176 L{m - 20} 262 L{m - 46} 184 L{m - 84} 98 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="1.5"/>' + _arrow(m + 8, 184, m + 8, 128, "#fbbf24") + _lines(x + 176, 330, ["wedge in"], 15, 18, "#075985", "middle"))
        p.append(_lines(m, 372, [a], 16.5, 20, "#ffffff", "middle") + _lines(m, 395, [b], 15.5, 20, "#cbd5e1", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch62_primary():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="PRIMARY TEETH: ROOT SECTION, FORCE AND THE TOOTH BUD (TOP p480-481)")]
    rows = [("UPPER ANTERIOR", '<circle cx="{x}" cy="{y}" r="21" {s}/>', "Round root", "Lingual, unscrew, out labially", "#34d399"),
            ("LOWER ANTERIOR", '<ellipse cx="{x}" cy="{y}" rx="13" ry="22" {s}/>', "Oval root", "Labial, then turn", "#38bdf8"),
            ("UPPER MOLAR", '<circle cx="{x}" cy="{b}" r="12" {s}/><circle cx="{l}" cy="{a}" r="9" {s}/><circle cx="{r}" cy="{a}" r="9" {s}/>', "Palatal root is curved", "Slight lingual, then buccal", "#a78bfa"),
            ("LOWER MOLAR", '<ellipse cx="{l}" cy="{y}" rx="8" ry="21" {s}/><ellipse cx="{r}" cy="{y}" rx="8" ry="21" {s}/>', "Flat roots: do not rotate", "Slight lingual, then buccal", "#fbbf24")]
    for i, (t, g, a, b, c) in enumerate(rows):
        y = 48 + i * 104
        p.append(f'<rect x="20" y="{y}" width="404" height="94" rx="10" fill="#0f1a35" stroke="{c}" stroke-width="2"/>' + g.format(x=70, y=y + 47, a=y + 32, b=y + 62, l=52, r=88, s='fill="#fde68a" stroke="#b45309" stroke-width="2.5"'))
        p.append(_lines(122, y + 28, [t], 15.5, 18, c) + _lines(122, y + 52, [a], 16.5, 18, "#ffffff") + _lines(122, y + 76, [b], 15.5, 18, "#cbd5e1"))
    p.append(_panel(440, 48, 360, 406, "THE BUD LIES BETWEEN THE ROOTS", "#f43f5e"))
    p.append('<path d="M456 200 H784 V392 H456 Z" fill="#e8dcc0"/><path d="M556 190 Q544 130 566 122 Q592 134 620 124 Q648 134 674 122 Q696 130 684 190 Q706 250 690 322 Q668 310 660 250 Q654 222 620 220 Q586 222 580 250 Q572 310 550 322 Q534 250 556 190 Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="2.5"/>')
    p.append('<path d="M592 296 Q590 262 606 256 Q620 264 634 256 Q650 262 648 296 Q620 312 592 296 Z" fill="#7dd3fc" stroke="#0369a1" stroke-width="2.5"/><path d="M584 304 Q584 244 620 242 Q656 244 656 304 Q620 326 584 304 Z" fill="none" stroke="#be123c" stroke-width="2.5" stroke-dasharray="5,4"/>')
    p.append('<path d="M600 82 Q528 110 546 216 M640 82 Q712 110 694 216" fill="none" stroke="#64748b" stroke-width="9" stroke-linecap="round"/>')
    p.append(_lines(620, 348, ["premolar bud"], 15.5, 18, "#075985", "middle") + _lines(472, 236, ["beaks", "stop here"], 15, 18, "#14532d") + _lines(620, 378, ["No deep beaks. No curette."], 16, 18, "#9f1239", "middle"))
    p.append(_lines(620, 418, ["Tip close to the bud: leave it."], 16, 22, "#e2e8f0", "middle") + _lines(620, 442, ["Bud pulled out: replace it and suture."], 16, 22, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch62_postop():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="BLEEDING LADDER AND POSTOPERATIVE TIME LINE (TOP p481-482; TPD p734)")]
    for i, (t, a, b, c) in enumerate((("1. PRESSURE", "Firm gauze between the jaws", "Full half hour", "#34d399"), ("2. HOT SALT WATER", "Hold until it cools, repeat", "Until 1 pint is used", "#fbbf24"), ("3. PACK THE SOCKET", "Adrenaline or thrombin gauze", "Gel foam in thrombin", "#f43f5e"))):
        x = 20 + i * 264
        p.append(_box(x, 88 - i * 14, 252, 112 + i * 14, c, [(t, "#ffffff", True), (a, "#e2e8f0", False), (b, "#e2e8f0", False)], 16.5))
    p.append(_lines(146, 226, ["every child"], 15.5, 18, "#94a3b8", "middle") + _lines(410, 226, ["mild bleeding"], 15.5, 18, "#94a3b8", "middle") + _lines(674, 226, ["pressure fails: alveolar vessel"], 15.5, 18, "#94a3b8", "middle"))
    p.append('<line x1="50" y1="298" x2="776" y2="298" stroke="#7dd3fc" stroke-width="5"/>')
    for i, (t, r) in enumerate((("10 min", ["Stay in the", "chair"]), ("30 min", ["Gauze out", "if clotted"]), ("6 hours", ["No mouthwash", "before this"]), ("24 hours", ["Then warm", "saline rinses"]), ("5 days", ["Smoking", "stopped"]))):
        x = 88 + i * 161
        p.append(f'<circle cx="{x}" cy="298" r="11" fill="#38bdf8" stroke="#ffffff" stroke-width="2.5"/>' + _lines(x, 274, [t], 18, 18, "#fde68a", "middle") + _lines(x, 334, r, 16, 21, "#e2e8f0", "middle"))
    p.append(_lines(410, 404, ["First day: no straw, no spitting, no lip biting, soft or cold food."], 16.5, 20, "#fecdd3", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch64_flap():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="FLAP DESIGN AND SUTURE ABSORPTION (TOP p483-484)")]
    p.append(_panel(20, 48, 440, 372, "MUCOPERIOSTEAL FLAP", "#38bdf8"))
    p.append('<rect x="36" y="86" width="408" height="190" fill="#fda4af"/><path d="M96 110 H384 L332 250 Q312 226 292 250 Q266 222 240 250 Q214 222 188 250 Q168 226 148 250 Z" fill="#be123c" fill-opacity=".45" stroke="#7f1d1d" stroke-width="3" stroke-dasharray="8,5"/>')
    p.append("".join(f'<path d="M{x} 254 Q{x + 22} 226 {x + 44} 254 L{x + 40} 326 Q{x + 22} 336 {x + 4} 326 Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>' for x in (46, 98, 150, 202, 254, 306, 358)))
    p.append(_lines(240, 134, ["broad base: blood supply"], 16.5, 18, "#4c0519", "middle") + _lines(240, 192, ["bone under every", "incision line"], 16, 20, "#4c0519", "middle"))
    p.append('<path d="M340 226 A26 26 0 0 0 312 236" fill="none" stroke="#1e3a8a" stroke-width="3"/>' + _lines(362, 214, ["100"], 17, 18, "#1e3a8a") + _lines(394, 214, ["deg"], 14, 18, "#1e3a8a"))
    p.append(_lines(240, 364, ["Whole papilla stays in the flap."], 16.5, 20, "#e2e8f0", "middle") + _lines(240, 392, ["No releasing incisions in the palate."], 16.5, 20, "#fde68a", "middle"))
    p.append(_panel(476, 48, 324, 372, "ABSORPTION", "#34d399"))
    for i, (n, w, t, c) in enumerate((("Surgical gut 3/0", 70, "70 days", "#fbbf24"), ("Polyglycolic acid", 90, "90 days", "#34d399"), ("Surgical silk", 270, "2 years", "#a78bfa"), ("Nylon (skin 6/0)", 286, "not absorbed", "#38bdf8"))):
        y = 100 + i * 66
        p.append(_lines(494, y, [n], 16.5, 18, "#ffffff") + f'<rect x="494" y="{y + 10}" width="{w}" height="24" rx="5" fill="{c}"/>' + (_lines(494 + w + 10, y + 28, [t], 16, 18, "#e2e8f0") if w < 100 else _lines(506, y + 28, [t], 16, 18, "#0b1329")))
    p.append(_lines(638, 382, ["Chromic catgut: strength 5 days", "(silk bar not to scale)"], 15.5, 21, "#cbd5e1", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch64_ranula():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="MUCOCELE AND RANULA (TPD p771-773; TOP p485)")]
    p.append(_panel(20, 48, 384, 392, "MUCOCELE: LOWER LIP", "#38bdf8"))
    p.append('<path d="M44 150 Q212 96 380 150 Q372 262 212 272 Q52 262 44 150 Z" fill="#f472b6" fill-opacity=".75" stroke="#9d174d" stroke-width="3"/><path d="M44 150 Q212 176 380 150" fill="none" stroke="#9d174d" stroke-width="2.5"/>')
    p.append('<ellipse cx="284" cy="206" rx="54" ry="34" fill="none" stroke="#ffffff" stroke-width="3" stroke-dasharray="8,5"/><circle cx="284" cy="202" r="21" fill="#7dd3fc" stroke="#0369a1" stroke-width="2.5"/><circle cx="256" cy="222" r="6" fill="#fde68a"/><circle cx="284" cy="232" r="6" fill="#fde68a"/><circle cx="312" cy="222" r="6" fill="#fde68a"/><path d="M212 132 V262" stroke="#fce7f3" stroke-width="2" stroke-dasharray="4,5"/>')
    p.append(_lines(204, 236, ["midline"], 15, 18, "#4a044e", "end") + _lines(212, 306, ["1. Elliptical incision", "2. Down to the muscle layer", "3. Remove the minor glands (yellow)", "4. Close in layers"], 16.5, 27, "#e2e8f0", "middle") + _lines(212, 422, ["Puncture alone recurs."], 16, 20, "#fde68a", "middle"))
    p.append(_panel(420, 48, 380, 392, "RANULA: FLOOR OF THE MOUTH", "#f43f5e"))
    p.append('<path d="M452 88 Q610 66 768 88 L756 180 Q700 158 610 160 Q520 158 464 180 Z" fill="#f472b6" fill-opacity=".8" stroke="#9d174d" stroke-width="2.5"/><path d="M438 150 h22 v96 h-22 Z M760 150 h22 v96 h-22 Z" fill="#e8dcc0" stroke="#a8936a" stroke-width="2"/><path d="M460 232 Q610 292 760 232" fill="none" stroke="#b91c1c" stroke-width="11"/>')
    p.append('<path d="M654 244 Q640 214 656 188 Q700 166 740 190 Q754 214 738 234 Q722 246 706 248 L712 270 Q748 286 736 318 Q712 340 680 322 Q664 296 688 272 L684 254 Q668 254 654 244 Z" fill="#7dd3fc" stroke="#0369a1" stroke-width="3"/>')
    p.append(_lines(610, 120, ["tongue"], 16.5, 18, "#4a044e", "middle") + _lines(698, 214, ["ranula"], 16, 18, "#0b1329", "middle") + _lines(540, 226, ["sublingual space"], 15, 18, "#cbd5e1", "middle") + _lines(530, 294, ["mylohyoid"], 15.5, 18, "#fca5a5", "middle") + _lines(664, 318, ["plunging part"], 15.5, 18, "#bae6fd", "end"))
    p.append(_lines(610, 366, ["Marsupialize; pack gauze 7 to 10 days", "Protect the submandibular duct", "Plunging: remove the sublingual gland"], 16, 27, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch64_frenum():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="MAXILLARY FRENECTOMY AND TONGUE-TIE RELEASE (TPD p774-775)")]
    p.append(_panel(20, 48, 384, 372, "MAXILLARY LABIAL FRENUM", "#38bdf8"))
    for i, x in enumerate((36, 220)):
        p.append(f'<rect x="{x}" y="90" width="168" height="130" fill="#fda4af"/><path d="M{x} 90 H{x + 168} V120 Q{x + 84} 136 {x} 120 Z" fill="#e11d48" fill-opacity=".7"/>')
        p.append("".join(f'<path d="M{x + a} 214 Q{x + a + w / 2} 188 {x + a + w} 214 L{x + a + w - 3} 276 H{x + a + 3} Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>' for a, w in ((2, 26), (31, 38), (99, 38), (140, 26))))
        if i == 0:
            p.append(f'<path d="M{x + 70} 122 L{x + 80} 210 H{x + 88} L{x + 98} 122 Z" fill="#fecdd3" stroke="#881337" stroke-width="2.5"/>')
        else:
            p.append(f'<path d="M{x + 80} 118 H{x + 88} Q{x + 96} 150 {x + 106} 164 H{x + 62} Q{x + 72} 150 {x + 80} 118 Z" fill="#881337"/><path d="M{x + 84} 168 L{x + 97} 188 L{x + 84} 210 L{x + 71} 188 Z" fill="#fbbf24" stroke="#881337" stroke-width="2"/>')
    p.append(_lines(120, 304, ["before: diastema"], 15.5, 18, "#cbd5e1", "middle") + _lines(304, 304, ["after excision"], 15.5, 18, "#cbd5e1", "middle"))
    p.append(_lines(212, 336, ["Bell shaped defect: 5.0 chromic catgut", "Diamond (yellow): secondary intention", "After canines and laterals erupt"], 16.5, 27, "#e2e8f0", "middle"))
    p.append(_panel(420, 48, 380, 372, "LINGUAL FRENUM: V CLOSED AS Y", "#34d399"))
    for i, x in enumerate((516, 704)):
        p.append(f'<path d="M{x - 66} 276 Q{x - 74} 130 {x - 24} 98 Q{x} 86 {x + 24} 98 Q{x + 74} 130 {x + 66} 276 Z" fill="#f472b6" fill-opacity=".85" stroke="#9d174d" stroke-width="2.5"/>')
        if i == 0:
            p.append(f'<path d="M{x} 130 L{x + 34} 252 H{x - 34} Z" fill="#881337" stroke="#ffffff" stroke-width="2.5" stroke-dasharray="6,4"/>')
        else:
            p.append(f'<path d="M{x} 126 V212 M{x} 212 L{x - 36} 256 M{x} 212 L{x + 36} 256" stroke="#881337" stroke-width="4"/>' + "".join(f'<path d="M{x - 11} {y} H{x + 11}" stroke="#0b1329" stroke-width="2.5"/>' for y in (142, 162, 182, 202)) + "".join(f'<path d="M{x + s * 13 - 7} {222 + 0} l14 10 M{x + s * 27 - 7} {240} l14 10" stroke="#0b1329" stroke-width="2.5"/>' for s in (1, -1)))
    p.append(_arrow(592, 190, 628, 190, "#34d399") + _lines(516, 304, ["V, apex to the tip"], 15.5, 18, "#cbd5e1", "middle") + _lines(704, 304, ["closed as Y"], 15.5, 18, "#cbd5e1", "middle"))
    p.append(_lines(610, 336, ["Sign: heart-shaped tongue", "Prevalence 0.1 to 10.7 percent", "Infant: frenotomy with scissors"], 16.5, 27, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch64_cyst():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="CYST SURGERY AND THE SLOB RULE (TOP p488, p490)")]
    for i, (t, c, r) in enumerate((("MARSUPIALIZATION", "#34d399", ["Lining sutured to mucosa", "Gauze in; stays open", "Large cyst, useful tooth"]), ("ENUCLEATION", "#f43f5e", ["Whole lining removed", "Primary closure", "Tooth removed too"]))):
        x = 20 + i * 264
        m = x + 126
        p.append(_panel(x, 48, 252, 382, t, c) + f'<rect x="{x + 14}" y="112" width="224" height="190" fill="#e8dcc0"/><path d="M{x + 14} 98 H{x + 238} V116 H{x + 14} Z" fill="#fb7185"/>')
        if i == 0:
            p.append(f'<path d="M{m - 44} 97 Q{m - 84} 180 {m - 62} 238 Q{m} 288 {m + 62} 238 Q{m + 84} 180 {m + 44} 97 Z" fill="#0f1a35" stroke="#0369a1" stroke-width="5"/><path d="M{m - 30} 100 q14 16 28 4 q14 -12 30 6 M{m - 42} 132 q20 18 42 2 q20 -14 42 6" fill="none" stroke="#f8fafc" stroke-width="5"/>')
            p.append(f'<circle cx="{m - 45}" cy="104" r="5" fill="#0b1329"/><circle cx="{m + 45}" cy="104" r="5" fill="#0b1329"/>')
        else:
            p.append(f'<path d="M{m - 60} 124 Q{m - 84} 180 {m - 62} 238 Q{m} 288 {m + 62} 238 Q{m + 84} 180 {m + 60} 124 Z" fill="#7f1d1d" fill-opacity=".55" stroke="#a8936a" stroke-width="2"/>' + "".join(f'<path d="M{m + d} 94 v26" stroke="#0b1329" stroke-width="3"/>' for d in (-30, 0, 30)))
        p.append(f'<path d="M{m - 20} 206 Q{m} 184 {m + 20} 206 L{m + 14} 232 Q{m + 6} 268 {m} 276 Q{m - 6} 268 {m - 14} 232 Z" fill="{"#f8fafc" if i == 0 else "none"}" stroke="#e2e8f0" stroke-width="2.5"{"" if i == 0 else " stroke-dasharray=" + chr(34) + "5,4" + chr(34)}/>')
        p.append(_lines(m, 336, r, 16.5, 29, "#e2e8f0", "middle"))
    p.append(_panel(548, 48, 252, 382, "SLOB RULE", "#fbbf24"))
    p.append('<path d="M568 176 Q674 128 780 176" fill="none" stroke="#e8dcc0" stroke-width="22"/><circle cx="674" cy="122" r="11" fill="#f43f5e"/><circle cx="674" cy="188" r="11" fill="#38bdf8"/>')
    p.append(_lines(692, 110, ["buccal"], 15.5, 18, "#fecdd3") + _lines(692, 210, ["lingual"], 15.5, 18, "#bae6fd"))
    p.append(_lines(566, 252, ["Cone moves"], 15.5, 18, "#fde68a") + _arrow(676, 247, 776, 247, "#fde68a") + _lines(566, 284, ["Lingual"], 15.5, 18, "#bae6fd") + _arrow(676, 279, 776, 279, "#38bdf8") + _lines(566, 316, ["Buccal"], 15.5, 18, "#fecdd3") + _arrow(776, 311, 676, 311, "#f43f5e"))
    p.append(_lines(674, 354, ["Same: Lingual", "Opposite: Buccal", "Add an occlusal film"], 16.5, 27, "#ffffff", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch64_osteo():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="OSTEOMYELITIS OF THE JAWS (TOP p493-494)")]
    for i, (t, c, a, b) in enumerate((("ACUTE INFECTION", "#f43f5e", "Fever up to 105 F", "Drain; no curettage"), ("FIRST TEN DAYS", "#94a3b8", "Radiograph normal", "Treat on signs"), ("LATER", "#fbbf24", "Radiolucent patches", "Trabeculae broken"), ("SEQUESTRUM", "#38bdf8", "Dead bone, dark rim", "Remove it"))):
        x = 20 + i * 198
        p.append(_box(x, 50, 186, 96, c, [(t, "#ffffff", True), (a, "#e2e8f0", False), (b, "#e2e8f0", False)], 15.5))
        if i < 3:
            p.append(_arrow(x + 186, 98, x + 197, 98, "#e2e8f0"))
    p.append(_panel(20, 162, 384, 258, "INFANT: MAXILLA", "#34d399") + _lines(40, 218, ["Two weeks after birth, sudden", "Birth trauma, bottle, nipple, boils", "Staphylococcus aureus", "Palate and eyelid edema, proptosis", "Abscess in the canine fossa", "Drain inside the mouth; antibiotics"], 16.5, 34, "#e2e8f0"))
    p.append(_panel(420, 162, 380, 258, "OLDER CHILD AND ADULT", "#a78bfa") + _lines(440, 218, ["Abscess, dry socket, sinusitis", "Child: after measles, typhoid, others", "Numb lip, trismus, sinuses", "Midline shift, fracture", "Extract the offending tooth", "Chronic: sequestrectomy, saucerization"], 16.5, 34, "#e2e8f0"))
    return "".join(p) + '</svg>'


def _svg_ch64_apico():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="APICOECTOMY IN FOUR STEPS (TPD p777; TOP p496)")]
    for i, (t, r, c) in enumerate((("1. FILL THE CANAL", ["Lesion persists", "after root filling"], "#94a3b8"), ("2. FLAP AND WINDOW", ["Round bur holes,", "join with fissure bur"], "#38bdf8"), ("3. RESECT, CURETTE", ["Less than one-third", "of the root"], "#f43f5e"), ("4. SEAL AND CLOSE", ["Burnisher or amalgam;", "press 10 minutes"], "#34d399"))):
        x = 20 + i * 198
        m = x + 93
        p.append(_panel(x, 48, 186, 362, t, c) + f'<rect x="{x + 10}" y="82" width="166" height="190" fill="#e8dcc0"/><rect x="{x + 10}" y="250" width="166" height="24" fill="#fb7185"/>')
        if i < 3:
            p.append(f'<circle cx="{m}" cy="122" r="27" fill="{("#7f1d1d", "#7f1d1d", "#0f1a35")[i]}"/>')
        else:
            p.append(f'<circle cx="{m}" cy="122" r="27" fill="#f5e9cf" stroke="#a8936a" stroke-width="2" stroke-dasharray="4,4"/>')
        top = 122 if i < 2 else 152
        w = 5 if i < 2 else 12
        p.append(f'<path d="M{m - w} {top} H{m + w} L{m + 24} 262 L{m + 28} 326 H{m - 28} L{m - 24} 262 Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/><path d="M{m} {top + 4} V300" stroke="#f97316" stroke-width="6"/>')
        if i == 1:
            p.append("".join(f'<circle cx="{m + dx}" cy="{122 + dy}" r="5" fill="#0b1329" stroke="#ffffff" stroke-width="1.5"/>' for dx, dy in ((0, -36), (26, -26), (36, 0), (26, 26), (-26, 26), (-36, 0), (-26, -26))))
        if i == 2:
            p.append(f'<path d="M{m - 60} 150 H{m + 60}" stroke="#f43f5e" stroke-width="3.5" stroke-dasharray="7,4"/>')
        if i == 3:
            p.append(f'<rect x="{m - 7}" y="150" width="14" height="13" rx="2" fill="#475569"/>' + "".join(f'<path d="M{x + k} 240 v20" stroke="#0b1329" stroke-width="3"/>' for k in (24, 44, 142, 162)))
        p.append(_lines(m, 360, r, 16, 22, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch66_pathway():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="EMERGENCY RESPONSE PATHWAY (TPD p796, p802, p804)")]
    rows = (("PREVENT", "#34d399", "History, examination, preparation, manual, kit"), ("STOP AND STAY CALM", "#fbbf24", "Act swiftly; no panic"), ("AIRWAY, BREATHING, CIRCULATION", "#f43f5e", "Always before drugs"), ("TREAT THE SYMPTOM", "#38bdf8", "One drug, with a definite indication"), ("PHYSICIAN OR HOSPITAL", "#a78bfa", "Hand over what was given"))
    for i, (t, c, d) in enumerate(rows):
        y = 50 + i * 76
        p.append(_box(20, y, 440, 60, c, [(t, "#ffffff", True), (d, "#e2e8f0", False)], 16))
        if i < 4:
            p.append(_arrow(240, y + 60, 240, y + 75, "#e2e8f0"))
    p.append(_panel(480, 50, 320, 364, "CHILD DOSE IS A RANGE", "#f43f5e"))
    p.append('<path d="M520 176 L760 126 V176 Z" fill="#f43f5e" fill-opacity=".55" stroke="#fda4af" stroke-width="2"/>')
    p.append(_lines(520, 200, ["30 lb"], 16.5, 18, "#ffffff", "middle") + _lines(752, 200, ["60 lb"], 16.5, 18, "#ffffff", "middle") + _lines(640, 104, ["adult dose: 150 lb"], 16, 18, "#fde68a", "middle"))
    p.append(_lines(498, 240, ["Epinephrine 1:1000", "Benadryl", "Dextrose 50% IV", "Decadron"], 16, 38, "#e2e8f0") + _lines(784, 240, ["0.125 - 0.25 cc", "25 - 50 mg", "20 - 30 cc", "1 - 4 mg"], 16, 38, "#7dd3fc", "end"))
    p.append(_lines(640, 396, ["Too slow to calculate mg/kg"], 15.5, 18, "#cbd5e1", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch66_syncope():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="SYNCOPE: POSITION AND STAGES (TPD p803)")]
    p.append(_panel(20, 48, 780, 176, "HEAD LOWER THAN THE FEET", "#34d399"))
    p.append('<g transform="rotate(-9 400 150)"><rect x="210" y="152" width="380" height="20" rx="9" fill="#475569"/><rect x="180" y="148" width="50" height="18" rx="8" fill="#64748b"/><circle cx="212" cy="130" r="20" fill="#fcd5b5"/><rect x="236" y="122" width="170" height="30" rx="14" fill="#38bdf8"/><rect x="396" y="126" width="180" height="24" rx="12" fill="#1d4ed8"/><path d="M566 126 h20 v-16 h-14 Z" fill="#e2e8f0"/></g><path d="M400 176 V206 M340 208 H460" stroke="#64748b" stroke-width="10"/>')
    p.append(_arrow(560, 88, 270, 134, "#f43f5e") + _lines(424, 90, ["venous return"], 16, 18, "#fda4af", "end") + _lines(70, 128, ["head", "down"], 16.5, 20, "#ffffff") + _lines(622, 130, ["Loosen clothing", "100% oxygen", "Ammonia, cold sponge"], 16, 26, "#e2e8f0"))
    p.append(_panel(20, 238, 780, 206, "HEART RATE THROUGH THE THREE STAGES", "#38bdf8"))
    for x, w, t, c in ((36, 250, "PRESYNCOPE (about 30 s)", "#fbbf24"), (290, 240, "SYNCOPE", "#f43f5e"), (534, 250, "POSTSYNCOPE", "#34d399")):
        p.append(f'<rect x="{x}" y="274" width="{w}" height="92" fill="{c}" fill-opacity=".13"/>' + _lines(x + w / 2, 292, [t], 15, 18, c, "middle"))
    p.append('<path d="M36 334 Q90 332 130 306 Q170 296 210 312 Q270 344 330 354 Q430 362 500 354 Q580 336 640 330 H784" fill="none" stroke="#ffffff" stroke-width="3.5"/>')
    p.append(_lines(161, 390, ["warm, pale, sweating, nausea", "80 to 120 beats, then slowing"], 15.5, 22, "#e2e8f0", "middle") + _lines(410, 390, ["apnea, dilated pupils", "slow, weak pulse"], 15.5, 22, "#e2e8f0", "middle") + _lines(659, 390, ["disoriented for a short time", "pressure and pulse recover"], 15.5, 22, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch66_allergy():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="ALLERGY: TYPES AND DECISION CHART (TPD p796-797, p804)")]
    for i, (t, a, b, c) in enumerate((("TYPE 1", "IgE", "few minutes", "#f43f5e"), ("TYPE 2", "IgM or IgG", "cytotoxic", "#fbbf24"), ("TYPE 3", "immune complex", "1 to 4 weeks", "#38bdf8"), ("TYPE 4", "sensitized T cells", "delayed", "#a78bfa"))):
        p.append(_box(20 + i * 198, 48, 186, 82, c, [(t, "#ffffff", True), (a, "#e2e8f0", False), (b, "#e2e8f0", False)], 16))
    p.append(_box(260, 150, 300, 44, "#e2e8f0", [("ALLERGIC SIGNS IN THE CHAIR", "#ffffff", True)], 16))
    p.append(_arrow(330, 194, 210, 220, "#34d399") + _arrow(490, 194, 610, 220, "#f43f5e"))
    p.append(_panel(20, 222, 384, 212, "SKIN ONLY: MILD", "#34d399") + _lines(40, 276, ["Itching, rash, swollen eyelids", "Benadryl: child 25-50 mg, adult 50-100 mg", "Remove the allergen", "Follow-up drug in 4 to 6 hours", "Send to the physician"], 16, 32, "#e2e8f0"))
    p.append(_panel(420, 222, 380, 212, "WHEEZE OR LOW PRESSURE: SEVERE", "#f43f5e") + _lines(440, 276, ["Epinephrine 1:1000 at once", "Child 0.125-0.25 cc", "Adult 0.3-0.5 mg IM", "Airway, oxygen, IV fluids, flat position", "Steroid later (too slow); hospital"], 16, 32, "#e2e8f0"))
    return "".join(p) + '</svg>'


def _svg_ch66_choking():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="THE CHOKING CHILD (TPD p797-798)")]
    p.append(_box(130, 48, 280, 48, "#e2e8f0", [("Can the child cough and speak?", "#ffffff", True)], 16.5))
    p.append(_arrow(190, 96, 120, 124, "#34d399") + _arrow(350, 96, 390, 124, "#f43f5e") + _lines(120, 114, ["yes"], 15, 18, "#6ee7b7", "middle") + _lines(404, 114, ["no"], 15, 18, "#fda4af"))
    p.append(_box(20, 126, 200, 78, "#34d399", [("Good air flow", "#ffffff", True), ("Let the child cough", "#e2e8f0", False)], 16) + _box(240, 126, 290, 78, "#f43f5e", [("Weak cough, crowing, blue", "#ffffff", True), ("Position, open the airway", "#e2e8f0", False)], 16))
    p.append(_arrow(310, 204, 180, 234, "#f43f5e") + _arrow(430, 204, 430, 234, "#f43f5e"))
    p.append(_box(20, 236, 250, 78, "#fbbf24", [("Under 1 year", "#ffffff", True), ("Back slaps + chest thrust", "#e2e8f0", False)], 16) + _box(284, 236, 246, 78, "#38bdf8", [("Older child", "#ffffff", True), ("Back blows, Heimlich", "#e2e8f0", False)], 16))
    p.append(_arrow(145, 314, 220, 344, "#94a3b8") + _arrow(407, 314, 340, 344, "#94a3b8"))
    p.append(_box(100, 346, 360, 88, "#a78bfa", [("Still blocked", "#ffffff", True), ("Magill forceps, suction, rescue breaths", "#e2e8f0", False), ("then cricothyrotomy or tracheostomy", "#e2e8f0", False)], 16))
    p.append(_panel(548, 48, 252, 390, "INFANT: BACK SLAPS", "#fbbf24"))
    p.append('<g transform="rotate(24 674 170)"><path d="M580 196 H760 Q776 196 776 210 Q776 224 760 224 H580 Z" fill="#e0a77e"/><rect x="620" y="156" width="110" height="42" rx="20" fill="#7dd3fc"/><circle cx="748" cy="180" r="24" fill="#fcd5b5"/><rect x="584" y="164" width="48" height="17" rx="8" fill="#fcd5b5"/><rect x="580" y="182" width="50" height="16" rx="8" fill="#fcd5b5"/></g><path d="M640 92 Q662 84 690 104 L700 122 Q680 132 660 118 Z" fill="#c98b62"/>')
    p.append(_arrow(716, 92, 698, 132, "#f43f5e") + _lines(566, 280, ["Face down, head low"], 16, 18, "#ffffff"))
    p.append(_lines(566, 318, ["Prevent with:", "rubber dam", "4 x 4 inch gauze curtain", "floss tied to clamps"], 16, 28, "#fde68a"))
    return "".join(p) + '</svg>'


def _svg_ch66_chest():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="CHEST PAIN: ANGINA OR INFARCTION (TPD p799-800)")]
    p.append(_panel(20, 48, 300, 386, "WHERE THE PAIN GOES", "#f43f5e"))
    p.append('<circle cx="170" cy="122" r="36" fill="#1e293b" stroke="#94a3b8" stroke-width="2.5"/><path d="M154 156 V178 Q110 186 80 206 Q64 220 60 330 H84 L98 250 V400 H242 V250 L256 330 H280 Q276 220 260 206 Q230 186 186 178 V156 Z" fill="#1e293b" stroke="#94a3b8" stroke-width="2.5"/>')
    p.append('<ellipse cx="174" cy="250" rx="34" ry="42" fill="#f43f5e" fill-opacity=".8"/><path d="M200 226 Q250 214 264 322" fill="none" stroke="#fb7185" stroke-width="13" stroke-linecap="round" stroke-opacity=".7"/><path d="M178 210 Q180 170 188 146" fill="none" stroke="#fb7185" stroke-width="11" stroke-linecap="round" stroke-opacity=".7"/><ellipse cx="172" cy="322" rx="22" ry="13" fill="#fb7185" fill-opacity=".45"/>')
    p.append(_lines(228, 118, ["jaw, neck"], 15.5, 18, "#fecdd3") + _lines(292, 192, ["left arm"], 15.5, 18, "#fecdd3", "end") + _lines(170, 362, ["epigastric region"], 15.5, 18, "#fecdd3", "middle") + _lines(174, 254, ["substernal"], 13, 18, "#ffffff", "middle"))
    p.append(_box(400, 50, 320, 66, "#fbbf24", [("Stop, sit up, oxygen", "#ffffff", True), ("Nitroglycerin 0.5 mg SL every 5 min", "#e2e8f0", False)], 16.5))
    p.append(_arrow(490, 116, 440, 148, "#34d399") + _arrow(630, 116, 690, 148, "#f43f5e") + _lines(440, 136, ["relieved"], 15, 18, "#6ee7b7", "end") + _lines(690, 136, ["not relieved"], 15, 18, "#fda4af"))
    p.append(_box(336, 150, 224, 112, "#34d399", [("ANGINA", "#ffffff", True), ("Short, dull pressure", "#e2e8f0", False), ("Call the physician", "#e2e8f0", False)], 16.5) + _box(576, 150, 224, 112, "#f43f5e", [("INFARCTION", "#ffffff", True), ("Chew aspirin 162-325 mg", "#e2e8f0", False), ("Hospital", "#e2e8f0", False), ("No surgery for 6 months", "#e2e8f0", False)], 16))
    p.append(_panel(336, 278, 464, 156, "STROKE (TPD p803)", "#a78bfa") + _lines(356, 330, ["Confused, cannot speak, one side weak", "Semi supine, airway, suction, vital signs", "Short attack that clears = TIA, a warning"], 16.5, 34, "#e2e8f0"))
    return "".join(p) + '</svg>'


def _svg_ch66_sugar():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="LOW SUGAR, HIGH SUGAR AND THE SEIZURE CLOCK (TPD p800-802; TOP p559)")]
    for x, t, c, v in ((20, "LOW: INSULIN SHOCK", "#38bdf8", ("quick", "pale, sweaty", "strong, bounding", "hunger, confusion")), (430, "HIGH: DIABETIC COMA", "#fbbf24", ("slow", "dry", "weak", "acetone, Kussmaul"))):
        p.append(_panel(x, 48, 370, 236, t, c) + _lines(x + 18, 104, ["Onset", "Skin", "Pulse", "Signs"], 16.5, 30, "#94a3b8") + _lines(x + 110, 104, v, 16.5, 30, "#ffffff"))
    p.append(_lines(38, 234, ["Awake: 20 gm glucose by mouth", "Unconscious: 50% IV, child 20-30 cc"], 16, 28, "#7dd3fc") + _lines(448, 234, ["Fluids first, then insulin", "Hospital"], 16, 28, "#fde68a"))
    p.append(_box(210, 296, 400, 38, "#f43f5e", [("IN DOUBT: GIVE GLUCOSE (TOP p559)", "#ffffff", True)], 16.5))
    p.append('<path d="M50 392 H770" stroke="#475569" stroke-width="8" stroke-linecap="round"/><path d="M50 392 H290" stroke="#34d399" stroke-width="8" stroke-linecap="round"/><path d="M290 392 H590" stroke="#fbbf24" stroke-width="8"/><path d="M590 392 H770" stroke="#f43f5e" stroke-width="8" stroke-linecap="round"/><circle cx="290" cy="392" r="10" fill="#ffffff"/><circle cx="590" cy="392" r="10" fill="#ffffff"/>')
    p.append(_lines(290, 372, ["2 min"], 16.5, 18, "#ffffff", "middle") + _lines(590, 372, ["5 min"], 16.5, 18, "#ffffff", "middle") + _lines(60, 372, ["Seizure starts"], 15.5, 18, "#cbd5e1"))
    p.append(_lines(170, 424, ["Protect, airway,", "oxygen, suction"], 15.5, 21, "#6ee7b7", "middle") + _lines(440, 424, ["Diazepam, child", "0.2-0.5 mg/kg IV or IM"], 15.5, 21, "#fde68a", "middle") + _lines(684, 424, ["No help yet: child 25%", "dextrose 2 mL/kg"], 15.5, 21, "#fda4af", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch66_naocl():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="HYPOCHLORITE ACCIDENT AND TOXICITY LADDER (TPD p801)")]
    for i, (t, c) in enumerate((("LOOSE NEEDLE", "#34d399"), ("LOCKED NEEDLE", "#f43f5e"))):
        x = 20 + i * 236
        m = x + 112
        p.append(_panel(x, 48, 224, 396, t, c) + f'<rect x="{x + 12}" y="196" width="200" height="190" fill="#e8dcc0"/><rect x="{x + 12}" y="180" width="200" height="18" fill="#fb7185"/>')
        p.append(f'<path d="M{m - 46} 124 Q{m - 50} 170 {m - 36} 190 L{m - 14} 336 Q{m} 350 {m + 14} 336 L{m + 36} 190 Q{m + 50} 170 {m + 46} 124 Q{m} 112 {m - 46} 124 Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="2.5"/>')
        p.append(f'<path d="M{m - 15} 122 L{m - 10} 200 L{m - 4} 340 H{m + 4} L{m + 10} 200 L{m + 15} 122 Z" fill="#fde68a" stroke="#ca8a04" stroke-width="1"/>')
        if i == 0:
            p.append(f'<path d="M{m} 84 V240" stroke="#475569" stroke-width="5"/><rect x="{m - 9}" y="76" width="18" height="26" fill="#38bdf8"/>' + _arrow(m - 26, 240, m - 26, 130, "#0284c7") + _arrow(m + 26, 240, m + 26, 130, "#0284c7"))
            p.append(_lines(m, 410, ["Fluid returns to the crown"], 15.5, 20, "#6ee7b7", "middle"))
        else:
            p.append(f'<path d="M{m} 84 V308" stroke="#475569" stroke-width="8"/><rect x="{m - 9}" y="76" width="18" height="26" fill="#38bdf8"/><path d="M{m} 338 Q{m - 46} 346 {m - 38} 370 Q{m} 384 {m + 38} 370 Q{m + 46} 346 {m} 338 Z" fill="#f43f5e" fill-opacity=".85"/>' + _lines(m, 368, ["NaOCl"], 14, 18, "#ffffff", "middle"))
            p.append(_lines(m, 408, ["Pain, swelling, bleeding", "Let it bleed"], 15.5, 22, "#fda4af", "middle"))
    p.append(_panel(492, 48, 308, 396, "LOCAL ANESTHETIC OVERDOSE", "#fbbf24"))
    for i, (t, d, c) in enumerate((("1. AGITATION", "light-headed", "#34d399"), ("2. TWITCHING", "tinnitus, blurred vision", "#fbbf24"), ("3. CONVULSIONS", "anticonvulsant, oxygen", "#fb923c"), ("4. DEPRESSION", "breathing and pressure fall", "#f43f5e"))):
        p.append(_box(506 + i * 14, 84 + i * 68, 238, 56, c, [(t, "#ffffff", True), (d, "#e2e8f0", False)], 15.5))
    p.append(_lines(646, 378, ["Lidocaine limit: 4.4 mg/kg plain", "7.0 mg/kg with epinephrine", "Aspirate every time"], 16, 25, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch67_cab():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="CPR: THE C-A-B CYCLE FOR ADULTS (TPD p806-807)")]
    for i, (t, c, r) in enumerate((("C: COMPRESSIONS", "#f43f5e", ["30 pushes, at least 2 inches", "At least 100 a minute", "Full recoil every time"]), ("A: AIRWAY", "#34d399", ["Head tilt, chin lift", "Watch the chest", "Listen for air"]), ("B: BREATHING", "#fbbf24", ["2 breaths, 1 second each", "Chest must rise", "Back to compressions"]))):
        x = 20 + i * 266
        m = x + 124
        p.append(_panel(x, 48, 248, 290, t, c) + f'<circle cx="{m}" cy="158" r="74" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-width="2.5"/>' + _lines(m, 266, r, 16, 26, "#e2e8f0", "middle"))
        if i == 0:
            p.append(f'<rect x="{m - 58}" y="176" width="116" height="26" rx="12" fill="#38bdf8"/><path d="M{m - 18} 100 L{m - 10} 160 H{m + 10} L{m + 18} 100 Z" fill="#fcd5b5"/><rect x="{m - 27}" y="158" width="54" height="11" rx="5" fill="#e0a77e"/><rect x="{m - 23}" y="168" width="46" height="10" rx="5" fill="#fcd5b5"/>' + _arrow(m + 42, 122, m + 42, 168, "#ffffff"))
        elif i == 1:
            p.append(f'<g transform="rotate(-24 {m} 166)"><circle cx="{m - 8}" cy="156" r="34" fill="#fcd5b5"/><path d="M{m - 20} 122 L{m - 8} 106 L{m + 2} 124 Z" fill="#fcd5b5"/><rect x="{m + 18}" y="158" width="46" height="24" rx="8" fill="#fcd5b5"/></g><path d="M{m - 52} 176 Q{m - 64} 132 {m - 36} 108" fill="none" stroke="#ffffff" stroke-width="3"/>' + _arrow(m - 42, 113, m - 32, 104, "#ffffff"))
        else:
            p.append(f'<circle cx="{m - 6}" cy="124" r="25" fill="#e0a77e"/><circle cx="{m - 6}" cy="182" r="25" fill="#fcd5b5"/><path d="M{m - 14} 146 h16 v14 h-16 Z" fill="#7dd3fc"/><rect x="{m + 16}" y="176" width="46" height="22" rx="10" fill="#38bdf8"/>' + _arrow(m + 40, 172, m + 40, 142, "#ffffff"))
        if i < 2:
            p.append(_arrow(x + 248, 158, x + 265, 158, "#ffffff"))
    p.append('<path d="M676 340 V366 H144 V350" fill="none" stroke="#94a3b8" stroke-width="2.5"/>' + _arrow(144, 356, 144, 340, "#94a3b8"))
    p.append(_lines(410, 390, ["Call for help first. Repeat 30:2; change compressors every 2 minutes; pauses under 10 seconds."], 16, 20, "#fde68a", "middle") + _lines(410, 414, ["AED as soon as it arrives, then compress again at once."], 16, 20, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch67_ages():
    p = [_SVG_OPEN.format(w=820, h=464), _TITLE.format(x=410, t="COMPRESSIONS IN THE ADULT, CHILD AND INFANT (TPD p807-810)")]
    d = (("ADULT", "#38bdf8", 1.0, ["At least 2 inches (5 cm)", "Ratio 30:2 always", "Call for help first"], "two hands"), ("CHILD", "#fbbf24", .8, ["About 2 inches (5 cm)", "30:2 alone, 15:2 for two", "2 minutes of CPR, then call"], "one or two hands"), ("INFANT", "#f43f5e", .6, ["About 1½ inches (4 cm)", "30:2 alone, 15:2 for two", "2 minutes of CPR, then call"], "two fingers or thumbs"))
    for i, (t, c, s, r, h) in enumerate(d):
        x = 20 + i * 266
        m = x + 124
        p.append(_panel(x, 48, 248, 384, t, c) + f'<g transform="translate({m},196) scale({s})"><circle cx="0" cy="-88" r="27" fill="#fcd5b5"/><path d="M-13 -66 H13 V-50 Q58 -46 66 -26 L80 58 H60 L52 4 V88 H-52 V4 L-60 58 H-80 L-66 -26 Q-58 -46 -13 -50 Z" fill="#fcd5b5"/><circle cx="-26" cy="-14" r="4.5" fill="#b45309"/><circle cx="26" cy="-14" r="4.5" fill="#b45309"/><path d="M-50 -14 H50" stroke="#b45309" stroke-width="1.5" stroke-dasharray="4,4"/></g>')
        if i < 2:
            y = 196 + (4 if i == 0 else 2)
            p.append(f'<rect x="{m - 17}" y="{y - 8}" width="34" height="24" rx="8" fill="{c}" stroke="#0b1329" stroke-width="2"/>' + (f'<rect x="{m - 21}" y="{y - 1}" width="42" height="17" rx="7" fill="{c}" stroke="#0b1329" stroke-width="2"/>' if i == 0 else ""))
        else:
            p.append(f'<rect x="{m - 10}" y="192" width="8" height="19" rx="4" fill="{c}" stroke="#0b1329" stroke-width="1.5"/><rect x="{m + 2}" y="192" width="8" height="19" rx="4" fill="{c}" stroke="#0b1329" stroke-width="1.5"/>')
        p.append(_lines(m, 312, [h], 16.5, 20, c, "middle") + _lines(m, 344, r, 16, 26, "#e2e8f0", "middle"))
    p.append(_lines(410, 453, ["Rate at every age: at least 100 per minute"], 15.5, 20, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch68_pillars():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="GENERAL ANESTHESIA: FOUR PILLARS AND SIX PREMEDICANTS (TPD p811-812)")]
    p.append('<path d="M60 104 L410 46 L760 104 Z" fill="#13223e" stroke="#f43f5e" stroke-width="2.5"/><rect x="60" y="204" width="700" height="14" fill="#f43f5e" fill-opacity=".6"/>' + _lines(410, 92, ["GENERAL ANESTHESIA"], 17, 18, "#ffffff", "middle"))
    for i, (a, b, c) in enumerate((("No pain", "all sensation lost", "#f43f5e"), ("Sleep", "and amnesia", "#fbbf24"), ("No movement", "muscles relaxed", "#38bdf8"), ("No reflexes", "airway unprotected", "#34d399"))):
        x = 76 + i * 174
        p.append(f'<rect x="{x}" y="106" width="146" height="98" fill="{c}" fill-opacity=".16" stroke="{c}" stroke-width="2"/>' + _lines(x + 73, 150, [a], 17, 20, "#ffffff", "middle") + _lines(x + 73, 176, [b], 15.5, 20, "#e2e8f0", "middle"))
    for i, (a, b, d, c) in enumerate((("OPIOID", "Morphine 10 mg", "calm, less pain", "#f43f5e"), ("ANTIANXIETY", "Diazepam 5-10 mg", "smooth induction", "#fbbf24"), ("ANTICHOLINERGIC", "Atropine 0.6 mg", "dry airway", "#38bdf8"), ("NEUROLEPTIC", "Haloperidol 2-4 mg", "calm, less vomiting", "#a78bfa"), ("H2 BLOCKER", "Ranitidine 150 mg", "less acid juice", "#34d399"), ("ANTIEMETIC", "Metoclopramide 10-20 mg", "less vomiting", "#fb923c"))):
        p.append(_box(20 + (i % 3) * 264, 236 + (i // 3) * 92, 252, 80, c, [(a, "#ffffff", True), (b, "#e2e8f0", False), (d, "#cbd5e1", False)], 15.5))
    p.append(_lines(410, 442, ["Adult doses. Child atropine: 0.02 mg/kg (TOP p170)"], 16, 20, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch68_pathway():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="CARE PATHWAY AND MONITORING (TPD p813-815)")]
    p.append(_box(20, 50, 400, 58, "#94a3b8", [("1. REFERRING DENTIST", "#ffffff", True), ("cannot be managed in general practice", "#e2e8f0", False)], 16))
    p.append(_arrow(220, 108, 220, 126, "#e2e8f0") + _box(20, 128, 400, 78, "#fbbf24", [("2. ASSESSMENT (separate day)", "#ffffff", True), ("history, examination, radiographs", "#e2e8f0", False), ("one complete treatment plan", "#e2e8f0", False)], 16))
    for i, (a, b, d, c) in enumerate((("NO GA", "LA with or", "without sedation", "#34d399"), ("GA", "outpatient:", "written consent", "#38bdf8"), ("GA, HIGH RISK", "inpatient and", "pediatric team", "#f43f5e"))):
        x = 20 + i * 136
        p.append(_arrow(120 + i * 100, 206, x + 64, 236, c) + _box(x, 238, 128, 92, c, [(a, "#ffffff", True), (b, "#e2e8f0", False), (d, "#e2e8f0", False)], 15))
    p.append(_arrow(220, 330, 220, 352, "#38bdf8") + _arrow(356, 330, 320, 352, "#f43f5e") + _box(20, 354, 400, 96, "#a78bfa", [("3. HOSPITAL", "#ffffff", True), ("anesthetist, consent confirmed", "#e2e8f0", False), ("all treatment in one sitting", "#e2e8f0", False), ("minimum three persons", "#e2e8f0", False)], 16))
    p.append(_panel(440, 50, 360, 400, "FOUR THINGS ARE WATCHED", "#f43f5e"))
    p.append('<rect x="470" y="150" width="300" height="16" rx="7" fill="#475569"/><path d="M620 166 V188 M570 190 H670" stroke="#64748b" stroke-width="8"/><circle cx="500" cy="130" r="19" fill="#fcd5b5"/><path d="M522 150 V128 Q524 114 542 114 H720 Q750 118 754 150 Z" fill="#38bdf8"/><path d="M500 110 Q504 88 540 86" fill="none" stroke="#e2e8f0" stroke-width="5"/><rect x="494" y="106" width="12" height="13" fill="#e2e8f0"/>')
    p.append('<path d="M560 96 h34 l7 -14 l9 26 l8 -18 l6 6 h40" fill="none" stroke="#34d399" stroke-width="3"/>')
    for i, (a, b, c) in enumerate((("Oxygenation", "color, pulse oximeter", "#38bdf8"), ("Ventilation", "end-tidal CO2, breath sounds", "#fbbf24"), ("Circulation", "ECG, pulse, blood pressure", "#34d399"), ("Temperature", "malignant hyperthermia", "#f43f5e"))):
        y = 224 + i * 56
        p.append(f'<circle cx="466" cy="{y}" r="9" fill="{c}"/>' + _lines(486, y + 1, [a], 16.5, 18, "#ffffff") + _lines(486, y + 22, [b], 15.5, 18, "#cbd5e1"))
    p.append(_lines(620, 440, ["Stay until discharge criteria are met"], 15.5, 18, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch68_guedel():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="GUEDEL'S STAGES OF ETHER ANESTHESIA, 1920 (TPD p815-816)")]
    cols = ((110, 108, "1. ANALGESIA", "#34d399"), (222, 108, "2. DELIRIUM", "#fbbf24"), (334, 356, "3. SURGICAL ANESTHESIA", "#38bdf8"), (694, 112, "4. PARALYSIS", "#f43f5e"))
    for x, w, t, c in cols:
        p.append(f'<rect x="{x}" y="48" width="{w}" height="386" rx="6" fill="{c}" fill-opacity=".1" stroke="{c}" stroke-width="1.8"/>' + _lines(x + w / 2, 72, [t], 14.5, 18, c, "middle"))
    p.append("".join(f'<path d="M{x} 84 V434" stroke="#38bdf8" stroke-opacity=".45" stroke-width="1.5"/>' for x in (423, 512, 601)) + "".join(_lines(378 + i * 89, 102, [f"plane {i + 1}"], 15, 18, "#bae6fd", "middle") for i in range(4)))
    p.append(_lines(14, 148, ["Breathing"], 15.5, 18, "#ffffff") + _lines(14, 228, ["Pupil"], 15.5, 18, "#ffffff") + _lines(14, 304, ["Signs"], 15.5, 18, "#ffffff"))
    wave = lambda x, n, w, a: f'<path d="M{x} 144 ' + " ".join(f'q{w / 4} {-a} {w / 2} 0 q{w / 4} {a} {w / 2} 0' for _ in range(n)) + '" fill="none" stroke="#ffffff" stroke-width="2.8"/>'
    p.append(wave(122, 3, 28, 26) + '<path d="M232 144 l8 -26 l7 44 l9 -30 l10 12 h22 l6 -28 l8 46 l8 -18 h8" fill="none" stroke="#ffffff" stroke-width="2.8"/>')
    p.append(wave(342, 3, 25, 32) + wave(431, 3, 25, 28) + wave(520, 3, 25, 18) + wave(609, 3, 25, 9) + '<path d="M702 144 H798" stroke="#ffffff" stroke-width="2.8"/>')
    for x, r in ((164, 8), (276, 15), (378, 7), (467, 8), (556, 13), (645, 17), (750, 21)):
        p.append(f'<circle cx="{x}" cy="222" r="25" fill="#7dd3fc" stroke="#e2e8f0" stroke-width="2"/><circle cx="{x}" cy="222" r="{r}" fill="#0b1329"/>')
    for x, r in ((164, ["awake,", "dream like,", "short", "procedures"]), (276, ["shouts,", "struggles,", "vomits: no", "stimulus"]), (378, ["eyeballs", "rove, then", "fix"]), (467, ["corneal and", "laryngeal", "reflex lost"]), (556, ["light", "reflex", "lost"]), (645, ["intercostals", "paralysed,", "belly", "breathing"]), (750, ["no pulse", "felt, flabby", "muscles,", "death"])):
        p.append(_lines(x, 290, r, 14.5, 24, "#e2e8f0", "middle"))
    p.append(_lines(276, 408, ["pass quickly"], 15, 18, "#fde68a", "middle") + _lines(512, 408, ["operate here"], 15, 18, "#bae6fd", "middle") + _lines(750, 408, ["never enter"], 15, 18, "#fecdd3", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch68_drugs():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="ANESTHETIC DRUGS AND WHY THIOPENTONE IS SHORT ACTING (TPD p816-818)")]
    p.append(_panel(20, 48, 400, 396, "CLASSIFICATION", "#38bdf8"))
    p.append(_box(36, 84, 368, 36, "#38bdf8", [("INHALATION", "#ffffff", True)], 16) + _lines(48, 146, ["Gas: nitrous oxide (MAC 105%)", "Liquids: ether, halothane, isoflurane,", "desflurane, sevoflurane"], 16, 25, "#e2e8f0"))
    p.append(_box(36, 214, 368, 36, "#f43f5e", [("INTRAVENOUS", "#ffffff", True)], 16))
    for i, (a, b) in enumerate((("Thiopentone", "3-5 mg/kg, 2.5%"), ("Propofol", "2 mg/kg, 1%"), ("Ketamine", "1-3 mg/kg, 5 IM"), ("Diazepam", "0.2-0.3 mg/kg"), ("Midazolam", "1-2.5 mg"), ("Fentanyl", "2-4 microgram/kg"))):
        p.append(_lines(48, 278 + i * 27, [a], 16, 20, "#ffffff") + _lines(396, 278 + i * 27, [b], 16, 20, "#fda4af", "end"))
    p.append(_panel(436, 48, 364, 396, "REDISTRIBUTION OF ONE DOSE", "#fbbf24"))
    p.append('<path d="M478 90 V330 H784" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M480 326 Q488 108 500 106 Q528 236 600 286 Q680 312 780 318" fill="none" stroke="#f43f5e" stroke-width="4"/><path d="M480 328 Q540 300 590 236 Q650 176 780 168" fill="none" stroke="#38bdf8" stroke-width="4"/><path d="M572 96 V330" stroke="#fde68a" stroke-width="2" stroke-dasharray="6,5"/>')
    p.append(_lines(522, 130, ["brain"], 16, 18, "#fda4af") + _lines(676, 156, ["muscle and fat"], 16, 18, "#bae6fd") + _lines(580, 108, ["wakes at 6-10 min"], 15.5, 18, "#fde68a") + _lines(630, 354, ["time (curves drawn for the idea only)"], 15, 18, "#cbd5e1", "middle"))
    p.append(_lines(454, 386, ["Asleep in 15 to 20 seconds", "The drug moves, it is not yet destroyed", "Escort needed for 12 hours"], 16, 25, "#e2e8f0"))
    return "".join(p) + '</svg>'


def _svg_ch69_infant():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="PATH OF A DRUG IN AN INFANT (TPD p820)")]
    p.append('<circle cx="410" cy="104" r="46" fill="#fcd5b5"/><circle cx="394" cy="100" r="4" fill="#0b1329"/><circle cx="426" cy="100" r="4" fill="#0b1329"/><path d="M398 120 Q410 130 422 120" fill="none" stroke="#0b1329" stroke-width="3"/><path d="M364 154 Q410 140 456 154 Q486 250 460 334 Q410 352 360 334 Q334 250 364 154 Z" fill="#fcd5b5"/><path d="M362 172 Q322 206 312 250 M458 172 Q498 206 508 250 M384 340 Q372 376 380 408 M436 340 Q448 376 440 408" fill="none" stroke="#fcd5b5" stroke-width="26" stroke-linecap="round"/>')
    p.append('<path d="M372 196 Q410 176 448 200 Q440 226 404 220 Q376 218 372 196 Z" fill="#9f1239"/><path d="M426 236 Q450 238 444 262 Q432 280 408 270 Q398 254 412 250 Q424 250 426 236 Z" fill="#f59e0b"/><path d="M376 290 h62 q10 10 0 18 h-58 q-10 8 0 16 h50" fill="none" stroke="#f59e0b" stroke-width="8" stroke-linecap="round"/><path d="M372 238 q-18 14 0 30 q12 -4 6 -15 q6 -11 -6 -15 Z" fill="#0369a1"/>')
    p.append(_box(20, 60, 262, 116, "#f43f5e", [("LIVER", "#ffffff", True), ("few enzymes", "#e2e8f0", False), ("drug broken down slowly", "#e2e8f0", False), ("high risk of toxicity", "#fecdd3", False)], 16))
    p.append(_box(20, 238, 262, 96, "#38bdf8", [("KIDNEY", "#ffffff", True), ("immature", "#e2e8f0", False), ("drug leaves slowly", "#bae6fd", False)], 16))
    p.append(_box(540, 60, 262, 136, "#fbbf24", [("STOMACH AND GUT", "#ffffff", True), ("low acid, slow emptying", "#e2e8f0", False), ("acidic drugs favored (penicillin)", "#e2e8f0", False), ("basic drugs delayed", "#e2e8f0", False), ("(benzodiazepines)", "#e2e8f0", False)], 15.5))
    p.append(_box(540, 238, 262, 96, "#fbbf24", [("LOW BILE ACIDS AND LIPASE", "#ffffff", True), ("less lipid soluble drug", "#e2e8f0", False), ("is absorbed", "#e2e8f0", False)], 15.5))
    p.append('<path d="M282 140 L376 200 M282 268 L364 254 M540 150 L446 248 M540 292 L444 300" stroke="#e2e8f0" stroke-width="1.8" stroke-dasharray="5,4" fill="none"/>')
    p.append(_box(20, 366, 262, 64, "#a78bfa", [("RESULT", "#ffffff", True), ("drug level stays high longer", "#e2e8f0", False)], 16) + _box(540, 366, 262, 64, "#34d399", [("NEONATE (TOP p535)", "#ffffff", True), ("lower antibiotic dose", "#e2e8f0", False)], 16))
    return "".join(p) + '</svg>'


def _svg_ch69_formulas():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="CHILD DOSE FORMULAS (TPD p821-822)")]
    p.append(_panel(20, 48, 400, 436, "FRACTION OF THE ADULT DOSE", "#38bdf8"))
    for i, (a, n, d, c) in enumerate((("Clark", "weight (lb)", "150", "#34d399"), ("Young", "age", "age + 12", "#fbbf24"), ("Cowling", "next birthday", "24", "#fbbf24"), ("Dilling", "age", "20", "#fbbf24"), ("Bastedo", "age + 3", "30", "#fbbf24"), ("Fried", "months", "150", "#fbbf24"), ("Surface area", "child BSA", "1.7", "#f43f5e"))):
        y = 108 + i * 50
        p.append(f'<circle cx="46" cy="{y - 5}" r="7" fill="{c}"/>' + _lines(64, y, [a], 16.5, 20, "#ffffff") + _lines(270, y - 10, [n], 16, 20, "#e2e8f0", "middle") + f'<path d="M206 {y - 4} H334" stroke="#94a3b8" stroke-width="1.8"/>' + _lines(270, y + 13, [d], 16, 20, "#e2e8f0", "middle"))
    p.append('<circle cx="46" cy="457" r="6" fill="#34d399"/><circle cx="146" cy="457" r="6" fill="#fbbf24"/><circle cx="226" cy="457" r="6" fill="#f43f5e"/>' + _lines(58, 462, ["weight"], 15, 18, "#cbd5e1") + _lines(158, 462, ["age"], 15, 18, "#cbd5e1") + _lines(238, 462, ["surface area"], 15, 18, "#cbd5e1"))
    p.append(_panel(436, 48, 364, 436, "ONE CHILD, ADULT DOSE 500 mg", "#fbbf24"))
    p.append(_lines(618, 98, ["6 years, 20 kg, 115 cm (example, extra)"], 15, 18, "#fde68a", "middle"))
    for i, (a, v, c) in enumerate((("Cowling", 146, "#fbbf24"), ("Clark", 147, "#34d399"), ("Dilling", 150, "#fbbf24"), ("Young", 167, "#fbbf24"), ("Augsberger", 200, "#34d399"), ("BSA", 235, "#f43f5e"))):
        y = 116 + i * 48
        p.append(_lines(452, y + 21, [a], 16, 18, "#ffffff") + f'<rect x="544" y="{y}" width="{v * 0.76:.0f}" height="30" rx="4" fill="{c}" fill-opacity=".75"/>' + _lines(552 + v * 0.76, y + 21, [f"{v} mg"], 15.5, 18, "#e2e8f0"))
    p.append(_lines(618, 432, ["BSA = kg^0.425 x cm^0.725 x 0.007184", "Surface rules give the larger dose"], 15.5, 26, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch69_pain():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="WHERE ANALGESICS ACT, AND THREE STEPS (TOP p533-534; TPD p822)")]
    p.append(_panel(20, 48, 440, 386, "FROM TOOTH TO BRAIN", "#38bdf8"))
    p.append('<path d="M74 300 Q70 262 104 268 Q122 276 140 268 Q174 262 170 300 Q168 330 158 344 Q152 396 142 396 Q132 394 128 356 Q122 346 116 356 Q112 394 102 396 Q92 396 86 344 Q76 330 74 300 Z" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/><path d="M106 296 Q122 304 138 296 Q144 324 134 336 Q130 366 136 386 M106 296 Q100 324 110 336 Q114 366 108 386" fill="none" stroke="#f43f5e" stroke-width="5"/><circle cx="104" cy="272" r="13" fill="#7c2d12"/>')
    p.append('<path d="M138 392 Q240 420 262 300 Q272 220 316 178" fill="none" stroke="#fbbf24" stroke-width="5"/><path d="M270 150 Q262 96 318 88 Q342 72 372 88 Q424 90 424 138 Q428 172 384 176 Q350 190 318 178 Q280 180 270 150 Z" fill="#fda4af" stroke="#e11d48" stroke-width="2"/><path d="M296 130 q16 -20 32 0 q16 20 32 0 q16 -20 34 0 M306 158 q18 -12 34 0 q18 10 38 -4" fill="none" stroke="#9f1239" stroke-width="2.5"/>')
    p.append(_box(36, 90, 212, 98, "#a78bfa", [("CENTRAL: narcotic", "#ffffff", True), ("morphine, codeine,", "#e2e8f0", False), ("pethidine", "#e2e8f0", False), ("severe pain", "#ddd6fe", False)], 15.5) + _arrow(248, 138, 268, 138, "#a78bfa"))
    p.append(_box(276, 268, 174, 118, "#34d399", [("PERIPHERAL", "#ffffff", True), ("NSAID, paracetamol", "#e2e8f0", False), ("block cyclooxygenase", "#e2e8f0", False), ("mild, moderate", "#a7f3d0", False), ("pain", "#a7f3d0", False)], 15.5) + _arrow(276, 326, 178, 326, "#34d399"))
    p.append(_lines(122, 250, ["inflamed tooth"], 15.5, 18, "#ffffff", "middle") + _lines(360, 418, ["yellow line: nerve"], 15, 18, "#fde68a", "middle"))
    p.append(_panel(476, 48, 324, 386, "THREE STEPS", "#fbbf24"))
    for i, (x, y, w, a, b, c) in enumerate(((492, 292, 292, "1. NSAID or paracetamol", "mild to moderate pain", "#34d399"), (532, 206, 252, "2. Both together", "greater effect than one", "#fbbf24"), (572, 120, 212, "3. Opioid added", "never alone as routine", "#f43f5e"))):
        p.append(_box(x, y, w, 76, c, [(a, "#ffffff", True), (b, "#e2e8f0", False)], 15.5))
    p.append(_lines(638, 398, ["By the clock for 36 to 48 hours", "No aspirin below 12 years"], 15.5, 23, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch69_need():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="DOES THIS CHILD NEED AN ANTIBIOTIC? (TPD p822, p824; TOP p536)")]
    p.append(_box(250, 46, 320, 58, "#94a3b8", [("CHILD WITH A DENTAL PROBLEM", "#ffffff", True), ("first: drain, open or extract", "#e2e8f0", False)], 16))
    for x, t, c, rows in ((20, "USUALLY NO", "#34d399", ["Pulpitis", "Apical periodontitis", "Draining sinus tract", "Localized swelling", "in the mouth", "Viral: herpetic", "gingivostomatitis"]), (286, "YES", "#f43f5e", ["Acute facial swelling:", "seven days", "Open fracture, joint injury:", "five days beyond", "improvement", "Heart at risk: dose", "before treatment"]), (552, "LOCAL, OR TEST FIRST", "#fbbf24", ["Avulsed tooth, open apex,", "dry under 60 minutes:", "on the root surface", "Facial laceration:", "topical agent", "Periodontal disease:", "culture first"])):
        p.append(_arrow(410 + (x - 286) * 0.35, 104, x + 124, 134, c) + _panel(x, 138, 248, 226, t, c) + _lines(x + 124, 186, rows, 16, 26, "#e2e8f0", "middle"))
    p.append(_box(20, 380, 780, 54, "#a78bfa", [("Antibiotics give the host defenses time. They do not replace drainage.", "#ffffff", True), ("Neonates need a lower dose. Wrong use, dose or duration breeds resistance.", "#e2e8f0", False)], 15.5))
    return "".join(p) + '</svg>'


def _svg_ch69_sites():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="WHERE ANTIBIOTICS ACT ON A BACTERIUM (TOP p538-539)")]
    p.append('<rect x="262" y="120" width="296" height="220" rx="106" fill="#1e3a5f" stroke="#f43f5e" stroke-width="10"/><rect x="274" y="132" width="272" height="196" rx="95" fill="none" stroke="#7dd3fc" stroke-width="2"/>')
    p.append('<path d="M340 268 q18 -30 36 0 q18 30 36 0 q18 -30 36 0 q18 30 36 0" fill="none" stroke="#a78bfa" stroke-width="5"/><path d="M340 268 q18 30 36 0 q18 -30 36 0 q18 30 36 0 q18 -30 36 0" fill="none" stroke="#c4b5fd" stroke-width="3"/>')
    p.append("".join(f'<circle cx="{x}" cy="{y}" r="11" fill="#fbbf24"/><circle cx="{x}" cy="{y + 13}" r="7" fill="#fde68a"/>' for x, y in ((456, 172), (490, 192), (440, 206))))
    p.append(_lines(322, 176, ["PABA", "to folic", "acid"], 15, 20, "#a7f3d0", "middle") + _lines(412, 312, ["DNA"], 15, 18, "#ddd6fe", "middle") + _lines(410, 100, ["CELL WALL"], 15.5, 18, "#fecdd3", "middle"))
    p.append(_box(20, 60, 224, 136, "#f43f5e", [("PENICILLINS, CEPHALEXIN", "#ffffff", True), ("wall fails, cell bursts", "#e2e8f0", False), ("amoxicillin 20-40", "#e2e8f0", False), ("cephalexin 50-100", "#e2e8f0", False), ("mg/kg/day", "#e2e8f0", False)], 15) + '<path d="M244 128 L298 146" stroke="#f43f5e" stroke-width="2.5"/>')
    p.append(_box(20, 262, 224, 116, "#34d399", [("COTRIMOXAZOLE", "#ffffff", True), ("blocks two steps", "#e2e8f0", False), ("8 mg TMP + 40 mg SMZ", "#e2e8f0", False), ("per kg, 2 doses", "#e2e8f0", False)], 15) + '<path d="M244 290 L300 224" stroke="#34d399" stroke-width="2.5"/>')
    p.append(_box(576, 60, 224, 116, "#fbbf24", [("ERYTHROMYCIN", "#ffffff", True), ("50S ribosome:", "#e2e8f0", False), ("no protein", "#e2e8f0", False), ("30-50 mg/kg/day", "#e2e8f0", False)], 15) + '<path d="M576 140 L504 184" stroke="#fbbf24" stroke-width="2.5"/>')
    p.append(_box(576, 262, 224, 116, "#a78bfa", [("METRONIDAZOLE", "#ffffff", True), ("anaerobes reduce it,", "#e2e8f0", False), ("it binds DNA", "#e2e8f0", False), ("5 mg/kg, 3 times a day", "#e2e8f0", False)], 15) + '<path d="M576 306 L488 272" stroke="#a78bfa" stroke-width="2.5"/>')
    p.append(_lines(410, 408, ["Tetracyclines only from 8 years; ciprofloxacin avoided below 18 years (TPD p823)", "Doses in the boxes are from TOP p538-539"], 15.5, 24, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch70_tree():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="THE HANDICAPPED CHILD: CLASSIFICATION (TPD p830; TOP p542-543)")]
    p.append(_box(290, 48, 240, 44, "#f43f5e", [("HANDICAPPED CHILD", "#ffffff", True)], 16))
    p.append(_arrow(340, 92, 210, 122, "#38bdf8") + _arrow(480, 92, 610, 122, "#fbbf24"))
    p.append(_box(30, 124, 370, 118, "#38bdf8", [("DEVELOPMENTALLY DISABLED", "#ffffff", True), ("mental retardation, Down's syndrome", "#e2e8f0", False), ("cerebral palsy, epilepsy, autism", "#e2e8f0", False), ("blindness, deafness", "#e2e8f0", False)], 16))
    p.append(_box(420, 124, 370, 118, "#fbbf24", [("MEDICALLY COMPROMISED", "#ffffff", True), ("heart disease, diabetes, asthma", "#e2e8f0", False), ("leukemia, anemia, hemophilia", "#e2e8f0", False), ("renal failure, AIDS", "#e2e8f0", False)], 16))
    for x, a, b, rows, c in ((30, "FRANK AND WINTER", "1974", ["8 groups:", "blind, deaf, epileptic,", "maladjusted, senile ..."], "#34d399"), (290, "AGERHOLM", "1975", ["Intrinsic: stays with", "the person", "Extrinsic: removable"], "#a78bfa"), (550, "NOWAK", "1976", ["9 groups:", "physical, mental,", "congenital, systemic ..."], "#f43f5e")):
        p.append(_box(x, 262, 240, 134, c, [(a, "#ffffff", True), (b, "#fde68a", True)] + [(r, "#e2e8f0", False) for r in rows], 16))
    p.append(_lines(410, 428, ["Disability: departure from the norm in performance", "Handicap: its social and environmental consequence (TPD p827)"], 15.5, 23, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch70_route():
    p = [_SVG_OPEN.format(w=820, h=430), _TITLE.format(x=410, t="ACCESSIBLE ROUTE FROM CAR TO CHAIR (TPD p829)")]
    p.append('<path d="M20 250 H190 L320 200 H470 L590 180 H800 V262 H20 Z" fill="#334155"/><path d="M20 250 H190 L320 200 H470 L590 180 H800" fill="none" stroke="#e2e8f0" stroke-width="3"/>')
    p.append('<rect x="34" y="206" width="124" height="28" rx="10" fill="#38bdf8"/><path d="M58 206 L76 184 H120 L136 206 Z" fill="#7dd3fc"/><circle cx="62" cy="238" r="12" fill="#0b1329" stroke="#e2e8f0" stroke-width="3"/><circle cx="130" cy="238" r="12" fill="#0b1329" stroke="#e2e8f0" stroke-width="3"/>')
    p.append('<g transform="translate(246,176)"><circle cx="0" cy="30" r="19" fill="none" stroke="#fbbf24" stroke-width="4"/><path d="M-14 -22 V8 H16 L24 34 H36" fill="none" stroke="#fbbf24" stroke-width="5"/><circle cx="0" cy="-34" r="10" fill="#fcd5b5"/><path d="M0 -22 V6 H20" fill="none" stroke="#fcd5b5" stroke-width="8" stroke-linecap="round"/></g>')
    p.append('<rect x="372" y="98" width="56" height="102" fill="#7c2d12" stroke="#fbbf24" stroke-width="3"/><circle cx="418" cy="152" r="4" fill="#fde68a"/>')
    p.append('<path d="M650 166 L716 156 L772 118" fill="none" stroke="#34d399" stroke-width="16" stroke-linecap="round"/><path d="M704 164 V180" stroke="#94a3b8" stroke-width="12"/><path d="M628 96 H676 L686 118" fill="none" stroke="#e2e8f0" stroke-width="4"/><circle cx="688" cy="124" r="10" fill="#fde68a"/>')
    for x, a, b, c in ((92, "PARKING", ["slope 1:50", "car 90 inches", "van 144 inches"], "#38bdf8"), (252, "WALKWAY", ["slope 1:12", "36 inches wide", "nonskid"], "#fbbf24"), (404, "DOOR", ["32 inches", "lever handle", "5 foot platform"], "#f43f5e"), (552, "INTERIOR RAMP", ["slope 1:20", "72 inches long", "hand rails"], "#a78bfa"), (716, "OPERATORY", ["8 x 10 feet", "door 32-36 inches", "movable chair"], "#34d399")):
        p.append(_lines(x, 290, [a], 15.5, 20, c, "middle") + _lines(x, 314, b, 15, 21, "#e2e8f0", "middle"))
    p.append(_lines(410, 404, ["Transfer: by self, partially assisted, or fully assisted (TPD p830)"], 15.5, 20, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch70_iq_down():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="IQ LEVELS AND THE FACE IN DOWN'S SYNDROME (TPD p834; TOP p545-547)")]
    p.append(_panel(20, 48, 370, 416, "IQ LEVELS", "#38bdf8"))
    p.append(_lines(196, 102, ["TPD"], 15.5, 18, "#7dd3fc", "middle") + _lines(268, 102, ["TOP"], 15.5, 18, "#fde68a", "middle"))
    for i, (a, b, c, d, col) in enumerate((("Borderline", "70-80", "70-79", "slow", "#34d399"), ("Mild", "55-70", "52-68", "educable", "#a3e635"), ("Moderate", "40-55", "36-51", "trainable", "#fbbf24"), ("Severe", "25-40", "20-35", "habits", "#fb923c"), ("Profound", "25", "19 down", "custody", "#f43f5e"))):
        y = 114 + i * 54
        p.append(f'<rect x="34" y="{y}" width="342" height="46" rx="7" fill="{col}" fill-opacity=".16" stroke="{col}" stroke-width="1.4"/>' + _lines(46, y + 29, [a], 16, 18, "#ffffff") + _lines(196, y + 29, [b], 16, 18, "#e2e8f0", "middle") + _lines(268, y + 29, [c], 16, 18, "#e2e8f0", "middle") + _lines(368, y + 29, [d], 14.5, 18, "#e2e8f0", "end"))
    p.append(_lines(205, 412, ["IQ = mental age / actual age x 100", "Down's: 95% trisomy 21,", "3% translocation, 2% mosaicism"], 15.5, 21, "#fde68a", "middle"))
    p.append(_panel(406, 48, 394, 416, "FACE IN DOWN'S SYNDROME", "#f43f5e"))
    p.append('<path d="M506 210 Q504 122 602 120 Q700 122 698 210 Q698 296 660 326 Q602 352 544 326 Q506 296 506 210 Z" fill="#fcd5b5" stroke="#b45309" stroke-width="2"/><path d="M506 210 Q504 112 602 110 Q700 112 698 210 Q684 156 602 154 Q520 156 506 210 Z" fill="#78350f"/><path d="M504 206 q-16 2 -10 24 q4 14 14 12 M700 206 q16 2 10 24 q-4 14 -14 12" fill="#fcd5b5" stroke="#b45309" stroke-width="2"/>')
    p.append('<path d="M534 212 Q556 188 582 218 Q556 226 534 212 Z M670 212 Q648 188 622 218 Q648 226 670 212 Z" fill="#ffffff" stroke="#78350f" stroke-width="2"/><circle cx="558" cy="211" r="9" fill="#0369a1"/><circle cx="646" cy="211" r="9" fill="#0369a1"/><circle cx="558" cy="211" r="4" fill="#0b1329"/><circle cx="646" cy="211" r="4" fill="#0b1329"/>' + "".join(f'<circle cx="{cx + dx}" cy="{211 + dy}" r="1.5" fill="#ffffff"/>' for cx in (558, 646) for dx, dy in ((6, 0), (-6, 0), (0, 6), (0, -6))) + '<path d="M584 226 q6 -14 -4 -22 M620 226 q-6 -14 4 -22" fill="none" stroke="#b45309" stroke-width="3"/>')
    p.append('<path d="M590 254 Q602 264 614 254" fill="none" stroke="#b45309" stroke-width="3"/><path d="M572 284 Q602 276 632 284 Q602 300 572 284 Z" fill="#7f1d1d"/><path d="M584 288 Q602 284 620 288 Q622 318 602 320 Q582 318 584 288 Z" fill="#fb7185" stroke="#9f1239" stroke-width="1.5"/><path d="M602 292 V312 M594 298 L602 302 L610 298" stroke="#9f1239" stroke-width="1.5" fill="none"/>')
    p.append('<path d="M486 178 L536 206 M722 174 L654 206 M724 248 L614 240 M488 304 L584 304" stroke="#e2e8f0" stroke-width="1.6" stroke-dasharray="4,3"/>')
    p.append(_lines(414, 132, ["oblique", "eyes,", "epicanthic", "fold"], 14.5, 17, "#e2e8f0") + _lines(792, 144, ["Brushfield's", "spots"], 14.5, 17, "#e2e8f0", "end") + _lines(792, 252, ["flat nasal", "bridge"], 14.5, 17, "#e2e8f0", "end") + _lines(416, 292, ["fissured", "protruding", "tongue"], 14.5, 17, "#e2e8f0"))
    p.append(_lines(603, 376, ["Small maxilla, class III tendency, open bite", "Missing 3rd molars, upper lateral incisors", "Low caries, severe periodontal disease", "Heart lesion in up to 50%"], 15.5, 23, "#fecdd3", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch70_palsy():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="CEREBRAL PALSY: SITE OF LESION AND TYPE (TPD p834-836; TOP p549-550)")]
    p.append('<path d="M258 224 Q236 118 344 84 Q440 54 524 100 Q596 144 566 236 Q546 276 480 272 Q440 290 404 272 Q340 292 300 262 Q264 252 258 224 Z" fill="#fda4af" stroke="#9f1239" stroke-width="3"/><path d="M290 150 q24 -26 46 0 q22 24 44 -2 q22 -24 44 2 q24 24 46 -2 q20 -20 44 4 M284 198 q22 -18 42 2 M500 196 q22 -20 46 0" fill="none" stroke="#9f1239" stroke-width="3"/>')
    p.append('<ellipse cx="416" cy="212" rx="44" ry="25" fill="#fbbf24" stroke="#92400e" stroke-width="2.5"/><path d="M474 272 Q554 256 562 306 Q540 348 482 332 Q458 302 474 272 Z" fill="#38bdf8" stroke="#075985" stroke-width="2.5"/><path d="M488 288 q30 -10 60 6 M484 304 q34 -8 66 6 M490 320 q26 -4 46 4" fill="none" stroke="#075985" stroke-width="2"/><path d="M418 278 Q438 330 430 382 H462 Q466 324 466 280 Z" fill="#fda4af" stroke="#9f1239" stroke-width="2.5"/>')
    p.append(_lines(416, 209, ["basal", "ganglia"], 14.5, 15, "#0b1329", "middle") + _lines(398, 114, ["CORTEX"], 16, 18, "#4c0519", "middle"))
    p.append(_box(16, 52, 222, 172, "#f43f5e", [("SPASTIC", "#ffffff", True), ("60-70% (TPD)", "#fecdd3", False), ("stiff, flexed limbs", "#e2e8f0", False), ("cigar-shaped tongue", "#e2e8f0", False), ("Class II division 2", "#ffffff", True), ("unilateral crossbite", "#e2e8f0", False)], 16) + '<path d="M238 126 L292 134" stroke="#f43f5e" stroke-width="3"/>')
    p.append(_box(16, 250, 222, 172, "#fbbf24", [("ATHETOID", "#ffffff", True), ("25% (TPD), 15% (TOP)", "#fde68a", False), ("slow writhing", "#e2e8f0", False), ("bruxism, open bite", "#e2e8f0", False), ("Class II division 1", "#ffffff", True), ("high narrow palate", "#e2e8f0", False)], 16) + '<path d="M238 316 L384 228" stroke="#fbbf24" stroke-width="3"/>')
    p.append(_box(606, 250, 198, 132, "#38bdf8", [("ATAXIC", "#ffffff", True), ("10% (TPD), 5% (TOP)", "#bae6fd", False), ("loss of balance", "#e2e8f0", False), ("staggering gait", "#e2e8f0", False)], 15.5) + '<path d="M606 310 L562 306" stroke="#38bdf8" stroke-width="3"/>')
    p.append(_box(606, 52, 198, 172, "#a78bfa", [("IN THE CHAIR", "#ffffff", True), ("treat in wheelchair", "#e2e8f0", False), ("hold the head", "#e2e8f0", False), ("back slightly raised", "#e2e8f0", False), ("no sudden stimulus", "#e2e8f0", False), ("rubber dam", "#e2e8f0", False)], 15.5))
    p.append(_lines(352, 400, ["cerebellum is blue"], 15, 18, "#7dd3fc", "middle") + _lines(410, 450, ["Reflexes that persist: asymmetric tonic neck, tonic labyrinthine, startle"], 15.5, 18, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch70_seizure():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="TONIC-CLONIC SEIZURE: TIME LINE AND RESPONSE (TOP p551-552)")]
    for x, w, a, b, c in ((20, 226, "TONIC", "10 to 30 seconds", "#f43f5e"), (256, 306, "CLONIC", "several minutes", "#fbbf24"), (572, 228, "AFTER", "deep sleep", "#34d399")):
        p.append(f'<rect x="{x}" y="50" width="{w}" height="190" rx="8" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-width="1.6"/>' + _lines(x + w / 2, 76, [a, b], 16, 21, "#ffffff", "middle"))
    p.append('<path d="M30 148 q3 -26 6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0 t6 0" fill="none" stroke="#fb7185" stroke-width="2.5"/><path d="M266 148 l10 -36 l10 72 l10 -36 h16 l10 -36 l10 72 l10 -36 h22 l10 -34 l10 68 l10 -34 h30 l10 -30 l10 60 l10 -30 h36 l8 -20 l8 40 l8 -20 h28" fill="none" stroke="#fbbf24" stroke-width="2.5"/><path d="M582 148 q30 -10 56 0 t56 0 t56 0 h38" fill="none" stroke="#34d399" stroke-width="2.5"/>')
    p.append(_lines(133, 200, ["rigid, breath stops,", "blue, pupils wide"], 15.5, 21, "#fecdd3", "middle") + _lines(409, 200, ["jerks, saliva, sweat,", "bladder and bowel empty"], 15.5, 21, "#fde68a", "middle") + _lines(686, 200, ["stupor,", "then sleep"], 15.5, 21, "#a7f3d0", "middle"))
    for i, (x, a, b, c) in enumerate(((20, "1. LAY FLAT", ["chair supine", "sharp things away"], "#f43f5e"), (220, "2. AIRWAY", ["suction, or turn", "head to the side"], "#fbbf24"), (420, "3. NOT STOPPING", ["diazepam slow IV,", "up to 10 mg; oxygen"], "#fbbf24"), (620, "4. STILL GOING", ["admit to", "hospital"], "#34d399"))):
        p.append(_box(x, 262, 180, 96, c, [(a, "#ffffff", True)] + [(r, "#e2e8f0", False) for r in b], 15.5))
        if i: p.append(_arrow(x - 20, 310, x - 1, 310, "#e2e8f0"))
    p.append(_lines(410, 390, ["Avoid phenothiazines and IV local anesthetics. Prefer fixed appliances.", "Dilantin sodium: fibrous gingival hyperplasia"], 15.5, 24, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch70_autism():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="AUTISM: RED FLAGS AND CHAIRSIDE LADDER (TPD p838-839; TOP p561)")]
    p.append(_panel(20, 48, 780, 176, "RED FLAGS BY AGE", "#f43f5e"))
    p.append('<path d="M60 116 H770" stroke="#94a3b8" stroke-width="4"/>')
    for x, a, b in ((130, "ANY TIME", ["resists cuddling,", "seems deaf,", "ignores own name"]), (330, "12 MONTHS", ["no babble,", "no gesture,", "no eye contact"]), (530, "16 MONTHS", ["no single", "word"]), (700, "24 MONTHS", ["no 2-word", "phrase"])):
        p.append(f'<circle cx="{x}" cy="116" r="10" fill="#f43f5e" stroke="#ffffff" stroke-width="2"/>' + _lines(x, 100, [a], 15.5, 18, "#ffffff", "middle") + _lines(x, 152, b, 15.5, 21, "#e2e8f0", "middle"))
    steps = (("Tour, toy from home", "#34d399"), ("Sits alone in the chair", "#34d399"), ("Exam with fingers only", "#a3e635"), ("Praise: sweet, then hug", "#fbbf24"), ("Papoose board", "#fb923c"), ("Sedation or GA", "#f43f5e"))
    for i, (t, c) in enumerate(steps):
        x, y = 20 + i * 98, 394 - i * 30
        p.append(_box(x, y, 262, 28, c, [(t, "#ffffff", True)], 15.5))
    p.append(_lines(26, 256, ["LADDER OF CARE"], 16, 20, "#fda4af") + _lines(26, 280, ["same room, same staff,", "same order each time"], 15.5, 21, "#e2e8f0"))
    p.append(_lines(796, 350, ["No autism-specific oral lesion.", "Look for caries, bruxism,", "pouching and self-injury."], 15.5, 23, "#fde68a", "end"))
    return "".join(p) + '</svg>'


def _svg_ch70_ear():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="HEARING LOSS: SITE AND LEVEL (TPD p841-842)")]
    p.append(_panel(20, 48, 470, 406, "WHERE IS THE FAULT?", "#38bdf8"))
    p.append('<rect x="34" y="84" width="264" height="232" rx="8" fill="#fbbf24" fill-opacity=".12"/><rect x="302" y="84" width="174" height="232" rx="8" fill="#a78bfa" fill-opacity=".14"/>')
    p.append('<path d="M92 136 Q46 140 50 206 Q54 262 92 276 Q112 272 104 250 Q98 238 116 224 H214 V188 H116 Q104 176 112 158 Q112 138 92 136 Z" fill="#fcd5b5" stroke="#b45309" stroke-width="2.5"/><path d="M84 160 Q68 172 70 206 Q72 232 86 246" fill="none" stroke="#b45309" stroke-width="2.5"/>')
    p.append('<path d="M216 178 Q206 206 218 236" fill="none" stroke="#f43f5e" stroke-width="6"/><path d="M220 206 L240 180 L252 206 L270 194 L294 206" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append('<path d="M306 214 Q304 180 340 178 Q380 180 378 216 Q374 246 344 244 Q322 240 324 216 Q328 200 344 202 Q358 206 352 220" fill="none" stroke="#c4b5fd" stroke-width="13" stroke-linecap="round"/><path d="M322 176 q-10 -44 18 -44 q26 4 12 44" fill="none" stroke="#c4b5fd" stroke-width="7"/><path d="M380 214 Q420 220 466 196" fill="none" stroke="#fde68a" stroke-width="8"/>')
    p.append(_lines(80, 304, ["outer ear"], 15, 18, "#fde68a", "middle") + _lines(206, 262, ["eardrum"], 15, 18, "#fecdd3", "middle") + _lines(256, 166, ["ossicles"], 15, 18, "#ffffff", "middle") + _lines(346, 278, ["cochlea"], 15, 18, "#ddd6fe", "middle") + _lines(432, 236, ["to brain"], 15, 18, "#fde68a", "middle"))
    p.append(_lines(166, 112, ["CONDUCTIVE"], 16, 20, "#fbbf24", "middle") + _lines(389, 112, ["SENSORINEURAL"], 16, 20, "#c4b5fd", "middle"))
    p.append(_lines(255, 348, ["Blind child: voice before touch; feel, taste, smell", "Blindness: 20/200 or a 20 degree field (TPD p839)", "Deaf child: face, no mask, no shouting", "Hearing aid adjusted before the handpiece"], 15.5, 25, "#e2e8f0", "middle"))
    p.append(_panel(506, 48, 294, 406, "ISO LEVEL (dB)", "#f43f5e"))
    for i, (a, b, c, col) in enumerate((("> 90", "Extreme", "no speech understood", "#f43f5e"), ("> 70", "Severe", "shouts at 1 foot", "#fb923c"), ("> 55", "Marked", "loud speech hard, 3 feet", "#fbbf24"), ("> 40", "Mild-moderate", "normal speech, 3 feet", "#a3e635"), ("> 25", "Slight", "faint speech is hard", "#34d399"), ("0", "Insignificant", "little or no difficulty", "#38bdf8"))):
        y = 84 + i * 60
        p.append(f'<rect x="518" y="{y}" width="270" height="53" rx="7" fill="{col}" fill-opacity=".15" stroke="{col}" stroke-width="1.4"/>' + _lines(550, y + 33, [a], 16, 18, "#ffffff", "middle") + _lines(586, y + 22, [b], 16, 18, "#ffffff") + _lines(586, y + 43, [c], 15, 18, "#e2e8f0"))
    return "".join(p) + '</svg>'


def _svg_ch70_heart():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="TWO SHUNTS AND THE PROPHYLAXIS DOSE (TOP p554; TPD p843)")]
    for x, t, c, rows, a in ((20, "ACYANOTIC: LEFT TO RIGHT", "#f43f5e", ["septal defects", "failure, murmur, large heart"], 0), (416, "CYANOTIC: RIGHT TO LEFT", "#38bdf8", ["tetralogy of Fallot", "blue, clubbed fingers"], 1)):
        p.append(_panel(x, 48, 384, 236, t, c))
        cx = x + 192
        p.append(f'<path d="M{cx} 238 Q{cx - 108} 192 {cx - 92} 128 Q{cx - 72} 88 {cx - 6} 104 V238 Z" fill="#1d4ed8" stroke="#93c5fd" stroke-width="2"/><path d="M{cx} 238 Q{cx + 108} 192 {cx + 92} 128 Q{cx + 72} 88 {cx + 6} 104 V238 Z" fill="#b91c1c" stroke="#fca5a5" stroke-width="2"/><path d="M{cx} 104 V158 M{cx} 188 V238" stroke="#fde68a" stroke-width="9"/>')
        p.append(_arrow(cx + 50, 173, cx - 50, 173, "#ffffff") if not a else _arrow(cx - 50, 173, cx + 50, 173, "#ffffff"))
        p.append(_lines(cx - 54, 140, ["RIGHT"], 15, 18, "#ffffff", "middle") + _lines(cx + 54, 140, ["LEFT"], 15, 18, "#ffffff", "middle") + _lines(cx, 258, rows, 15.5, 19, "#e2e8f0", "middle"))
    p.append(_panel(20, 298, 460, 166, "ONE DOSE, 30 TO 60 MINUTES BEFORE", "#fbbf24"))
    for i, (a, b, c) in enumerate((("Amoxicillin", "50 mg/kg", "2 g"), ("Clindamycin", "20 mg/kg", "600 mg"), ("Azithromycin", "15 mg/kg", "500 mg"))):
        p.append(_lines(40, 380 + i * 30, [a], 16.5, 20, "#ffffff") + _lines(250, 380 + i * 30, [b], 16.5, 20, "#a7f3d0", "middle") + _lines(400, 380 + i * 30, [c], 16.5, 20, "#e2e8f0", "middle"))
    p.append(_lines(250, 350, ["CHILD"], 15, 20, "#34d399", "middle") + _lines(400, 350, ["ADULT"], 15, 20, "#94a3b8", "middle"))
    p.append(_box(496, 298, 304, 166, "#34d399", [("COVER", "#ffffff", True), ("extraction, scaling, implant,", "#e2e8f0", False), ("intraligamentary injection", "#e2e8f0", False), ("NO COVER", "#ffffff", True), ("rubber dam, impression,", "#e2e8f0", False), ("radiograph, filling", "#e2e8f0", False)], 15.5))
    return "".join(p) + '</svg>'


def _svg_ch70_comas():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="TOO LITTLE OR TOO MUCH SUGAR? (TOP p558-559)")]
    for x, t, c, col, rows in ((20, "HYPOGLYCEMIA", "#fbbf24", "#fde2c8", [("Glucose", "40 mg/dl or less"), ("Onset", "quick"), ("Skin", "sweaty"), ("Pulse", "strong, bounding"), ("First", "juice, candy"), ("Then", "glucagon 1 mg IM")]), (416, "HYPERGLYCEMIA", "#38bdf8", "#f3b8a5", [("Glucose", "300-600 mg/dl"), ("Onset", "slow"), ("Skin", "dry"), ("Pulse", "weak"), ("Breath", "Kussmaul, acetone"), ("First", "oxygen, IV fluid")])):
        p.append(_panel(x, 48, 384, 330, t, c))
        cx = x + 74
        p.append(f'<circle cx="{cx}" cy="146" r="42" fill="{col}"/><path d="M{cx - 42} 138 Q{cx} 82 {cx + 42} 138 Q{cx} 112 {cx - 42} 138 Z" fill="#78350f"/><path d="M{cx - 38} 206 Q{cx} 184 {cx + 38} 206 L{cx + 42} 330 H{cx - 42} Z" fill="{c}" fill-opacity=".7"/><path d="M{cx - 22} 146 h14 M{cx + 8} 146 h14" stroke="#0b1329" stroke-width="3.5"/>')
        p.append((f'<path d="M{cx - 8} 170 h16" stroke="#0b1329" stroke-width="3"/>' + "".join(f'<path d="M{cx + dx} {y} q-5 9 0 12 q5 -3 0 -12 Z" fill="#38bdf8"/>' for dx, y in ((-30, 156), (30, 158), (-14, 120), (16, 122), (38, 132)))) if x == 20 else f'<ellipse cx="{cx}" cy="170" rx="9" ry="7" fill="#7f1d1d"/><path d="M{cx + 14} 176 q18 4 30 -4 M{cx + 12} 184 q20 8 34 2" fill="none" stroke="#cbd5e1" stroke-width="2.5"/>')
        for i, (a, b) in enumerate(rows):
            p.append(_lines(x + 140, 112 + i * 45, [a], 15.5, 18, "#fda4af") + _lines(x + 214, 112 + i * 45, [b], 16, 18, "#ffffff"))
    p.append(_box(20, 394, 780, 58, "#34d399", [("IN DOUBT: TREAT AS HYPOGLYCEMIA", "#ffffff", True), ("A little sugar does no harm in hyperglycemia. Low sugar can kill.", "#e2e8f0", False)], 16))
    return "".join(p) + '</svg>'


def _svg_ch70_renal():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="RENAL JAW AND THREE CHAIR RULES (TOP p560, p572-573)")]
    p.append(_panel(20, 48, 470, 396, "RADIOGRAPH: NORMAL AND RENAL FAILURE", "#38bdf8"))
    p.append('<rect x="36" y="180" width="210" height="200" fill="#64748b"/><rect x="264" y="180" width="210" height="200" fill="#334155"/>')
    p.append("".join(f'<path d="M{x} {y} l9 7" stroke="#94a3b8" stroke-width="2"/>' for x in range(44, 240, 24) for y in range(196, 376, 28)))
    tooth = 'M{a} 170 Q{b} 92 {c} 96 Q{d} 92 {e} 170 Q{f} 280 {c} 346 Q{g} 280 {a} 170 Z'
    for c, renal in ((141, 0), (340, 1)):
        path = tooth.format(a=c - 42, b=c - 42, c=c, d=c + 42, e=c + 42, f=c + 34, g=c - 34)
        if not renal: p.append(f'<path d="{path}" fill="none" stroke="#ffffff" stroke-width="18"/><path d="{path}" fill="none" stroke="#0b1329" stroke-width="11"/><rect x="{c - 60}" y="80" width="120" height="98" fill="#101a33"/>')
        p.append(f'<path d="{path}" fill="#e2e8f0"/><path d="M{c} {126 if not renal else 134} Q{c - (14 if not renal else 4)} 170 {c} 332 Q{c + (14 if not renal else 4)} 170 {c} {126 if not renal else 134} Z" fill="#475569"/>')
    p.append('<ellipse cx="424" cy="306" rx="38" ry="44" fill="#0b1329" stroke="#fb923c" stroke-width="2" stroke-dasharray="5,4"/>')
    p.append(_lines(141, 404, ["white lamina dura", "wide pulp"], 15.5, 21, "#e2e8f0", "middle") + _lines(369, 404, ["lamina dura lost, narrow pulp", "brown tumor (dashed)"], 15.5, 21, "#fdba74", "middle"))
    for y, a, rows, c in ((48, "CYSTIC FIBROSIS", ["Sit upright", "Low caries, tetracycline stain", "Sedation is risky"], "#34d399"), (182, "ASTHMA", ["Upright, inhaler on the tray", "No aspirin or NSAID", "Nitrous oxide suits best"], "#fbbf24"), (316, "RENAL FAILURE", ["1 day after dialysis", "Check bleeding time", "Antibiotic, hepatitis care"], "#f43f5e")):
        p.append(_box(506, y, 294, 128, c, [(a, "#ffffff", True)] + [(r, "#e2e8f0", False) for r in rows], 16))
    return "".join(p) + '</svg>'


def _svg_ch70_blood():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="PLATELET LADDER AND RED CELLS (TPD p845; TOP p557, p562-566)")]
    p.append(_panel(20, 48, 430, 406, "PLATELETS PER mm3", "#f43f5e"))
    for i, (n, a, b, w, c) in enumerate((("100,000", "Most dental", "procedures", 390, "#34d399"), ("50,000", "Routine care,", "injections", 330, "#fbbf24"), ("20,000", "Below this: transfuse", "before treatment", 330, "#fb923c"), ("10,000", "Below this: transfuse", "even without treatment", 330, "#f43f5e"))):
        y = 84 + i * 72
        p.append(f'<rect x="36" y="{y}" width="398" height="62" rx="8" fill="{c}" fill-opacity=".15" stroke="{c}" stroke-width="1.6"/>' + _lines(88, y + 38, [n], 18, 20, "#ffffff", "middle") + _lines(156, y + 27, [a, b], 16, 21, "#e2e8f0"))
    p.append(_lines(235, 396, ["Granulocytes under 1000: delay elective work", "Leukemia: infection causes 80% of deaths", "No pulp therapy in primary teeth"], 15.5, 23, "#fde68a", "middle"))
    p.append(_panel(466, 48, 334, 406, "RED CELLS", "#38bdf8"))
    p.append('<circle cx="522" cy="112" r="17" fill="#fda4af" stroke="#e11d48" stroke-width="2"/><circle cx="522" cy="112" r="9" fill="#fecdd3"/><ellipse cx="522" cy="188" rx="34" ry="30" fill="#e11d48" stroke="#fda4af" stroke-width="2"/><path d="M492 280 Q520 226 554 270 Q520 252 492 280 Z" fill="#e11d48" stroke="#fda4af" stroke-width="2"/>')
    p.append('<path d="M488 380 Q486 330 526 328 Q566 330 562 380 Z" fill="#e2e8f0"/>' + "".join(f'<path d="M{526 + 38 * a:.0f} {372 - 42 * b:.0f} l{14 * a:.0f} {-14 * b:.0f}" stroke="#e2e8f0" stroke-width="2.5"/>' for a, b in ((-0.94, 0.34), (-0.77, 0.64), (-0.5, 0.87), (-0.17, 0.98), (0.17, 0.98), (0.5, 0.87), (0.77, 0.64), (0.94, 0.34))))
    for y, a, b in ((104, "Small, pale", ["iron deficiency"]), (178, "Large", ["vitamin B12, folate", "beefy red tongue"]), (258, "Sickle", ["low oxygen crisis", "dense lamina dura"]), (346, "Hair-on-end skull", ["thalassemia:", "chipmunk facies"])):
        p.append(_lines(584, y, [a], 16, 20, "#ffffff") + _lines(584, y + 21, b, 15.5, 20, "#e2e8f0"))
    return "".join(p) + '</svg>'


def _svg_ch70_factor():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="HEMOPHILIA: FACTOR LEVEL AND THE SOCKET (TPD p846; TOP p566-568)")]
    p.append(_panel(20, 48, 400, 406, "FACTOR LEVEL (PERCENT)", "#38bdf8"))
    p.append('<rect x="118" y="88" width="34" height="330" rx="6" fill="#0b1329" stroke="#94a3b8" stroke-width="2"/>')
    for y, h, c in ((388, 30, "#f43f5e"), (356, 32, "#fb923c"), (270, 86, "#fbbf24"), (238, 32, "#a3e635"), (170, 68, "#34d399"), (88, 82, "#10b981")):
        p.append(f'<rect x="120" y="{y}" width="30" height="{h}" fill="{c}" fill-opacity=".8"/>')
    for y, a in ((96, "100"), (175, "80"), (243, "40"), (275, "35"), (361, "5"), (393, "1")):
        p.append(_lines(108, y, [a], 16, 18, "#ffffff", "end"))
    for y, a, b in ((116, "80 to 100", "major surgery"), (224, "40: block injection", "and minor bleeding"), (290, "30 to 40", "simple extraction"), (346, "5 to 35: mild", ""), (378, "1 to 5: moderate", ""), (408, "below 1: severe", "")):
        p.append(_lines(166, y, [a], 16, 18, "#ffffff") + (_lines(166, y + 20, [b], 15.5, 18, "#e2e8f0") if b else ""))
    p.append(_lines(220, 440, ["PDL and infiltration: no factor needed"], 15.5, 18, "#fde68a", "middle"))
    p.append(_panel(436, 48, 364, 262, "PACKED SOCKET", "#f43f5e"))
    p.append('<path d="M450 196 Q500 172 540 186 V292 H450 Z M660 186 Q724 172 786 196 V292 H660 Z" fill="#fda4af"/><path d="M450 214 Q500 196 526 204 L548 292 H450 Z M674 204 Q724 196 786 214 V292 H652 Z" fill="#fde68a"/><path d="M536 192 Q550 292 600 294 Q650 292 664 192 Z" fill="#f5f5f4" stroke="#94a3b8" stroke-width="2"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#d6d3d1"/>' for x, y in ((570, 224), (596, 214), (624, 226), (580, 252), (610, 250), (600, 274))) + '<path d="M528 180 Q600 194 672 180 V190 Q600 204 528 190 Z" fill="#f59e0b"/><path d="M516 158 Q600 172 684 158 V174 Q600 190 516 174 Z" fill="#c4b5fd"/><rect x="540" y="112" width="120" height="44" rx="8" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>')
    p.append(_lines(600, 140, ["gauze"], 15.5, 18, "#0b1329", "middle") + _lines(500, 128, ["pressure"], 15, 18, "#e2e8f0", "middle") + _lines(692, 142, ["Stomadhesive"], 15, 18, "#ddd6fe") + _lines(498, 240, ["bone"], 15, 18, "#78350f", "middle") + _lines(724, 248, ["bone"], 15, 18, "#78350f", "middle") + _lines(600, 240, ["Gelfoam"], 15.5, 18, "#0b1329", "middle") + _lines(694, 172, ["thrombin"], 15, 18, "#fcd34d"))
    p.append(_box(436, 324, 364, 130, "#34d399", [("AMINOCAPROIC ACID (CHILD)", "#ffffff", True), ("100-200 mg/kg first", "#e2e8f0", False), ("then 50-100 mg/kg every 6 hours", "#e2e8f0", False), ("for 5 to 7 days", "#e2e8f0", False), ("Pulpotomy rather than extraction", "#fde68a", False)], 16))
    return "".join(p) + '</svg>'


def _svg_ch70_hiv():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="HIV: ENTRY INTO THE CELL AND MOUTH MAP (TOP p574-577)")]
    p.append(_panel(20, 48, 420, 416, "ENTRY", "#38bdf8"))
    p.append("".join(f'<path d="M{110 + 40 * a:.0f} {150 + 40 * b:.0f} L{110 + 58 * a:.0f} {150 + 58 * b:.0f}" stroke="#fbbf24" stroke-width="5"/><circle cx="{110 + 60 * a:.0f}" cy="{150 + 60 * b:.0f}" r="6" fill="#fbbf24"/>' for a, b in ((1, 0), (.71, .71), (0, 1), (-.71, .71), (-1, 0), (-.71, -.71), (0, -1), (.71, -.71))) + '<circle cx="110" cy="150" r="42" fill="#7f1d1d" stroke="#fca5a5" stroke-width="2.5"/><path d="M86 142 q8 -14 16 0 t16 0 t16 0 M86 162 q8 -14 16 0 t16 0 t16 0" fill="none" stroke="#fde68a" stroke-width="3"/>')
    p.append('<path d="M206 94 Q430 74 426 240 Q426 400 226 392 Q188 384 192 240 Q186 110 206 94 Z" fill="#1e3a5f" stroke="#7dd3fc" stroke-width="3"/><path d="M178 142 h16 M178 158 h16 M180 142 v16" stroke="#34d399" stroke-width="5" fill="none"/><ellipse cx="318" cy="316" rx="76" ry="50" fill="#312e81" stroke="#a78bfa" stroke-width="2.5"/>')
    p.append(_lines(110, 236, ["GP120"], 15.5, 18, "#fde68a", "middle") + _lines(216, 156, ["CD4"], 16, 18, "#34d399") + _lines(288, 124, ["T4 lymphocyte"], 16, 18, "#bae6fd", "middle"))
    p.append(_lines(310, 176, ["viral RNA"], 16, 18, "#ffffff", "middle") + _arrow(310, 184, 310, 212, "#fbbf24") + _lines(310, 230, ["RNA-DNA hybrid"], 16, 18, "#ffffff", "middle") + _arrow(310, 238, 310, 280, "#fbbf24") + _lines(318, 312, ["provirus", "in the nucleus"], 15.5, 20, "#ffffff", "middle") + _lines(220, 206, ["reverse", ], 14.5, 18, "#fde68a") + _lines(326, 206, ["transcriptase"], 14.5, 18, "#fde68a"))
    p.append(_lines(100, 276, ["1. dock", "2. fuse", "3. copy", "4. bud", "5. cell dies"], 16, 24, "#e2e8f0", "middle") + _lines(230, 420, ["Child: B cells fail first, faster course", "Kills HIV: 121 C for 15 minutes"], 15.5, 23, "#fde68a", "middle"))
    p.append(_panel(456, 48, 344, 416, "MOUTH MAP", "#f43f5e"))
    p.append('<path d="M508 214 Q560 160 628 178 Q696 160 748 214 Q700 304 628 306 Q556 304 508 214 Z" fill="#e11d48"/><path d="M528 214 Q628 180 728 214 Q690 284 628 286 Q566 284 528 214 Z" fill="#4c0519"/>' + "".join(f'<rect x="{x}" y="{200 - abs(628 - x - 11) * -0.06:.0f}" width="21" height="20" rx="4" fill="#f8fafc"/>' for x in range(562, 692, 22)) + '<path d="M560 201 Q628 184 696 201" fill="none" stroke="#ff2d55" stroke-width="6"/><path d="M570 262 Q572 232 628 232 Q684 232 686 262 Q664 284 628 284 Q592 284 570 262 Z" fill="#fb7185"/><path d="M576 266 l3 -20 M583 272 l3 -24 M680 266 l-3 -20 M673 272 l-3 -24" stroke="#ffffff" stroke-width="3"/><path d="M506 214 l-12 -6 M506 214 l-12 8" stroke="#fde68a" stroke-width="4"/>')
    p.append('<path d="M604 118 L616 192 M500 126 L500 208 M700 330 L682 268 M536 330 L528 246" stroke="#e2e8f0" stroke-width="1.6" stroke-dasharray="4,3"/><circle cx="522" cy="240" r="5" fill="#fef08a"/><circle cx="531" cy="246" r="4" fill="#fef08a"/>')
    p.append(_lines(468, 98, ["angular", "cheilitis"], 15, 18, "#fde68a") + _lines(570, 98, ["red gingival band, 2-3 mm,", "no response to scaling"], 15, 18, "#fecdd3") + _lines(520, 350, ["herpes", "simplex"], 15, 18, "#e2e8f0", "middle") + _lines(696, 350, ["hairy leukoplakia (EBV),", "tongue border"], 15, 18, "#e2e8f0", "middle"))
    p.append(_lines(628, 402, ["Parotid: firm, painless swelling", "Candidiasis: nystatin, fluconazole", "Rapid bone loss without pockets: NUP"], 15.5, 23, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch71_palate():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="DEVELOPMENT OF THE PALATE, FRONTAL SECTIONS (TPD p852; TOP p581)")]
    for i, (t, c, rows) in enumerate((("7TH WEEK", "#f43f5e", ["shelves vertical,", "tongue fills the cavity"]), ("8TH WEEK", "#fbbf24", ["tongue drops,", "shelves horizontal"]), ("12TH WEEK", "#34d399", ["shelves and septum", "fused"]))):
        x = 20 + i * 264
        cx = x + 126
        p.append(_panel(x, 48, 252, 318, t, c))
        p.append(f'<path d="M{cx - 104} 100 Q{cx} 72 {cx + 104} 100 V270 Q{cx} 312 {cx - 104} 270 Z" fill="#fda4af" stroke="#9f1239" stroke-width="2"/><path d="M{cx - 70} 116 Q{cx} 96 {cx + 70} 116 V250 Q{cx} 280 {cx - 70} 250 Z" fill="#0b1329"/>')
        sep = (150, 172, 204)[i]
        p.append(f'<path d="M{cx - 7} 104 H{cx + 7} V{sep} H{cx - 7} Z" fill="#fda4af"/>')
        if i == 0:
            p.append(f'<path d="M{cx - 72} 168 Q{cx - 44} 172 {cx - 42} 236 Q{cx - 54} 246 {cx - 60} 232 L{cx - 72} 204 Z M{cx + 72} 168 Q{cx + 44} 172 {cx + 42} 236 Q{cx + 54} 246 {cx + 60} 232 L{cx + 72} 204 Z" fill="#fbbf24"/><path d="M{cx - 34} 262 V188 Q{cx} 142 {cx + 34} 188 V262 Q{cx} 272 {cx - 34} 262 Z" fill="#e11d48"/>')
        elif i == 1:
            p.append(f'<path d="M{cx - 72} 178 L{cx - 12} 182 Q{cx - 6} 190 {cx - 12} 198 L{cx - 72} 206 Z M{cx + 72} 178 L{cx + 12} 182 Q{cx + 6} 190 {cx + 12} 198 L{cx + 72} 206 Z" fill="#fbbf24"/><path d="M{cx - 54} 260 Q{cx - 46} 216 {cx} 214 Q{cx + 46} 216 {cx + 54} 260 Q{cx} 274 {cx - 54} 260 Z" fill="#e11d48"/>')
        else:
            p.append(f'<path d="M{cx - 72} 178 L{cx} 184 L{cx + 72} 178 V206 L{cx} 202 L{cx - 72} 206 Z" fill="#fbbf24"/><path d="M{cx - 54} 260 Q{cx - 46} 218 {cx} 216 Q{cx + 46} 218 {cx + 54} 260 Q{cx} 274 {cx - 54} 260 Z" fill="#e11d48"/>')
        p.append(_lines(cx, 248, ["tongue"], 15, 18, "#ffffff", "middle") + _lines(cx, 328, rows, 15.5, 21, "#e2e8f0", "middle"))
    p.append(_lines(410, 394, ["Yellow: palatal shelves of the maxillary process. Center: nasal septum.", "Fusion runs from the incisive foramen to the uvula, one week later in girls."], 15.5, 24, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch71_theories():
    p = [_SVG_OPEN.format(w=820, h=460), _TITLE.format(x=410, t="TWO THEORIES OF CLEFT LIP (TPD p850-851; TOP p581-582)")]
    p.append(_panel(20, 48, 384, 234, "DURSY-HIS: PROCESSES DO NOT FUSE", "#f43f5e"))
    p.append('<path d="M40 110 Q130 92 182 128 Q196 164 182 200 Q130 222 40 206 Z" fill="#fda4af" stroke="#9f1239" stroke-width="2.5"/><path d="M384 110 Q294 92 242 128 Q228 164 242 200 Q294 222 384 206 Z" fill="#fbbf24" stroke="#92400e" stroke-width="2.5"/>')
    p.append(_lines(112, 156, ["median nasal", "process"], 16, 20, "#4c0519", "middle") + _lines(312, 156, ["maxillary", "process"], 16, 20, "#451a03", "middle") + _lines(212, 170, ["gap"], 15.5, 18, "#ffffff", "middle") + _lines(212, 252, ["the two never meet"], 16, 20, "#e2e8f0", "middle"))
    p.append(_panel(416, 48, 384, 234, "VEAU: NO MESODERM BETWEEN LAYERS", "#38bdf8"))
    p.append('<rect x="436" y="112" width="344" height="92" rx="10" fill="#e2e8f0"/><rect x="436" y="124" width="122" height="68" fill="#f97316"/><rect x="658" y="124" width="122" height="68" fill="#f97316"/><rect x="558" y="124" width="100" height="68" fill="#0b1329"/><path d="M598 106 l10 24 l-8 12 M620 210 l-10 -22 l8 -12" stroke="#f43f5e" stroke-width="4" fill="none"/>')
    p.append(_lines(497, 163, ["mesoderm"], 16, 20, "#431407", "middle") + _lines(719, 163, ["mesoderm"], 16, 20, "#431407", "middle") + _lines(608, 163, ["empty"], 15.5, 18, "#fecdd3", "middle") + _lines(608, 232, ["unsupported epithelial membrane", "breaks down"], 16, 21, "#e2e8f0", "middle"))
    p.append(_lines(30, 316, ["Type of cleft (TOP p582)"], 16, 20, "#fda4af"))
    for x, w, t, c in ((30, 190, "lip 25%", "#f43f5e"), (220, 380, "lip and palate 50%", "#a78bfa"), (600, 190, "palate 25%", "#38bdf8")):
        p.append(f'<rect x="{x}" y="328" width="{w}" height="36" fill="{c}" fill-opacity=".45" stroke="{c}" stroke-width="1.5"/>' + _lines(x + w / 2, 352, [t], 16, 20, "#ffffff", "middle"))
    p.append(_lines(410, 392, ["Lip: boys. Palate alone: girls. Unilateral and left side are commoner.", "Causes: heredity, rubella, thalidomide, low folic acid and vitamin A", "One affected child: next child 2 to 5% (TPD p867)"], 15.5, 23, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch71_classes():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="VEAU'S GROUPS AND THE STRIPED Y (TPD p854-855; TOP p583, p586)")]
    p.append(_panel(20, 48, 470, 406, "VEAU, 1931 (DARK = CLEFT)", "#f43f5e"))
    for i, (n, t) in enumerate((("I", "soft palate"), ("II", "hard and soft"), ("III", "one side, complete"), ("IV", "both sides, complete"))):
        cx, y = 142 + (i % 2) * 226, 84 + (i // 2) * 186
        p.append(f'<path d="M{cx - 52} {y + 142} V{y + 58} Q{cx - 48} {y + 4} {cx} {y + 4} Q{cx + 48} {y + 4} {cx + 52} {y + 58} V{y + 142} Q{cx} {y + 154} {cx - 52} {y + 142} Z" fill="#fda4af" stroke="#ffffff" stroke-width="5"/><path d="M{cx - 50} {y + 98} H{cx + 50}" stroke="#9f1239" stroke-width="1.5" stroke-dasharray="4,3"/>')
        if i == 0: d = f'M{cx} {y + 98} L{cx + 9} {y + 147} H{cx - 9} Z'
        elif i == 1: d = f'M{cx} {y + 40} L{cx + 10} {y + 147} H{cx - 10} Z'
        elif i == 2: d = f'M{cx + 24} {y} L{cx + 36} {y + 6} L{cx + 6} {y + 44} L{cx + 10} {y + 147} H{cx - 10} L{cx - 4} {y + 40} Z'
        else: d = f'M{cx + 24} {y} L{cx + 36} {y + 6} L{cx + 6} {y + 44} L{cx + 10} {y + 147} H{cx - 10} L{cx - 6} {y + 44} L{cx - 36} {y + 6} L{cx - 24} {y} L{cx} {y + 34} Z'
        p.append(f'<path d="{d}" fill="#0b1329"/><circle cx="{cx}" cy="{y + 40}" r="4" fill="#fbbf24"/>')
        p.append(_lines(cx - 92, y + 74, [n], 22, 24, "#fde68a", "middle") + _lines(cx, y + 174, [t], 15.5, 18, "#ffffff", "middle"))
    p.append(_panel(506, 48, 294, 406, "KERNAHAN'S STRIPED Y", "#38bdf8"))
    p.append('<path d="M560 116 V176 Q562 240 628 244 V316 H668 V244 Q734 240 736 176 V116 H700 V176 Q698 206 648 208 Q598 206 596 176 V116 Z" fill="#fcd5b5" stroke="#78350f" stroke-width="2.5"/><path d="M560 160 H596 M700 160 H736 M572 214 L606 192 M724 214 L690 192 M628 268 H668 M628 292 H668 M648 208 V244" stroke="#78350f" stroke-width="2.5"/><circle cx="648" cy="244" r="6" fill="#7f1d1d"/><path d="M562 112 L578 96 L594 112 Z M702 112 L718 96 L734 112 Z" fill="#fbbf24"/>')
    for x, y, t in ((578, 144, "1"), (578, 186, "2"), (612, 226, "3"), (718, 144, "4"), (718, 186, "5"), (684, 226, "6"), (648, 263, "7"), (648, 286, "8"), (648, 310, "9")):
        p.append(_lines(x, y, [t], 16, 18, "#431407", "middle"))
    p.append(_lines(540, 144, ["R"], 16, 18, "#ffffff", "middle") + _lines(756, 144, ["L"], 16, 18, "#ffffff", "middle") + _lines(690, 268, ["incisive", "foramen"], 15, 18, "#fecdd3"))
    p.append(_lines(653, 342, ["1, 4 lip; 2, 5 alveolus", "3, 6 palate before the foramen", "7, 8 hard palate; 9 soft palate", "Millard adds the nasal floor", "(yellow): 11 areas in all"], 15.5, 23, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch71_features():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="LEFT UNILATERAL CLEFT: FACE AND ARCH (TPD p857; TOP p587-588)")]
    p.append(_panel(20, 48, 384, 330, "FACE", "#f43f5e"))
    p.append('<path d="M96 96 Q212 70 328 96 V270 Q300 350 212 356 Q124 350 96 270 Z" fill="#fcd5b5" stroke="#b45309" stroke-width="2"/><ellipse cx="156" cy="140" rx="20" ry="10" fill="#ffffff" stroke="#78350f" stroke-width="2"/><ellipse cx="268" cy="140" rx="20" ry="10" fill="#ffffff" stroke="#78350f" stroke-width="2"/><circle cx="156" cy="140" r="7" fill="#78350f"/><circle cx="268" cy="140" r="7" fill="#78350f"/>')
    p.append('<path d="M206 140 Q196 180 172 208 Q166 226 182 228 Q196 232 204 224 M212 224 Q236 238 262 232 Q274 224 258 208 Q232 188 218 140" fill="none" stroke="#b45309" stroke-width="3.5"/><path d="M182 222 q8 -8 16 0 Z" fill="#451a03"/><path d="M222 228 q18 -10 36 -2 q-14 10 -36 2 Z" fill="#451a03"/>')
    p.append('<path d="M150 284 Q176 262 206 268 L220 246 L226 272 L222 284 Z" fill="#e11d48"/><path d="M274 284 Q262 266 246 262 L238 238 L234 274 L240 284 Z" fill="#e11d48"/><path d="M222 236 L238 232 L236 286 H226 Z" fill="#451a03"/><path d="M150 286 Q212 326 274 286 Q212 296 150 286 Z" fill="#fb7185"/>')
    p.append('<path d="M84 204 L170 212 M344 200 L268 218 M350 262 L240 262" stroke="#e2e8f0" stroke-width="1.6" stroke-dasharray="4,3"/>')
    p.append(_lines(28, 186, ["tip to", "normal", "side"], 15, 18, "#e2e8f0") + _lines(396, 178, ["ala", "flared"], 15, 18, "#e2e8f0", "end") + _lines(396, 268, ["cleft"], 15, 18, "#e2e8f0", "end"))
    p.append(_panel(416, 48, 384, 330, "UPPER ARCH", "#38bdf8"))
    p.append('<path d="M510 344 V218 Q520 98 608 94 Q696 98 706 218 V344 Z" fill="#fda4af"/><path d="M640 92 L662 104 L616 170 L624 344 H594 L600 166 Z" fill="#0b1329"/>')
    p.append("".join(f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="6" fill="{c}" stroke="#64748b" stroke-width="1.5" transform="rotate({r} {x} {y})"/>' for x, y, w, h, r, c in ((574, 108, 28, 17, -20, "#ffffff"), (608, 98, 28, 17, 38, "#fde68a"), (546, 130, 22, 17, -42, "#ffffff"), (526, 160, 20, 20, 0, "#ffffff"), (514, 194, 23, 24, 0, "#ffffff"), (510, 228, 24, 26, 0, "#ffffff"), (508, 268, 28, 34, 0, "#ffffff"), (686, 160, 20, 20, 0, "#ffffff"), (692, 194, 23, 24, 0, "#ffffff"), (690, 228, 24, 26, 0, "#ffffff"), (688, 268, 28, 34, 0, "#ffffff"))) + '<path d="M636 140 l9 -14 l9 14 l-3 11 h-12 Z" fill="#fb923c" stroke="#7c2d12" stroke-width="1.5"/><rect x="664" y="110" width="22" height="18" rx="5" fill="none" stroke="#fecdd3" stroke-width="2" stroke-dasharray="4,3" transform="rotate(42 675 119)"/>')
    p.append('<path d="M694 112 L716 106 M652 144 L722 160 M488 96 L590 92" stroke="#e2e8f0" stroke-width="1.6" stroke-dasharray="4,3"/>')
    p.append(_lines(720, 98, ["lateral", "missing"], 15, 18, "#fecdd3") + _lines(724, 164, ["extra", "tooth"], 15, 18, "#fdba74") + _lines(430, 96, ["rotated", "central"], 15, 18, "#fde68a") + _lines(712, 270, ["cross-", "bite side"], 15, 18, "#e2e8f0"))
    p.append(_box(20, 392, 780, 62, "#34d399", [("EAR: otitis media in the 1st month.  SPEECH: p, b, t, d, k, g and nasal twang", "#ffffff", True), ("Unrepaired face grows normally; a tight repaired lip holds back the midface", "#e2e8f0", False)], 16))
    return "".join(p) + '</svg>'


def _svg_ch71_team():
    import math
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="THE CLEFT PALATE TEAM (TPD p858-859; TOP p589)")]
    rows = (("PLASTIC SURGEON", "heads team, lip, palate", "#f43f5e"), ("PEDODONTIST", "orthopedics, oral health", "#34d399"), ("ORTHODONTIST", "alignment, records", "#38bdf8"), ("ORAL SURGEON", "bone graft, jaws", "#fbbf24"), ("SPEECH THERAPIST", "closure of palate, sounds", "#a78bfa"), ("ENT, AUDIOLOGIST", "glue ear, hearing", "#fb923c"), ("PEDIATRICIAN", "health, milestones", "#34d399"), ("GENETIC COUNSELOR", "syndrome, recurrence", "#38bdf8"))
    spots = ((410, 84), (672, 130), (690, 250), (672, 370), (410, 416), (148, 370), (130, 250), (148, 130))
    p.append("".join(f'<path d="M410 250 L{x} {y}" stroke="{r[2]}" stroke-width="2.5"/>' for (x, y), r in zip(spots, rows)))
    p.append('<circle cx="410" cy="250" r="94" fill="#13223e" stroke="#ffffff" stroke-width="2.5"/><circle cx="410" cy="216" r="26" fill="#fcd5b5"/><path d="M388 208 Q410 178 432 208 Q410 198 388 208 Z" fill="#78350f"/><circle cx="401" cy="216" r="2.6" fill="#0b1329"/><circle cx="419" cy="216" r="2.6" fill="#0b1329"/><path d="M402 229 L412 225 L414 232 L418 229" stroke="#e11d48" stroke-width="3" fill="none"/>')
    p.append(_lines(410, 268, ["CHILD AND", "PARENTS"], 16.5, 21, "#ffffff", "middle") + _lines(410, 316, ["consent"], 15, 18, "#fde68a", "middle"))
    for (x, y), (a, b, c) in zip(spots, rows):
        p.append(_box(x - 116, y - 32, 232, 64, c, [(a, "#ffffff", True), (b, "#e2e8f0", False)], 16))
    p.append(_lines(410, 478, ["Also: coordinator, prosthodontist, psychologist, social worker, nurse. First visit in days or weeks."], 15.5, 20, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch71_feeding():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="WHY SUCTION FAILS, AND THREE FEEDERS (TPD p859-861; TOP p590)")]
    for x, t, c, cleft in ((20, "NORMAL PALATE: SEALED", "#34d399", 0), (230, "CLEFT PALATE: LEAK", "#f43f5e", 1)):
        p.append(_panel(x, 48, 200, 236, t, c))
        p.append(f'<path d="M{x + 52} 92 Q{x + 150} 70 {x + 184} 130 Q{x + 192} 214 {x + 142} 250 L{x + 74} 248 Q{x + 50} 236 {x + 54} 214 L{x + 40} 196 L{x + 46} 176 L{x + 32} 160 L{x + 48} 128 Z" fill="#fcd5b5" stroke="#b45309" stroke-width="2"/><path d="M{x + 40} 158 Q{x + 96} 128 {x + 144} 150 L{x + 142} 168 H{x + 44} Z" fill="#0b1329"/><path d="M{x + 42} 184 H{x + 136} L{x + 144} 214 Q{x + 92} 220 {x + 48} 196 Z" fill="#0b1329"/><path d="M{x + 56} 206 Q{x + 92} 182 {x + 134} 204 Q{x + 138} 226 {x + 100} 226 Q{x + 66} 224 {x + 56} 206 Z" fill="#e11d48"/>')
        p.append(f'<path d="M{x + 44} 176 H{x + (142 if not cleft else 74)}" stroke="#fda4af" stroke-width="13"/>' + (f'<path d="M{x + 126} 176 H{x + 142}" stroke="#fda4af" stroke-width="13"/><path d="M{x + 74} 169 H{x + 126} V184 H{x + 74} Z" fill="#0b1329"/>' + _arrow(x + 100, 200, x + 100, 150, "#38bdf8") if cleft else ""))
        p.append(_lines(x + 100, 272, ["milk is drawn in" if not cleft else "air leaks to the nose"], 15.5, 18, "#ffffff", "middle"))
    p.append(_panel(446, 48, 354, 236, "THREE FEEDERS", "#38bdf8"))
    for cx, k in ((506, 0), (622, 1), (738, 2)):
        nip = (f'<path d="M{cx - 9} 116 Q{cx - 9} 90 {cx} 88 Q{cx + 9} 90 {cx + 9} 116 Z" fill="#fbbf24"/>', f'<path d="M{cx - 15} 124 V96 Q{cx - 13} 78 {cx} 78 Q{cx + 13} 78 {cx + 15} 96 V124 Z" fill="#fbbf24"/><path d="M{cx - 16} 120 H{cx + 16}" stroke="#f43f5e" stroke-width="5"/>', f'<path d="M{cx - 14} 120 Q{cx - 12} 88 {cx} 88 Q{cx + 12} 88 {cx + 14} 120 Z" fill="#fbbf24"/><path d="M{cx - 11} 114 Q{cx - 10} 94 {cx - 2} 92" stroke="#ffffff" stroke-width="3" fill="none"/><path d="M{cx - 16} 118 H{cx + 16}" stroke="#f43f5e" stroke-width="5"/>')[k]
        body = f'M{cx - 22} 124 H{cx + 22} V202 H{cx - 22} Z' if k else f'M{cx - 22} 124 H{cx + 22} Q{cx + 8} 162 {cx + 22} 202 H{cx - 22} Q{cx - 8} 162 {cx - 22} 124 Z'
        p.append(f'<path d="{body}" fill="#e0f2fe" stroke="#38bdf8" stroke-width="2.5"/><path d="M{cx - 18} 172 H{cx + 18} V198 H{cx - 18} Z" fill="#ffffff"/>' + nip)
    p.append(_arrow(474, 162, 496, 162, "#f43f5e") + _arrow(538, 162, 516, 162, "#f43f5e"))
    p.append(_lines(506, 228, ["Mead-", "Johnson", "squeeze"], 15, 19, "#e2e8f0", "middle") + _lines(622, 228, ["Haberman", "valve (red),", "big nipple"], 15, 19, "#e2e8f0", "middle") + _lines(738, 228, ["Pigeon", "valve,", "thin side"], 15, 19, "#e2e8f0", "middle"))
    for x, a, b, c in ((20, "UPRIGHT", ["head up 45 degrees", "milk stays out of nose"], "#34d399"), (217, "BURP OFTEN", ["much air is", "swallowed"], "#fbbf24"), (414, "30 MINUTES", ["at most, for", "2 to 3 ounces"], "#f43f5e"), (611, "CLEAN AFTER", ["2-3 teaspoons of", "sterile water"], "#a78bfa")):
        p.append(_box(x, 300, 189, 96, c, [(a, "#ffffff", True)] + [(r, "#e2e8f0", False) for r in b], 15.5))
    p.append(_lines(410, 424, ["Cleft lip only: the breast is possible. Cleft palate: expressed milk.", "TPD prefers a bottle; TOP prefers a spoon."], 15.5, 23, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch71_surgery():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="LIP REPAIRS AND THE TIME LINE (TPD p861-863; TOP p591-596)")]
    for x, t, c, k in ((20, "MILLARD: ROTATE AND ADVANCE", "#f43f5e", 0), (416, "TENNISON-RANDALL: TRIANGLE", "#38bdf8", 1)):
        p.append(_panel(x, 48, 384, 240, t, c))
        p.append(f'<rect x="{x + 40}" y="86" width="304" height="134" rx="10" fill="#fcd5b5"/><path d="M{x + 116} 100 q14 -16 30 0 M{x + 206} 102 q26 -20 48 2" fill="none" stroke="#451a03" stroke-width="5"/><path d="M{x + 40} 190 Q{x + 110} 176 {x + 158} 194 L{x + 178} 160 L{x + 184} 200 Q{x + 110} 232 {x + 40} 216 Z" fill="#e11d48"/><path d="M{x + 344} 190 Q{x + 270} 178 {x + 232} 192 L{x + 214} 158 L{x + 208} 200 Q{x + 270} 230 {x + 344} 216 Z" fill="#e11d48"/><path d="M{x + 180} 98 L{x + 208} 98 L{x + 212} 206 L{x + 182} 206 Z" fill="#0b1329"/>')
        if not k:
            p.append(f'<path d="M{x + 178} 164 Q{x + 168} 116 {x + 132} 112" fill="none" stroke="#1d4ed8" stroke-width="3.5" stroke-dasharray="6,4"/><path d="M{x + 214} 160 L{x + 216} 112 H{x + 276}" fill="none" stroke="#1d4ed8" stroke-width="3.5" stroke-dasharray="6,4"/>')
            p.append(_lines(x + 126, 152, ["a"], 20, 20, "#1e3a8a", "middle") + _lines(x + 252, 150, ["b"], 20, 20, "#1e3a8a", "middle") + _lines(x + 168, 112, ["c"], 20, 20, "#1e3a8a", "middle"))
            p.append(_lines(x + 192, 246, ["a rotation, b advancement, c columella", "little tissue lost, can be modified"], 15.5, 22, "#e2e8f0", "middle"))
        else:
            p.append(f'<path d="M{x + 178} 164 L{x + 140} 146 L{x + 178} 134" fill="#93c5fd" stroke="#1d4ed8" stroke-width="3"/><path d="M{x + 214} 160 L{x + 254} 146 L{x + 212} 130 Z" fill="#93c5fd" stroke="#1d4ed8" stroke-width="3"/>')
            p.append(_lines(x + 104, 152, ["defect"], 15.5, 18, "#1e3a8a", "middle") + _lines(x + 288, 152, ["flap"], 15.5, 18, "#1e3a8a", "middle"))
            p.append(_lines(x + 192, 246, ["exact measurement, no change after", "the cut, more prominent scar"], 15.5, 22, "#e2e8f0", "middle"))
    p.append('<path d="M40 340 H780" stroke="#94a3b8" stroke-width="4"/>')
    for x, a, b, c in ((110, "3-9 MONTHS", ["lip repair"], "#f43f5e"), (270, "10-18 MONTHS", ["palate repair"], "#fbbf24"), (430, "7-9 YEARS", ["expand, retain"], "#34d399"), (580, "BEFORE CANINE", ["bone graft"], "#38bdf8"), (724, "PERMANENT", ["braces, jaws"], "#a78bfa")):
        p.append(f'<circle cx="{x}" cy="340" r="10" fill="{c}" stroke="#ffffff" stroke-width="2"/>' + _lines(x, 322, [a], 15, 18, "#ffffff", "middle") + _lines(x, 370, b, 15.5, 18, "#e2e8f0", "middle"))
    p.append(_box(20, 390, 384, 84, "#34d399", [("RULE OF TEN", "#ffffff", True), ("10 weeks, 10 pounds, 10 gm% Hb", "#e2e8f0", False), ("TOP adds: WBC below 10,000", "#e2e8f0", False)], 16))
    p.append(_box(416, 390, 384, 84, "#fbbf24", [("PALATE: THE BARGAIN", "#ffffff", True), ("early: good speech, poor midface growth", "#e2e8f0", False), ("late or two stage: better growth, poor speech", "#e2e8f0", False)], 16))
    return "".join(p) + '</svg>'


def _svg_ch71_lifeline():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="LIFE LINE OF THE CLEFT CHILD (TPD p864-866; TOP p588-590)")]
    p.append('<path d="M30 234 H790" stroke="#94a3b8" stroke-width="5"/>')
    cols = (("BIRTH", "#f43f5e", ["team visit", "genetics"], ["feeding plan", "orthopedics*"]), ("3-5 MONTHS", "#fb923c", ["LIP REPAIR", "ears, glue ear"], ["teach care of", "primary teeth"]), ("12 MONTHS", "#fbbf24", ["PALATE REPAIR", "first speech test"], ["explain", "eruption"]), ("2-6 YEARS", "#34d399", ["speech, VPI", "lip and nose"], ["sealant, fluoride", "yearly review"]), ("6-11 YEARS", "#38bdf8", ["BONE GRAFT", "9 years (TOP)"], ["crossbite,", "extra teeth"]), ("12-21 YEARS", "#a78bfa", ["JAW SURGERY", "rhinoplasty"], ["braces, bridge,", "implant"]))
    for i, (a, c, up, dn) in enumerate(cols):
        cx = 84 + i * 130
        p.append(f'<path d="M{cx} 158 V310" stroke="{c}" stroke-width="2.5"/><circle cx="{cx}" cy="234" r="11" fill="{c}" stroke="#ffffff" stroke-width="2"/>')
        p.append(_box(cx - 62, 86, 124, 72, c, [(r, "#ffffff" if r.isupper() else "#e2e8f0", r.isupper()) for r in up], 14.5) + _box(cx - 62, 310, 124, 66, c, [(r, "#e2e8f0", False) for r in dn], 14.5))
        p.append(f'<rect x="{cx - 56}" y="184" width="112" height="24" fill="#0b1329"/>' + _lines(cx, 202, [a], 15, 18, "#fde68a", "middle"))
    p.append(_lines(30, 72, ["SURGERY AND MEDICAL CARE"], 15.5, 18, "#fda4af") + _lines(94, 298, ["DENTAL CARE"], 15.5, 18, "#a7f3d0"))
    p.append(_lines(410, 404, ["* TOP lists presurgical orthopedics among abandoned procedures (p596).", "Speech pathologist before arch expansion: a fistula may open."], 15.5, 24, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch72_options():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="PROSTHODONTIC OPTIONS FOR A CHILD (TPD p870; TOP p605-606)")]
    p.append(_box(230, 46, 360, 40, "#fde68a", [("DAMAGED OR MISSING TOOTH", "#ffffff", True)], 16.5))
    p.append(_arrow(410, 88, 410, 108, "#fde68a"))
    p.append(_box(130, 110, 560, 60, "#34d399", [("FIRST CHOICE: RESIN BONDING, LAMINATE VENEER", "#ffffff", True), ("not satisfactory, or tooth missing: go on", "#e2e8f0", False)], 16))
    cols = (("A. FIXED", "#38bdf8", ["single crowns", "partial dentures", "post and core", "implant"]), ("B. REMOVABLE", "#a78bfa", ["overdenture", "partial denture", "implant retained"]), ("C. MAXILLOFACIAL", "#fb923c", ["obturators", "rehabilitation", "prosthesis"]), ("D. SPECIAL", "#f43f5e", ["special case", "considerations"]))
    for i, (t, c, rows) in enumerate(cols):
        x = 20 + i * 197
        p.append(_arrow(x + 94, 172, x + 94, 194, c) + _panel(x, 196, 189, 136, t, c) + _lines(x + 94, 246, rows, 16, 22, "#e2e8f0", "middle"))
    p.append(_panel(20, 344, 780, 132, "EIGHT THINGS TO PLAN FOR", "#fbbf24"))
    p.append(_lines(44, 396, ["1. growth", "2. mastication"], 16, 26, "#ffffff") + _lines(214, 396, ["3. speech", "4. interarch distance"], 16, 26, "#ffffff") + _lines(410, 396, ["5. space management", "6. neuromuscular skill"], 16, 26, "#ffffff") + _lines(616, 396, ["7. patient education", "8. parent attitude"], 16, 26, "#ffffff"))
    p.append(_lines(410, 458, ["Fixed work often from 12-14 years: erupted, roots complete, pulp safe"], 16, 20, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch72_crowns():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="CROWN PREPARATIONS AND POST SPACE (TPD p871-873)")]
    for x, t, c, d, rows in ((20, "ALL-CERAMIC", "#38bdf8", 13, ["shoulder 0.8 mm", "axial 0.8 mm", "lingual 1.0 mm", "incisal 1.5-2.0 mm"]), (286, "METAL CERAMIC", "#fbbf24", 18, ["labial 1.2 mm, planar", "chamfer 1 mm", "lingual line up to 0.5 mm", "lingual 1.0, incisal 2.0 mm"])):
        cx = x + 126
        p.append(_panel(x, 48, 254, 416, t, c))
        p.append(f'<path d="M{cx - 44} 232 L{cx - 30} 334 Q{cx} 352 {cx + 30} 334 L{cx + 44} 232 Z" fill="#d6a76c"/><path d="M{cx - 44} 232 Q{cx - 58} 150 {cx - 36} 96 H{cx + 24} Q{cx + 40} 150 {cx + 44} 232 Z" fill="{c}" fill-opacity=".45" stroke="{c}" stroke-width="2" stroke-dasharray="5,4"/>')
        if d == 13:
            p.append(f'<path d="M{cx - 44} 232 H{cx - 32} L{cx - 34} 170 L{cx - 20} 118 H{cx + 8} Q{cx + 14} 170 {cx + 32} 200 V232 H{cx + 44} V236 H{cx - 44} Z" fill="#fde9c8" stroke="#92400e" stroke-width="1.8"/>')
        else:
            p.append(f'<path d="M{cx - 44} 232 Q{cx - 28} 230 {cx - 28} 214 L{cx - 32} 172 L{cx - 14} 122 H{cx + 6} Q{cx + 12} 170 {cx + 34} 200 Q{cx + 36} 228 {cx + 44} 232 V236 H{cx - 44} Z" fill="#fde9c8" stroke="#92400e" stroke-width="1.8"/>')
        p.append(f'<path d="M{cx - 92} 240 H{cx - 46} M{cx + 46} 240 H{cx + 92}" stroke="#fb7185" stroke-width="6"/>')
        p.append(_lines(x + 14, 128, ["labial"], 15, 18, "#ffffff") + _lines(x + 240, 128, ["lingual"], 15, 18, "#ffffff", "end") + _lines(x + 240, 264, ["gingiva"], 15, 18, "#fecdd3", "end"))
        p.append(_lines(cx, 378, rows, 15.5, 23, "#e2e8f0", "middle"))
    x, cx = 552, 660
    p.append(_panel(552, 48, 248, 416, "POST AND CORE", "#34d399"))
    p.append(f'<path d="M{cx - 40} 178 L{cx - 22} 344 Q{cx} 362 {cx + 22} 344 L{cx + 40} 178 Z" fill="#d6a76c"/><path d="M{cx - 42} 178 Q{cx - 50} 120 {cx - 32} 88 H{cx + 32} Q{cx + 50} 120 {cx + 42} 178 Z" fill="#e0f2fe" stroke="#38bdf8" stroke-width="2"/><path d="M{cx - 28} 178 L{cx - 20} 108 H{cx + 20} L{cx + 28} 178 Z" fill="#a78bfa"/><path d="M{cx - 7} 124 H{cx + 7} L{cx + 5} 300 H{cx - 5} Z" fill="#e2e8f0" stroke="#475569" stroke-width="1.5"/><path d="M{cx - 5} 302 H{cx + 5} L{cx + 3} 348 H{cx - 3} Z" fill="#f43f5e"/>')
    p.append(f'<path d="M{cx + 42} 104 L728 104 M{cx + 20} 148 L728 148 M{cx + 6} 226 L728 226 M{cx + 4} 326 L712 326" stroke="#e2e8f0" stroke-width="1.4" stroke-dasharray="4,3"/>')
    p.append(_lines(732, 109, ["crown"], 15, 18, "#bae6fd") + _lines(732, 153, ["core"], 15, 18, "#ddd6fe") + _lines(732, 231, ["post"], 15, 18, "#e2e8f0") + _lines(716, 322, ["apical seal", "3-6 mm"], 15, 18, "#fecdd3"))
    p.append(_lines(676, 390, ["remove up to 2/3rd filling", "front: glass fiber", "back: metal"], 15.5, 23, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch72_fpd():
    p = [_SVG_OPEN.format(w=820, h=450), _TITLE.format(x=410, t="CONVENTIONAL AND RESIN BONDED BRIDGE (TPD p873-875)")]
    p.append(_panel(20, 48, 384, 386, "THREE UNIT BRIDGE", "#38bdf8"))
    p.append('<rect x="36" y="222" width="352" height="96" rx="10" fill="#fb7185" fill-opacity=".45"/>')
    for x in (100, 324):
        p.append(f'<path d="M{x - 32} 216 L{x - 18} 304 Q{x} 316 {x + 18} 304 L{x + 32} 216 Z" fill="#d6a76c"/><rect x="{x - 42}" y="132" width="84" height="88" rx="18" fill="#38bdf8" stroke="#ffffff" stroke-width="2"/>')
    p.append('<rect x="164" y="132" width="96" height="84" rx="18" fill="#fde68a" stroke="#ffffff" stroke-width="2"/><rect x="138" y="158" width="30" height="26" fill="#f97316"/><rect x="256" y="158" width="30" height="26" fill="#f97316"/><path d="M152 158 L190 114 M271 158 L234 114" stroke="#fdba74" stroke-width="1.6"/>')
    p.append(_lines(100, 180, ["retainer"], 15.5, 18, "#0b1329", "middle") + _lines(324, 180, ["retainer"], 15.5, 18, "#0b1329", "middle") + _lines(212, 180, ["pontic"], 15.5, 18, "#451a03", "middle") + _lines(212, 108, ["connectors"], 15.5, 18, "#fdba74", "middle"))
    p.append(_lines(212, 346, ["full crown preparation", "not for high pulp horns", "not for long span or bone loss"], 16, 25, "#e2e8f0", "middle"))
    p.append(_panel(416, 48, 384, 386, "RESIN BONDED, LINGUAL VIEW", "#34d399"))
    p.append('<rect x="432" y="222" width="352" height="96" rx="10" fill="#fb7185" fill-opacity=".45"/>')
    for x in (496, 720):
        p.append(f'<path d="M{x - 40} 224 Q{x - 52} 160 {x - 40} 124 H{x + 40} Q{x + 52} 160 {x + 40} 224 L{x + 18} 304 Q{x} 316 {x - 18} 304 Z" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>')
    p.append('<path d="M470 156 H746 V204 H470 Z" fill="#94a3b8" stroke="#e2e8f0" stroke-width="2"/><path d="M572 224 Q560 160 574 128 H642 Q656 160 644 224 Z" fill="#fde68a" stroke="#ffffff" stroke-width="2"/>')
    p.append("".join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="#0b1329"/>' for x in (486, 510, 534, 682, 706, 730) for y in (170, 190)))
    p.append(_lines(608, 182, ["pontic"], 15.5, 18, "#451a03", "middle") + _lines(496, 108, ["wing"], 15.5, 18, "#e2e8f0", "middle") + _lines(720, 108, ["wing"], 15.5, 18, "#e2e8f0", "middle") + '<path d="M496 112 V158 M720 112 V158" stroke="#e2e8f0" stroke-width="1.4" stroke-dasharray="4,3"/>')
    p.append(_lines(608, 346, ["Rochette 1973: one missing incisor", "minimal preparation, no injection", "fails by debonding"], 16, 25, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch72_rpd():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="ACRYLIC PARTIAL DENTURE AND BRAUER'S CLASSES (TPD p876; TOP p609)")]
    p.append(_panel(20, 48, 380, 416, "PARTS (UPPER ARCH)", "#38bdf8"))
    p.append('<path d="M96 360 V210 Q104 96 206 92 Q308 96 316 210 V360 Q206 330 96 360 Z" fill="#fda4af" fill-opacity=".5"/><path d="M122 318 V214 Q128 126 206 122 Q284 126 290 214 V318 Q206 262 122 318 Z" fill="#fb7185" stroke="#ffffff" stroke-width="2"/>')
    teeth = ((186, 104, 34, 20), (226, 104, 34, 20), (150, 120, 26, 22), (262, 120, 26, 22), (124, 152, 24, 26), (288, 152, 24, 26), (112, 194, 30, 36), (300, 194, 30, 36), (108, 240, 34, 42), (304, 240, 34, 42), (106, 296, 40, 50), (306, 296, 40, 50))
    for i, (x, y, w, h) in enumerate(teeth):
        c = "#fde68a" if i in (6, 8, 7, 9) else "#ffffff"
        p.append(f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="7" fill="{c}" stroke="#64748b" stroke-width="1.5"/>')
    p.append('<path d="M128 262 Q96 262 84 296 Q84 320 100 324 M284 262 Q316 262 328 296 Q328 320 312 324" fill="none" stroke="#cbd5e1" stroke-width="4"/><rect x="100" y="270" width="20" height="12" rx="4" fill="#f97316"/><rect x="292" y="270" width="20" height="12" rx="4" fill="#f97316"/><path d="M312 276 L346 254 M328 300 L346 312" stroke="#e2e8f0" stroke-width="1.4" stroke-dasharray="4,3"/>')
    p.append(_lines(206, 208, ["acrylic", "base"], 16, 20, "#ffffff", "middle") + _lines(348, 252, ["rest"], 15, 18, "#fdba74") + _lines(348, 318, ["clasp"], 15, 18, "#e2e8f0") + _lines(324, 196, ["artificial", "teeth"], 15, 18, "#fde68a"))
    p.append(_lines(210, 388, ["base: stability; clasp: retention", "rest on first permanent molar", "stops it from tipping mesially"], 16, 24, "#e2e8f0", "middle"))
    p.append(_panel(412, 48, 388, 416, "BRAUER, 1964 (RED = MISSING)", "#fbbf24"))
    rows = (("1", 1, "R"), ("2", 0, "R"), ("3", 1, "RL"), ("4", 0, "RL"), ("5", 1, "RLA"), ("6", 0, "RLA"), ("7", 1, "A"), ("8", 1, "RLA"))
    for i, (n, up, z) in enumerate(rows):
        cx, y = 464 + (i % 4) * 94, 96 + (i // 4) * 150
        s = 1 if up else -1
        oy = y + 10 if up else y + 80
        r, l = (cx - 30, cx + 30)
        def col(k): return "#f43f5e" if k in z else "#e2e8f0"
        p.append(f'<path d="M{r} {oy + s * 34} V{oy + s * 72}" stroke="{col("R")}" stroke-width="13"/><path d="M{l} {oy + s * 34} V{oy + s * 72}" stroke="{col("L")}" stroke-width="13"/><path d="M{r} {oy + s * 30} Q{cx} {oy - s * 24} {l} {oy + s * 30}" stroke="{col("A")}" stroke-width="13" fill="none"/>')
        p.append(_lines(cx, y + 54, [n], 20, 22, "#fde68a", "middle") + _lines(cx, y + 112, ["complete" if n == "8" else ("either jaw" if n == "7" else ("maxillary" if up else "mandibular"))], 15, 18, "#ffffff", "middle"))
    p.append(_lines(606, 390, ["1-2 one side; 3-4 both sides", "5-6 front and back; 7 front only", "8 complete primary denture"], 16, 24, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch72_steps():
    p = [_SVG_OPEN.format(w=820, h=520), _TITLE.format(x=410, t="COMPLETE DENTURE FOR A CHILD: TEN STEPS (TOP p606-608)")]
    steps = (("1. TRAY", "practice at home"), ("2. MATERIAL", "alginate or silicone"), ("3. IMPRESSION", "lower, then upper"), ("4. PRIMARY CAST", "special tray"), ("5. SECONDARY", "ZOE or silicone"), ("6. RIMS", "soft wax if needed"), ("7. MOUNT", "hinge or Dentatus"), ("8. TEETH", "zero degree, flat"), ("9. SETTING", "according to age"), ("10. DELIVERY", "24 hour recall"))
    for i, (a, b) in enumerate(steps):
        x, y = 20 + (i % 5) * 158, 48 + (i // 5) * 86
        p.append(_box(x, y, 148, 66, "#38bdf8" if i < 5 else "#a78bfa", [(a, "#ffffff", True), (b, "#e2e8f0", False)], 15))
    p.append(_panel(20, 222, 300, 176, "TRAYS FOR A TINY JAW", "#fbbf24"))
    p.append('<circle cx="92" cy="298" r="30" fill="#bae6fd" stroke="#94a3b8" stroke-width="5"/><path d="M92 330 V366" stroke="#94a3b8" stroke-width="7"/><path d="M206 350 V300 Q210 264 240 262 Q270 264 274 300 V350" fill="none" stroke="#cbd5e1" stroke-width="6"/>')
    p.append(_lines(134, 296, ["mirror", "head:", "upper"], 15, 19, "#ffffff") + _lines(240, 384, ["1.6 mm wire: lower"], 15, 18, "#ffffff", "middle"))
    p.append(_panel(332, 222, 468, 176, "RECALL AND CARE", "#34d399"))
    p.append(_lines(566, 274, ["2-3 years old: every 6 months", "about 5 years old: after 3 months", "not worn during sleep", "relieve over erupting teeth, then reline"], 16, 28, "#e2e8f0", "middle"))
    ages = (("2-5 y", "all primary"), ("6-7 y", "first molars"), ("7-8 y", "incisors"), ("9-10 y", "ugly duckling"), ("12-13 y", "all permanent"))
    for i, (a, b) in enumerate(ages):
        p.append(_box(20 + i * 158, 412, 148, 62, "#f43f5e", [(a, "#fde68a", True), (b, "#ffffff", False)], 15.5))
    p.append(_lines(410, 502, ["Set the teeth to match the age of the child; primate spaces up to 8 years"], 16, 20, "#fde68a", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch72_ed():
    p = [_SVG_OPEN.format(w=820, h=510), _TITLE.format(x=410, t="ECTODERMAL DYSPLASIA: FACE, TEETH AND DENTURE CARE (TPD p877-879)")]
    p.append(_panel(20, 48, 440, 328, "FACE", "#f43f5e"))
    p.append('<path d="M150 170 Q146 92 240 84 Q334 92 330 170 Q336 250 304 306 Q240 366 176 306 Q144 250 150 170 Z" fill="#fcd5b5" stroke="#b45309" stroke-width="2"/><path d="M170 120 Q166 98 178 88 M196 100 Q194 82 206 74 M222 90 Q222 82 230 80 M256 90 Q262 81 272 81 M288 104 Q296 86 306 88 M310 126 Q322 110 328 112" stroke="#a16207" stroke-width="2" fill="none"/>')
    p.append('<path d="M178 148 Q206 130 232 148 M248 148 Q274 130 302 148" stroke="#d97706" stroke-width="3" fill="none"/><ellipse cx="204" cy="186" rx="19" ry="10" fill="#ffffff" stroke="#78350f" stroke-width="2"/><ellipse cx="276" cy="186" rx="19" ry="10" fill="#ffffff" stroke="#78350f" stroke-width="2"/><circle cx="204" cy="186" r="7" fill="#78350f"/><circle cx="276" cy="186" r="7" fill="#78350f"/><path d="M226 178 Q236 206 224 232 Q240 246 256 232 Q244 206 254 178" fill="none" stroke="#b45309" stroke-width="3"/><path d="M202 282 Q222 258 240 268 Q258 258 278 282 Q240 276 202 282 Z M202 282 Q240 318 278 282 Q240 288 202 282 Z" fill="#fb7185" stroke="#9f1239" stroke-width="1.5"/>')
    p.append('<path d="M130 96 L172 104 M130 148 L180 146 M130 222 L228 212 M344 118 L262 118 M344 290 L280 284 M344 200 L322 214" stroke="#e2e8f0" stroke-width="1.4" stroke-dasharray="4,3"/>')
    p.append(_lines(126, 94, ["sparse,", "fine hair"], 15, 18, "#ffffff", "end") + _lines(126, 148, ["ridge", "above eye"], 15, 18, "#ffffff", "end") + _lines(126, 220, ["saddle", "nose"], 15, 18, "#ffffff", "end") + _lines(348, 116, ["frontal", "bossing"], 15, 18, "#ffffff") + _lines(348, 198, ["dry skin,", "few sweat", "glands"], 15, 18, "#ffffff") + _lines(348, 290, ["everted,", "thick lips"], 15, 18, "#ffffff"))
    p.append(_panel(472, 48, 328, 156, "TEETH", "#fbbf24"))
    p.append('<path d="M496 100 H776" stroke="#fb7185" stroke-width="12"/><path d="M534 106 H562 L548 152 Z M592 106 H620 L606 152 Z M676 106 H732 V136 Q704 146 676 136 Z" fill="#ffffff" stroke="#64748b" stroke-width="1.8"/>')
    p.append(_lines(578, 180, ["peg-shaped"], 15.5, 18, "#ffffff", "middle") + _lines(704, 170, ["second molar:", "taurodont"], 15.5, 19, "#ffffff", "middle"))
    p.append(_panel(472, 214, 328, 162, "LOWER DENTURE", "#38bdf8"))
    p.append('<path d="M504 350 Q506 266 574 262 Q642 266 644 350 H610 Q608 300 574 296 Q540 300 538 350 Z" fill="#fb7185" stroke="#ffffff" stroke-width="1.8"/><path d="M574 258 L568 272 L580 284 L572 300" stroke="#0b1329" stroke-width="3.5" fill="none"/>')
    p.append(_lines(654, 274, ["breaks at the", "midline: make", "acrylic thick", "there"], 15.5, 21, "#ffffff"))
    p.append('<path d="M40 420 H780" stroke="#34d399" stroke-width="5"/>')
    for x, a, b in ((110, "EVERY YEAR", "examine the fit"), (300, "2-4 YEARS", "reline"), (490, "4-6 YEARS", "replace"), (690, "GROWTH OVER", "lasts about 10 years")):
        p.append(f'<circle cx="{x}" cy="420" r="9" fill="#fde68a"/>' + _lines(x, 402, [a], 16, 18, "#fde68a", "middle") + _lines(x, 450, [b], 16, 18, "#ffffff", "middle"))
    p.append(_lines(410, 490, ["TRIAD: hypotrichosis + hypodontia or anodontia + hypohidrosis.  Use monoplane occlusion."], 16, 20, "#fda4af", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch72_over():
    p = [_SVG_OPEN.format(w=820, h=440), _TITLE.format(x=410, t="WHY KEEP THE ROOT? OVERDENTURE IN SECTION (TPD p879; TOP p610, p616)")]
    for x, t, c, k in ((20, "OVERDENTURE", "#34d399", 1), (416, "CONVENTIONAL DENTURE", "#f43f5e", 0)):
        cx = x + 128
        top = 196 if k else 262
        p.append(_panel(x, 48, 384, 376, t, c))
        p.append(f'<path d="M{cx - 88} 340 V{top + 30} Q{cx - 80} {top} {cx} {top} Q{cx + 80} {top} {cx + 88} {top + 30} V340 Z" fill="#fde9c8" stroke="#fb7185" stroke-width="7"/>')
        p.append(f'<path d="M{cx - 104} {top + 62} Q{cx - 108} {top - 26} {cx - 46} {top - 40} H{cx + 46} Q{cx + 108} {top - 26} {cx + 104} {top + 62} L{cx + 92} {top + 60} V{top + 28} Q{cx + 80} {top - 8} {cx} {top - 8} Q{cx - 80} {top - 8} {cx - 92} {top + 28} V{top + 60} Z" fill="#fb7185" stroke="#ffffff" stroke-width="1.5"/>')
        p.append(f'<path d="M{cx - 36} {top - 38} L{cx - 40} {top - 84} Q{cx} {top - 74} {cx + 40} {top - 84} L{cx + 36} {top - 38} Z" fill="#ffffff" stroke="#64748b" stroke-width="1.8"/>')
        if k:
            p.append(f'<path d="M{cx - 24} {top + 6} Q{cx} {top - 16} {cx + 24} {top + 6} L{cx + 14} 324 Q{cx} 334 {cx - 14} 324 Z" fill="#d6a76c" stroke="#78350f" stroke-width="2"/><path d="M{cx - 5} {top} H{cx + 5} L{cx + 3} 318 H{cx - 3} Z" fill="#f43f5e"/><path d="M{cx + 18} 264 L268 264 M{cx + 72} 300 L268 306" stroke="#e2e8f0" stroke-width="1.4" stroke-dasharray="4,3"/>')
            p.append(_lines(276, 260, ["domed root,", "canal filled"], 15.5, 19, "#ffffff") + _lines(276, 311, ["ridge kept"], 15.5, 19, "#bbf7d0") + _lines(276, 160, ["better grip", "and feel"], 15.5, 19, "#bbf7d0"))
        else:
            p.append(_lines(680, 290, ["ridge", "resorbs"], 15.5, 19, "#fecdd3") + _lines(674, 200, ["less grip", "and feel"], 15.5, 19, "#fecdd3"))
    p.append(_lines(212, 372, ["primary overdenture from 3 years", "danger: caries of the root"], 16, 25, "#e2e8f0", "middle") + _lines(608, 372, ["fewer visits, lower cost", "rests on the mucosa only"], 16, 25, "#e2e8f0", "middle"))
    return "".join(p) + '</svg>'


def _svg_ch72_obturator():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="OBTURATORS IN POSITION (TPD p879-880; TOP p616-618)")]
    for x, t, c, k in ((20, "DENTAL TYPE: HARD PALATE", "#38bdf8", 0), (416, "SPEECH BULB: SOFT PALATE", "#a78bfa", 1)):
        p.append(_panel(x, 48, 384, 250, t, c))
        p.append(f'<path d="M{x + 40} 92 H{x + 330} V286 H{x + 40} Z" fill="#0b1329"/><path d="M{x + 330} 92 H{x + 352} V286 H{x + 330} Z" fill="#fda4af"/>')
        p.append(f'<path d="M{x + 60} 170 H{x + 80} V206 L{x + 70} 226 L{x + 58} 206 Z" fill="#ffffff" stroke="#64748b" stroke-width="1.5"/>')
        if k:
            p.append(f'<path d="M{x + 56} 154 H{x + 222} V170 H{x + 56} Z" fill="#fda4af"/><path d="M{x + 222} 154 Q{x + 244} 158 {x + 252} 168 Q{x + 240} 174 {x + 222} 170 Z" fill="#fb7185"/><path d="M{x + 82} 173 H{x + 236} Q{x + 270} 176 {x + 282} 160" fill="none" stroke="#fbbf24" stroke-width="8"/><ellipse cx="{x + 302}" cy="150" rx="27" ry="22" fill="#fbbf24" stroke="#ffffff" stroke-width="2"/>')
            p.append(_lines(x + 302, 155, ["bulb"], 15.5, 18, "#451a03", "middle") + _lines(x + 252, 116, ["short soft palate"], 15, 18, "#fecdd3", "middle"))
        else:
            p.append(f'<path d="M{x + 56} 154 H{x + 122} V170 H{x + 56} Z M{x + 174} 154 H{x + 222} V170 H{x + 174} Z" fill="#fda4af"/><path d="M{x + 222} 154 Q{x + 280} 160 {x + 300} 206 Q{x + 288} 212 {x + 278} 200 Q{x + 258} 174 {x + 222} 170 Z" fill="#fb7185"/><path d="M{x + 82} 173 H{x + 126} V156 H{x + 170} V173 H{x + 218} V181 H{x + 82} Z" fill="#fbbf24"/>')
            p.append(_lines(x + 148, 144, ["defect closed"], 15, 18, "#fde68a", "middle"))
        p.append(f'<path d="M{x + 84} 282 Q{x + 100} 218 {x + 190} 214 Q{x + 270} 220 {x + 290} 282 Z" fill="#e11d48"/>')
        p.append(_lines(x + 186, 256, ["tongue"], 15.5, 18, "#ffffff", "middle") + _lines(x + 96, 116, ["nose"], 15.5, 18, "#94a3b8", "middle"))
    for i, (a, b, d, c) in enumerate((("STAGE I", "0-18 months", "feeding, until lip repair", "#34d399"), ("STAGE II", "18 months-5 years", "three speech appliances", "#fbbf24"), ("STAGE III", "6-10 or 11 years", "interim, adjust for eruption", "#fb923c"))):
        p.append(_box(20 + i * 264, 312, 252, 88, c, [(a, "#ffffff", True), (b, "#fde68a", True), (d, "#e2e8f0", False)], 16))
    p.append(_box(20, 412, 780, 74, "#f43f5e", [("INFANT APPLIANCE: HOLDS OROGASTRIC AND OROTRACHEAL TUBES", "#ffffff", True), ("prevents palatal groove, acquired cleft and blocked nares", "#e2e8f0", False)], 16))
    return "".join(p) + '</svg>'


def _svg_ch72_face():
    p = [_SVG_OPEN.format(w=820, h=480), _TITLE.format(x=410, t="MAP OF MAXILLOFACIAL PROSTHESES (TPD p880-881)")]
    p.append(_panel(20, 48, 470, 416, "FACE AND SKULL", "#38bdf8"))
    p.append('<path d="M160 214 Q156 100 255 92 Q354 100 350 214 Q352 300 318 356 Q255 416 192 356 Q158 300 160 214 Z" fill="#fcd5b5" stroke="#b45309" stroke-width="2"/><path d="M160 210 Q138 200 142 236 Q148 268 164 262 Z M350 210 Q372 200 368 236 Q362 268 346 262 Z" fill="#34d399" stroke="#065f46" stroke-width="2"/>')
    p.append('<path d="M272 102 Q326 112 338 160 Q304 150 280 134 Z" fill="#94a3b8" stroke="#ffffff" stroke-width="2"/><path d="M180 268 H330 Q324 330 255 334 Q186 330 180 268 Z" fill="#fb923c" fill-opacity=".45" stroke="#c2410c" stroke-width="2" stroke-dasharray="5,4"/><ellipse cx="213" cy="214" rx="36" ry="26" fill="#a78bfa" fill-opacity=".6" stroke="#5b21b6" stroke-width="2"/><ellipse cx="213" cy="214" rx="17" ry="10" fill="#ffffff"/><circle cx="213" cy="214" r="7" fill="#78350f"/><ellipse cx="298" cy="214" rx="22" ry="12" fill="#ffffff" stroke="#78350f" stroke-width="2"/><circle cx="298" cy="214" r="11" fill="#f43f5e" stroke="#4c0519" stroke-width="2"/>')
    p.append('<path d="M246 206 L234 268 Q255 284 276 268 L264 206 Z" fill="#fbbf24" stroke="#92400e" stroke-width="2"/><path d="M222 312 Q255 300 288 312 Q255 330 222 312 Z" fill="#e11d48"/>')
    p.append('<path d="M128 176 L182 200 M128 262 L144 246 M128 316 L190 304 M384 126 L322 132 M384 200 L308 212 M384 268 L272 256" stroke="#e2e8f0" stroke-width="1.5" stroke-dasharray="4,3"/>')
    p.append(_lines(124, 164, ["ORBITAL", "socket and", "around"], 15, 18, "#ddd6fe", "end") + _lines(124, 262, ["AURICULAR"], 15, 18, "#a7f3d0", "end") + _lines(124, 312, ["MIDFACIAL", "middle", "third"], 15, 18, "#fdba74", "end") + _lines(388, 124, ["SKULL PLATE", "implanted"], 15, 18, "#e2e8f0") + _lines(388, 198, ["OCULAR", "eyeball only"], 15, 18, "#fecdd3") + _lines(388, 272, ["NASAL"], 15, 18, "#fde68a"))
    p.append(_lines(255, 438, ["SOMATO: fingers, breasts, soft tissue"], 16, 20, "#ffffff", "middle"))
    p.append(_panel(502, 48, 298, 236, "ORAL TYPES", "#fbbf24"))
    p.append(_lines(520, 100, ["obturator: palate defect", "mandibular resection: jaw", "cleft palate: cleft, fistula", "palatal augmentation: tongue", "speech aid: neurologic", "trismus appliance: opening"], 15.5, 31, "#e2e8f0"))
    p.append(_panel(502, 296, 298, 168, "FIVE OBJECTIVES", "#34d399"))
    p.append(_lines(520, 344, ["1. esthetics", "2. function", "3. tissue protection", "4. healing", "5. psychologic therapy"], 15.5, 25, "#e2e8f0"))
    return "".join(p) + '</svg>'


def _svg_ch01_aims():
    import math
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="AIMS OF PEDODONTICS AND THE WORK OF PRIMARY TEETH (TPD4 p40)")]
    cx, cy = 300, 272
    aims = [("1. WHOLE CHILD", "general health"), ("2. ORAL HEALTH", "from the mother"), ("3. EARLY CARE", "from birth"), ("4. RESTORE MOUTH", "highest standard"), ("5. DENTITION", "observe, control"), ("6. PAIN RELIEF", "when needed"), ("7. KNOWLEDGE", "educate all"), ("8. ATTITUDE", "positive"), ("9. TOOTH LOSS", "tissue harmony"), ("10. SPECIAL", "without bias")]
    cols = ["#f43f5e", "#fbbf24", "#38bdf8", "#34d399", "#a78bfa"]
    for i, (a, b) in enumerate(aims):
        t = math.radians(-90 + i * 36)
        x, y = cx + 232 * math.cos(t), cy + 178 * math.sin(t)
        c = cols[i % 5]
        p.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#475569" stroke-width="2"/>')
        p.append(_box(round(x - 66, 1), round(y - 23, 1), 132, 46, c, [(a, c, True), (b, "#e2e8f0", False)], 12))
    p.append(f'<circle cx="{cx}" cy="{cy}" r="48" fill="#4c0519" stroke="#f43f5e" stroke-width="2"/><text x="{cx}" y="{cy - 2}" fill="#fda4af" font-size="15" font-weight="700" text-anchor="middle">CHILD</text><text x="{cx}" y="{cy + 16}" fill="#e2e8f0" font-size="12" text-anchor="middle">at the hub</text>')
    p.append(_panel(604, 90, 196, 330, "PRIMARY TEETH", "#34d399"))
    for i, (a, b) in enumerate([("CHEW", "good nutrition"), ("SPEAK", "speech development"), ("SPACE", "for permanent teeth"), ("SMILE", "feel good")]):
        p.append(_box(618, 130 + i * 60, 168, 48, "#34d399", [(a, "#34d399", True), (b, "#e2e8f0", False)], 12.5))
    p.append(_lines(702, 390, ["Keep until lost naturally"], 12, 16, "#fbbf24", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch01_triangle():
    p = [_SVG_OPEN.format(w=820, h=510), _TITLE.format(x=410, t="PEDODONTIC TRIANGLE AND ITS VARIANTS (TPD4 p40-42)")]

    def two(x1, y1, x2, y2, col="#fbbf24"):
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2"/>'
                + _arrow(x1, y1, x1 + (mx - x1) * 0.8, y1 + (my - y1) * 0.8, col) + _arrow(x2, y2, x2 + (mx - x2) * 0.8, y2 + (my - y2) * 0.8, col))

    def tri(c, f, d, col):
        o = two(*c, *f, col) + two(*c, *d, col) + two(*f, *d, col)
        for (x, y), t, k in ((c, "Child", -10), (f, "Family", 20), (d, "Dentist", 20)):
            o += f'<circle cx="{x}" cy="{y}" r="5" fill="{col}"/><text x="{x}" y="{y + k}" fill="#e2e8f0" font-size="12" font-weight="700" text-anchor="middle">{t}</text>'
        return o

    p.append(_panel(20, 48, 250, 216, "CONVENTIONAL: Wright 1975", "#fbbf24"))
    p.append(tri((145, 98), (75, 219), (215, 219), "#fbbf24"))
    p.append('<text x="145" y="256" fill="#94a3b8" font-size="11" text-anchor="middle">Equilateral, reciprocal arrows</text>')
    p.append(_panel(285, 48, 250, 216, "MODIFIED: McDonald 2004", "#38bdf8"))
    p.append(tri((410, 98), (340, 219), (480, 219), "#38bdf8"))
    p.append('<circle cx="410" cy="180" r="25" fill="#0c4a6e" stroke="#38bdf8"/><text x="410" y="184" fill="#e2e8f0" font-size="11" font-weight="700" text-anchor="middle">Society</text>')
    p.append('<text x="410" y="256" fill="#94a3b8" font-size="11" text-anchor="middle">Society comes to the center</text>')
    p.append(_panel(20, 280, 250, 216, "ISOSCELES", "#f43f5e"))
    p.append(tri((145, 330), (100, 448), (190, 448), "#f43f5e"))
    p.append('<text x="145" y="487" fill="#94a3b8" font-size="11" text-anchor="middle">Authoritative or over indulgent parent</text>')
    p.append(_panel(285, 280, 250, 216, "RIGHT-ANGLED", "#a78bfa"))
    p.append(tri((345, 330), (345, 448), (485, 448), "#a78bfa"))
    p.append('<text x="410" y="487" fill="#94a3b8" font-size="11" text-anchor="middle">Neglecting parent</text>')
    p.append(_panel(550, 48, 250, 448, "TREATMENT MODEL", "#34d399"))
    p.append('<text x="675" y="92" fill="#94a3b8" font-size="11.5" text-anchor="middle">Padmanabhan et al.: a square</text>')
    p.append('<rect x="595" y="180" width="160" height="180" fill="none" stroke="#34d399" stroke-width="2"/>')
    p.append('<circle cx="675" cy="270" r="30" fill="#4c0519" stroke="#f43f5e" stroke-width="2"/><text x="675" y="275" fill="#fda4af" font-size="13" font-weight="700" text-anchor="middle">Child</text>')
    for x, y in ((595, 180), (755, 180), (595, 360), (755, 360)):
        dx, dy = 675 - x, 270 - y
        p.append(_arrow(x, y, x + dx * 0.68, y + dy * 0.68, "#34d399"))
    for x, y, a in ((600, 148, "Pedo dentist"), (750, 148, "Society"), (600, 382, "Parents"), (750, 382, "Pediatrician")):
        p.append(f'<text x="{x}" y="{y + 14}" fill="#fbbf24" font-size="12" font-weight="700" text-anchor="middle">{a}</text>')
    p.append('<text x="675" y="196" fill="#e2e8f0" font-size="11" text-anchor="middle">Prevention</text><text x="675" y="352" fill="#e2e8f0" font-size="11" text-anchor="middle">Risk assessment</text>')
    p.append('<text transform="translate(588 270) rotate(-90)" fill="#e2e8f0" font-size="11" text-anchor="middle">Behavior management</text><text transform="translate(770 270) rotate(-90)" fill="#e2e8f0" font-size="11" text-anchor="middle">Child psychology</text>')
    p.append(_lines(675, 426, ["Corners: four people", "Sides: four principles", "Center: the child"], 12, 20, "#94a3b8", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch01_history():
    p = [_SVG_OPEN.format(w=820, h=540), _TITLE.format(x=410, t="TWO TIMELINES OF PEDODONTICS (TPD4 p44; TOP p9-11)")]
    for x, head, col, rows in [(20, "WORLD", "#38bdf8", [("1563", "Eustachius: both dentitions"), ("1763", "Hurlock: first book"), ("1764", "Bunon: Father of Pedodontics"), ("1865", "First child clinic, Strasburg"), ("1926", "Harris: Detroit study club"), ("1927", "AAPDC"), ("1940", "ASDC"), ("1947", "AAP founded"), ("1969", "IADC, congress in Sienna"), ("1984", "AAP becomes AAPD"), ("1993", "IAPD congress, Chicago")]),
                               (416, "INDIA", "#fbbf24", [("1920", "Calcutta college, Dr R Ahmed"), ("1920", "LDSc introduced"), ("1926", "LDSc lengthened"), ("1935", "BDS, 4 years"), ("1948", "Dentist Act, 29 March"), ("1950", "Amritsar starts pedodontics"), ("1978", "Undergraduate subject"), ("1979", "ISPPD, Dr BR Vacher"), ("1982", "Affiliate of IADC"), ("1988", "Separate entity, DCI (TOP)")])]:
        p.append(_panel(x, 48, 384, 474, head, col))
        n = len(rows)
        p.append(f'<line x1="{x + 86}" y1="92" x2="{x + 86}" y2="{92 + (n - 1) * 40}" stroke="{col}" stroke-width="3"/>')
        for i, (a, b) in enumerate(rows):
            y = 92 + i * 40
            hot = a in ("1764", "1950", "1979", "1984")
            p.append(f'<circle cx="{x + 86}" cy="{y}" r="7" fill="{"#f43f5e" if hot else col}"/><text x="{x + 70}" y="{y + 5}" fill="{col}" font-size="14" font-weight="700" text-anchor="end">{a}</text><text x="{x + 104}" y="{y + 5}" fill="#e2e8f0" font-size="13.5">{b}</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch01_emblem_scope():
    import math
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="ISPPD EMBLEM AND SCOPE OF PEDODONTICS (TPD4 p42; TOP p12)")]
    p.append(_panel(20, 48, 330, 404, "EMBLEM: KEYES TRIAD", "#f43f5e"))
    for x, y, c, t, tx, ty in ((185, 170, "#f43f5e", "TOOTH", 185, 138), (138, 250, "#38bdf8", "BACTERIA", 112, 276), (232, 250, "#fbbf24", "DIET", 258, 276)):
        p.append(f'<circle cx="{x}" cy="{y}" r="76" fill="{c}" fill-opacity="0.18" stroke="{c}" stroke-width="2"/><text x="{tx}" y="{ty}" fill="{c}" font-size="13" font-weight="700" text-anchor="middle">{t}</text>')
    p.append('<path d="M185 190 L212 241 L158 241 Z" fill="#4c0519" stroke="#fda4af" stroke-width="2"/><text x="185" y="231" fill="#ffffff" font-size="10.5" font-weight="700" text-anchor="middle">caries</text>')
    p.append(_lines(185, 352, ["Triangle: delta, and child-parent-dentist", "Staff: authority", "Two serpents: healing", "Wings, 6 small and 3 large: knowledge"], 12.5, 24, "#e2e8f0", "middle"))
    p.append('<ellipse cx="585" cy="250" rx="215" ry="196" fill="#101a33" stroke="#34d399" stroke-width="2"/>')
    f = ["Preventive dentistry", "Cariology", "Radiology", "Oral medicine", "Restorative", "Immunology", "Neonatology", "Child psychology", "Preventive ortho", "Endodontics", "Periodontics", "Allied health", "Special care", "Materials", "Rehabilitation", "Oral surgery"]
    left, right = f[:8], f[8:]
    for i in range(8):
        y = 106 + i * 41 + (0 if i < 4 else 8)
        off = 0 if 2 <= i <= 5 else 26
        for s, t in ((-1, left[i]), (1, right[i])):
            x = 585 + s * (118 - off * 1.2)
            p.append(f'<text x="{x:.0f}" y="{y}" fill="#e2e8f0" font-size="12.5" text-anchor="middle">{t}</text>')
    p.append('<ellipse cx="585" cy="250" rx="54" ry="22" fill="#064e3b" stroke="#34d399" stroke-width="2"/><text x="585" y="254" fill="#ffffff" font-size="11.5" font-weight="700" text-anchor="middle">PEDODONTICS</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch02_road():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="THE ROAD TO THE FIRST DENTAL VISIT (TPD4 p47-49)")]
    p.append(_arrow(760, 92, 60, 92, "#94a3b8"))
    for x, a, b, col in ((690, "3 YEARS", "Traditional", "#94a3b8"), (480, "12 MONTHS", "Nowak 1997: no later", "#fbbf24"), (265, "+ 6 MONTHS", "AAPD 1986: after first tooth", "#38bdf8"), (100, "6 MONTHS", "Now: tooth erupts", "#34d399")):
        p.append(f'<circle cx="{x}" cy="92" r="11" fill="{col}"/><text x="{x}" y="70" fill="{col}" font-size="14" font-weight="700" text-anchor="middle">{a}</text><text x="{x}" y="124" fill="#e2e8f0" font-size="12" text-anchor="middle">{b}</text>')
    p.append(_panel(20, 146, 250, 306, "1. MAILING", "#38bdf8"))
    p.append(_lines(36, 196, ["Be as casual as possible", "Tell the child the day before", "or that morning", "Dentist will count the teeth", "No unfavorable talk at home", "Explain what will be done", "", "Not: it will not hurt", "Not: a bribe"], 13, 27))
    p.append(_panel(285, 146, 250, 306, "2. MODELING: Bandura 1967", "#fbbf24"))
    p.append(_box(299, 184, 222, 118, "#fbbf24", [("AUDIOVISUAL", "#fbbf24", True), ("Film before the visit", "#e2e8f0", False), ("Plus: nothing negative", "#34d399", False), ("Minus: cost, impersonal", "#fda4af", False)], 13))
    p.append(_box(299, 316, 222, 122, "#fbbf24", [("LIVE", "#fbbf24", True), ("Older sibling, same sex", "#e2e8f0", False), ("Better than a parent", "#34d399", False), ("Minus: may misbehave", "#fda4af", False)], 13))
    p.append(_panel(550, 146, 250, 306, "3. THE VISIT", "#34d399"))
    p.append(_lines(566, 196, ["Mutual assessment session", "Early in the day", "Short and enjoyable", "Nothing painful", "", "Avoid the words:", "shot, needle, hurt,", "X-ray, drill"], 13, 27))
    p.append(_arrow(271, 300, 284, 300, "#e2e8f0"))
    p.append(_arrow(536, 300, 549, 300, "#e2e8f0"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch02_knee():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="KNEE TO KNEE EXAMINATION AND FIRST VISIT STEPS (TPD4 p49-51)")]
    p.append(_panel(20, 48, 440, 404, "TOP VIEW", "#fbbf24"))
    # parent on the left, dentist on the right, knees meeting
    p.append('<g fill="#1e3a5f" stroke="#38bdf8" stroke-width="2"><rect x="104" y="196" width="140" height="42" rx="20"/><rect x="104" y="272" width="140" height="42" rx="20"/><ellipse cx="88" cy="255" rx="34" ry="76"/><circle cx="84" cy="255" r="26"/></g>')
    p.append('<g fill="#3b2a12" stroke="#fbbf24" stroke-width="2"><rect x="236" y="196" width="140" height="42" rx="20"/><rect x="236" y="272" width="140" height="42" rx="20"/><ellipse cx="392" cy="255" rx="34" ry="76"/><circle cx="396" cy="255" r="26"/></g>')
    p.append('<g fill="#4c0519" stroke="#fb7185" stroke-width="2"><rect x="176" y="228" width="122" height="54" rx="26"/><path d="M182 238 L134 226 M182 272 L134 284" stroke-width="12" stroke-linecap="round"/><path d="M262 230 L228 206 M262 280 L228 304" stroke-width="9" stroke-linecap="round"/><circle cx="322" cy="255" r="27"/></g>')
    p.append('<text x="84" y="260" fill="#ffffff" font-size="11" font-weight="700" text-anchor="middle">Parent</text><text x="396" y="260" fill="#ffffff" font-size="11" font-weight="700" text-anchor="middle">Dentist</text><text x="322" y="260" fill="#ffffff" font-size="12" font-weight="700" text-anchor="middle">Head</text><text x="232" y="260" fill="#ffffff" font-size="12" font-weight="700" text-anchor="middle">Child</text>')
    p.append('<path d="M322 226 L322 128" stroke="#94a3b8" stroke-dasharray="4 3"/><text x="322" y="118" fill="#e2e8f0" font-size="13" text-anchor="middle">Head cradled on the dentist\'s lap</text>')
    p.append('<path d="M150 292 L150 360" stroke="#94a3b8" stroke-dasharray="4 3"/><text x="160" y="376" fill="#e2e8f0" font-size="13" text-anchor="middle">Parent restrains gently</text>')
    p.append(_lines(240, 412, ["No dental chair needed. Parental contact calms.", "Crying is expected below 30-36 months."], 13, 22, "#fbbf24", "middle"))
    p.append(_panel(476, 48, 324, 404, "FIRST VISIT: FIVE STEPS", "#34d399"))
    for i, (a, b) in enumerate([("1. HISTORY", "Social, dental, medical"), ("2. EXAMINATION", "Extraoral, intraoral"), ("3. RADIOGRAPHS", "If required"), ("4. EXPLAIN TO PARENTS", "Aims, toothbrush, cost, visits"), ("5. SIMPLE PROCEDURES", "Pain, prophylaxis, fluoride")]):
        p.append(_box(492, 86 + i * 71, 292, 54, "#34d399", [(a, "#34d399", True), (b, "#e2e8f0", False)], 13))
        if i < 4:
            p.append(_arrow(638, 141 + i * 71, 638, 156 + i * 71, "#e2e8f0"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch03_home():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="THE DENTAL HOME: SEVEN CHARACTERISTICS (TPD4 p53-54)")]
    p.append('<path d="M410 50 L790 176 H30 Z" fill="#4c0519" stroke="#f43f5e" stroke-width="2.5"/>')
    p.append('<text x="410" y="108" fill="#fda4af" font-size="15" font-weight="700" text-anchor="middle">ONGOING RELATIONSHIP</text><text x="410" y="131" fill="#e2e8f0" font-size="13" text-anchor="middle">dentist and patient, all aspects of oral care</text><text x="410" y="157" fill="#fbbf24" font-size="14" font-weight="700" text-anchor="middle">Begins no later than 12 months; includes referral</text>')
    p.append('<rect x="62" y="182" width="696" height="262" fill="#101a33" stroke="#94a3b8" stroke-width="2"/>')
    b = [("ACCESSIBLE", "Near home, payment easy", "#38bdf8"), ("FAMILY CENTERED", "Information shared", "#fbbf24"), ("CONTINUOUS", "Infancy to adolescence", "#34d399"), ("COMPREHENSIVE", "24 h, 7 days, all levels", "#a78bfa"), ("COORDINATED", "Records centralized", "#f43f5e"), ("COMPASSIONATE", "Concern shown", "#38bdf8"), ("CULTURALLY COMPETENT", "Background respected", "#fbbf24")]
    for i, (a, t, c) in enumerate(b):
        r, k = divmod(i, 3)
        w = 218 if r < 2 else 676
        x = 72 + k * 229 if r < 2 else 72
        p.append(_box(x, 194 + r * 82, w, 70, c, [(a, c, True), (t, "#e2e8f0", False)], 14))
    p.append(_lines(410, 468, ["Medical home: American Academy of Pediatrics, 1992. Dental home: Nowak, 1999.", "It is a philosophy, not only a building."], 13, 20, "#94a3b8", "middle"))
    p.append('</svg>')
    return "".join(p)


def _svg_ch03_home_hub():
    import math
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="WHAT THE DENTAL HOME DOES (TPD4 p55)")]
    cx, cy = 410, 262
    sp = [("RISK-BASED PREVENTION", "Early intervention", "#34d399"), ("GUIDANCE", "Growth, risk factors", "#fbbf24"), ("ORTHODONTIC REFERRAL", "At the right time", "#38bdf8"), ("PHYSICIAN", "Growth changes seen", "#a78bfa"), ("EMERGENCY CARE", "During or after hours", "#f43f5e"), ("OWN RECALL", "By risk, not fixed", "#34d399"), ("SPECIAL NEEDS", "Trained, welcoming staff", "#fbbf24"), ("TRACKING", "Sealants, eruption", "#38bdf8")]
    for i, (a, b, c) in enumerate(sp):
        t = math.radians(-90 + i * 45)
        x, y = cx + 292 * math.cos(t), cy + 176 * math.sin(t)
        p.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="{c}" stroke-width="2"/>')
        p.append(_box(round(x - 100), round(y - 28), 200, 56, c, [(a, c, True), (b, "#e2e8f0", False)], 13))
    p.append(f'<path d="M{cx - 74} {cy + 50} V{cy - 12} L{cx} {cy - 66} L{cx + 74} {cy - 12} V{cy + 50} Z" fill="#4c0519" stroke="#f43f5e" stroke-width="2.5"/><text x="{cx}" y="{cy + 4}" fill="#fda4af" font-size="15" font-weight="700" text-anchor="middle">DENTAL</text><text x="{cx}" y="{cy + 24}" fill="#fda4af" font-size="15" font-weight="700" text-anchor="middle">HOME</text>')
    p.append('</svg>')
    return "".join(p)


def _svg_ch04_plan():
    p = [_SVG_OPEN.format(w=820, h=500), _TITLE.format(x=410, t="FLOOR PLAN OF A PEDODONTIC CLINIC (TPD4 p57-58, p62)")]
    def room(x, y, w, h, c, t, sub=()):
        o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" fill-opacity="0.16" stroke="{c}" stroke-width="2.5"/><text x="{x + w / 2}" y="{y + 28}" fill="{c}" font-size="15" font-weight="700" text-anchor="middle">{t}</text>'
        return o + _lines(x + w / 2, y + 50, sub, 12.5, 18, "#e2e8f0", "middle")
    p.append(room(100, 54, 290, 176, "#f472b6", "1. PLAY AREA", ["Fish tank, slide,", "free space"]))
    p.append(room(390, 54, 350, 176, "#38bdf8", "2. WAITING AREA", ["Books and games for", "elder children, parents"]))
    p.append('<rect x="670" y="54" width="70" height="56" fill="#020617" stroke="#94a3b8"/><text x="705" y="78" fill="#cbd5e1" font-size="11" text-anchor="middle">Rest</text><text x="705" y="93" fill="#cbd5e1" font-size="11" text-anchor="middle">room</text>')
    p.append('<rect x="300" y="172" width="200" height="58" fill="#7c2d12" stroke="#fb923c" stroke-width="2.5"/><text x="400" y="206" fill="#fed7aa" font-size="15" font-weight="700" text-anchor="middle">FRONT DESK</text>')
    p.append(room(550, 230, 190, 212, "#cbd5e1", "3. CONSULTING", ["Meet, history,", "talk to parents"]))
    p.append(room(230, 230, 320, 212, "#fbbf24", "4. OPERATORY", ["Isolated; shown last"]))
    p.append(room(100, 230, 130, 212, "#a78bfa", "STAFF AREA", ["Sterilization", "Storage", "Mini lab"]))
    p.append('<rect x="350" y="318" width="76" height="92" rx="14" fill="#1e3a5f" stroke="#38bdf8" stroke-width="2"/><circle cx="388" cy="336" r="13" fill="#fda4af"/><text x="388" y="384" fill="#e2e8f0" font-size="12" text-anchor="middle">Chair</text>')
    p.append(_arrow(40, 142, 112, 142, "#34d399") + '<text x="56" y="130" fill="#34d399" font-size="14" font-weight="700" text-anchor="middle">ENTRY</text>')
    p.append(_arrow(350, 142, 430, 142, "#34d399"))
    p.append(_arrow(645, 180, 645, 236, "#34d399"))
    p.append(_arrow(610, 372, 500, 372, "#34d399"))
    p.append(_arrow(262, 300, 262, 214, "#f43f5e") + '<text x="262" y="204" fill="#f43f5e" font-size="14" font-weight="700" text-anchor="middle">EXIT</text>')
    p.append('<text x="410" y="474" fill="#94a3b8" font-size="13" text-anchor="middle">Horse-shoe traffic: in by one door, out by a second. The front desk adjoins the play area.</text></svg>')
    return "".join(p)


def _svg_ch04_likes():
    p = [_SVG_OPEN.format(w=820, h=490), _TITLE.format(x=410, t="WHAT CHILDREN LIKE AND DISLIKE (TPD4 p58; TOP p41)")]
    p.append('<text x="298" y="70" fill="#34d399" font-size="15" font-weight="700" text-anchor="middle">LIKE</text><text x="636" y="70" fill="#f43f5e" font-size="15" font-weight="700" text-anchor="middle">DISLIKE</text>')
    rows = [("SIGHT", ["Bright colors, cartoons", "Tray with 1-2 mirrors"], ["Gray, brown, bright light", "Loaded tray, needle"]),
            ("SOUND", ["Light music", "Own name, praise"], ["Air-rotor, compressor", "Scolding, comparison"]),
            ("SMELL, TASTE", ["Flavored materials", "Clean hands and breath"], ["Eugenol, spirit", "Bitter anesthetic"]),
            ("TOUCH, SPACE", ["Open space, a pat or clap", "Chair up and down"], ["Restricted seat, too close", "Chair moving backward"]),
            ("WORDS", ["Honest, simple words", "I like children who ..."], ["Pain, blood, drill", "Being cheated"])]
    for i, (s, a, b) in enumerate(rows):
        y = 84 + i * 78
        p.append(f'<rect x="20" y="{y}" width="110" height="68" rx="8" fill="#4c0519" stroke="#f43f5e"/><text x="75" y="{y + 39}" fill="#fda4af" font-size="12" font-weight="700" text-anchor="middle">{s}</text>')
        p.append(_box(140, y, 320, 68, "#34d399", [(a[0], "#e2e8f0", False), (a[1], "#e2e8f0", False)], 14))
        p.append(_box(476, y, 324, 68, "#f43f5e", [(b[0], "#e2e8f0", False), (b[1], "#e2e8f0", False)], 14))
    p.append('</svg>')
    return "".join(p)


def _svg_ch04_chair():
    p = [_SVG_OPEN.format(w=820, h=470), _TITLE.format(x=410, t="CHILD IN THE CONTOUR CHAIR: FOUR HANDED DENTISTRY (TOP p39-40)")]
    p.append('<g fill="none" stroke="#64748b" stroke-width="3"><path d="M60 392 H540"/></g>')
    p.append('<path d="M110 286 Q150 266 190 280 L380 280 Q420 278 462 250 L478 262 Q440 300 392 304 L130 306 Z" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="270" y="304" width="34" height="80" fill="#334155"/><rect x="236" y="380" width="102" height="12" rx="4" fill="#475569"/>')
    p.append('<g fill="#be123c" stroke="#fb7185" stroke-width="2"><circle cx="148" cy="250" r="24"/><rect x="172" y="242" width="124" height="36" rx="17"/><path d="M292 260 L392 260 L456 234" fill="none" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/></g>')
    p.append('<g fill="#1e3a5f" stroke="#38bdf8" stroke-width="2"><circle cx="120" cy="136" r="22"/><path d="M100 160 Q120 152 142 160 L150 222 H92 Z"/></g><path d="M140 176 L166 226" stroke="#38bdf8" stroke-width="9" stroke-linecap="round"/><text x="120" y="102" fill="#38bdf8" font-size="14" font-weight="700" text-anchor="middle">Dentist, seated</text>')
    p.append('<g fill="#3b2a12" stroke="#fbbf24" stroke-width="2"><circle cx="304" cy="136" r="22"/><path d="M284 160 Q304 152 326 160 L332 222 H278 Z"/></g><path d="M288 176 L222 226" stroke="#fbbf24" stroke-width="9" stroke-linecap="round"/><text x="320" y="102" fill="#fbbf24" font-size="14" font-weight="700" text-anchor="middle">Assistant, across the chair</text>')
    p.append('<path d="M228 224 L228 190 L420 172" fill="none" stroke="#94a3b8" stroke-dasharray="4 3"/><text x="426" y="170" fill="#e2e8f0" font-size="12.5">Arm just above</text><text x="426" y="187" fill="#e2e8f0" font-size="12.5">the chest: security</text>')
    p.append('<text x="486" y="236" fill="#e2e8f0" font-size="12.5">Feet slightly up</text><text x="300" y="424" fill="#94a3b8" font-size="13" text-anchor="middle">Child supine, body parallel to the floor</text><text x="300" y="446" fill="#94a3b8" font-size="12" text-anchor="middle">Seen from the side; dentist and assistant face each other</text>')
    p.append(_panel(596, 48, 204, 404, "CLINIC NUMBERS", "#34d399"))
    p.append(_lines(612, 100, ["Door knob: about 5 ft", "Quiet rooms: 1, better 2", "Sinks: graduated height", "Floor: hard under chair", "Location: ground, first", "Faucets: foot or auto", "", "Keep out of sight:", "syringe, bur block,", "forceps, trash", "", "Fit the equipment", "to the child."], 13, 25))
    p.append('</svg>')
    return "".join(p)


def generate_svg_schematic(ch_id, title=""):
    """Return an original inline SVG schematic by topic ID, or an empty string if unknown."""
    if "intro_ch04_clinic_design" in ch_id:
        return _svg_ch04_plan()
    if "intro_ch04_child_likes_parents" in ch_id:
        return _svg_ch04_likes()
    if "intro_ch04_equipment_considerations" in ch_id:
        return _svg_ch04_chair()
    if "intro_ch03_dental_home_concept" in ch_id:
        return _svg_ch03_home()
    if "intro_ch03_dental_home_advantages" in ch_id:
        return _svg_ch03_home_hub()
    if "intro_ch02_timing_preappointment" in ch_id:
        return _svg_ch02_road()
    if "intro_ch02_procedures_infant_examination" in ch_id:
        return _svg_ch02_knee()
    if "intro_ch01_definitions_aims" in ch_id:
        return _svg_ch01_aims()
    if "intro_ch01_pedodontic_triangle" in ch_id:
        return _svg_ch01_triangle()
    if "intro_ch01_history" in ch_id:
        return _svg_ch01_history()
    if "intro_ch01_isppd_scope" in ch_id:
        return _svg_ch01_emblem_scope()
    if "special_ch72_introduction_planning" in ch_id:
        return _svg_ch72_options()
    if "special_ch72_crowns_post_core" in ch_id:
        return _svg_ch72_crowns()
    if "special_ch72_fixed_partial_denture" in ch_id:
        return _svg_ch72_fpd()
    if "special_ch72_removable_partial_denture" in ch_id:
        return _svg_ch72_rpd()
    if "special_ch72_complete_denture_child" in ch_id:
        return _svg_ch72_steps()
    if "special_ch72_ectodermal_dysplasia" in ch_id:
        return _svg_ch72_ed()
    if "special_ch72_overdentures_immediate" in ch_id:
        return _svg_ch72_over()
    if "special_ch72_obturators_infant_appliance" in ch_id:
        return _svg_ch72_obturator()
    if "special_ch72_maxillofacial_prosthesis" in ch_id:
        return _svg_ch72_face()
    if "special_ch71_definitions_history_development" in ch_id:
        return _svg_ch71_palate()
    if "special_ch71_pathogenesis_incidence_etiology" in ch_id:
        return _svg_ch71_theories()
    if "special_ch71_classification" in ch_id:
        return _svg_ch71_classes()
    if "special_ch71_clinical_features_growth" in ch_id:
        return _svg_ch71_features()
    if "special_ch71_team_parents_counseling" in ch_id:
        return _svg_ch71_team()
    if "special_ch71_neonate_feeding" in ch_id:
        return _svg_ch71_feeding()
    if "special_ch71_treatment_stages_surgery" in ch_id:
        return _svg_ch71_surgery()
    if "special_ch71_age_branch_intervention" in ch_id:
        return _svg_ch71_lifeline()
    if "special_ch70_definition_classification" in ch_id:
        return _svg_ch70_tree()
    if "special_ch70_barriers_accessibility_prevention" in ch_id:
        return _svg_ch70_route()
    if "special_ch70_mental_retardation_down_learning" in ch_id:
        return _svg_ch70_iq_down()
    if "special_ch70_cerebral_palsy" in ch_id:
        return _svg_ch70_palsy()
    if "special_ch70_epilepsy" in ch_id:
        return _svg_ch70_seizure()
    if "special_ch70_childhood_autism" in ch_id:
        return _svg_ch70_autism()
    if "special_ch70_visual_hearing_impairment" in ch_id:
        return _svg_ch70_ear()
    if "special_ch70_heart_disease_prophylaxis" in ch_id:
        return _svg_ch70_heart()
    if "special_ch70_diabetes_mellitus" in ch_id:
        return _svg_ch70_comas()
    if "special_ch70_respiratory_renal" in ch_id:
        return _svg_ch70_renal()
    if "special_ch70_leukemia_anemias" in ch_id:
        return _svg_ch70_blood()
    if "special_ch70_hemophilia_bleeding_disorders" in ch_id:
        return _svg_ch70_factor()
    if "special_ch70_hiv_aids" in ch_id:
        return _svg_ch70_hiv()
    if "hosp_ch69_principles_pediatric_pharmacology" in ch_id:
        return _svg_ch69_infant()
    if "hosp_ch69_drug_dosage_formulas" in ch_id:
        return _svg_ch69_formulas()
    if "hosp_ch69_analgesics" in ch_id:
        return _svg_ch69_pain()
    if "hosp_ch69_antibiotic_therapy_prophylaxis" in ch_id:
        return _svg_ch69_need()
    if "hosp_ch69_common_antibiotics" in ch_id:
        return _svg_ch69_sites()
    if "hosp_ch68_definition_indications_premedication" in ch_id:
        return _svg_ch68_pillars()
    if "hosp_ch68_procedure_monitoring_discharge" in ch_id:
        return _svg_ch68_pathway()
    if "hosp_ch68_stages_complications" in ch_id:
        return _svg_ch68_guedel()
    if "hosp_ch68_anesthetic_drugs" in ch_id:
        return _svg_ch68_drugs()
    if "hosp_ch67_cpr_principles_adult" in ch_id:
        return _svg_ch67_cab()
    if "hosp_ch67_cpr_children_infants" in ch_id:
        return _svg_ch67_ages()
    if "hosp_ch66_principles_quick_reference" in ch_id:
        return _svg_ch66_pathway()
    if "hosp_ch66_syncope_shock_pressure" in ch_id:
        return _svg_ch66_syncope()
    if "hosp_ch66_allergy_anaphylaxis" in ch_id:
        return _svg_ch66_allergy()
    if "hosp_ch66_respiratory_emergencies" in ch_id:
        return _svg_ch66_choking()
    if "hosp_ch66_cardiac_stroke" in ch_id:
        return _svg_ch66_chest()
    if "hosp_ch66_diabetic_adrenal_epilepsy" in ch_id:
        return _svg_ch66_sugar()
    if "hosp_ch66_drug_toxicity_hypochlorite" in ch_id:
        return _svg_ch66_naocl()
    if "surg_ch64_principles_flaps_sutures" in ch_id:
        return _svg_ch64_flap()
    if "surg_ch64_mucocele_ranula" in ch_id:
        return _svg_ch64_ranula()
    if "surg_ch64_frenectomy_ankyloglossia" in ch_id:
        return _svg_ch64_frenum()
    if "surg_ch64_cysts_supernumerary" in ch_id:
        return _svg_ch64_cyst()
    if "surg_ch64_osteomyelitis" in ch_id:
        return _svg_ch64_osteo()
    if "surg_ch64_apicoectomy" in ch_id:
        return _svg_ch64_apico()
    if "surg_ch62_indications_contraindications" in ch_id:
        return _svg_ch62_decision()
    if "surg_ch62_principles_techniques" in ch_id:
        return _svg_ch62_principles()
    if "surg_ch62_primary_teeth" in ch_id:
        return _svg_ch62_primary()
    if "surg_ch62_complications_postop" in ch_id:
        return _svg_ch62_postop()
    if "surg_ch61_basics_mechanism" in ch_id:
        return _svg_ch61_molecule()
    if "surg_ch61_agents_doses" in ch_id:
        return _svg_ch61_doses()
    if "surg_ch61_infiltration_maxillary" in ch_id:
        return _svg_ch61_palate()
    if "surg_ch61_mandibular_blocks" in ch_id:
        return _svg_ch61_foramen()
    if "surg_ch61_topical_recent_trends" in ch_id:
        return _svg_ch61_wand()
    if "surg_ch61_complications" in ch_id:
        return _svg_ch61_toxicity()
    if "surg_ch60_ppe_hand_hygiene" in ch_id:
        return _svg_ch60_ppe()
    if "surg_ch60_sterilization_disinfection" in ch_id:
        return _svg_ch60_cycle()
    if "surg_ch60_biowaste_osha" in ch_id:
        return _svg_ch60_waste()
    if "growth_ch13_factors" in ch_id:
        return _svg_ch13_factors()
    if "growth_ch13_pattern_scammon" in ch_id:
        return _svg_ch13_scammon()
    if "growth_ch13_spurts_trends" in ch_id:
        return _svg_ch13_spurts()
    if "growth_ch13_methods" in ch_id:
        return _svg_ch13_methods()
    if "growth_ch13_assessment_ages" in ch_id:
        return _svg_ch13_somatotypes()
    if "growth_ch13_skeletal_age" in ch_id:
        return _svg_ch13_hand()
    if "growth_ch13_dental_age" in ch_id:
        return _svg_ch13_demirjian()
    if "growth_ch13_forecasting" in ch_id:
        return _svg_ch13_forecast()
    if "growth_ch12_prenatal_periods" in ch_id:
        return _svg_ch12_timeline()
    if "growth_ch12_face_palate" in ch_id:
        return _svg_ch12_face()
    if "growth_ch12_maxilla" in ch_id:
        return _svg_ch12_maxilla()
    if "growth_ch12_mandible" in ch_id:
        return _svg_ch12_mandible()
    if "growth_ch12_neonatal_skull" in ch_id:
        return _svg_ch12_fontanelles()
    if "growth_ch12_newborn_features" in ch_id:
        return _svg_ch12_swallow()
    if "growth_ch11_definitions_principles" in ch_id:
        return _svg_ch11_enlow_v()
    if "growth_ch11_genetic_scott_sicher" in ch_id:
        return _svg_ch11_septum()
    if "growth_ch11_functional_matrix" in ch_id:
        return _svg_ch11_matrix_tree()
    if "growth_ch11_limborgh_cybernetics" in ch_id:
        return _svg_ch11_limborgh()
    if "growth_ch10_motor_milestones" in ch_id:
        return _svg_ch10_ladder()
    if "growth_ch10_language_social" in ch_id:
        return _svg_ch10_language_social()
    if "growth_ch10_reflexes_red_flags" in ch_id:
        return _svg_ch10_reflex_bars()
    if "growth_ch10_age_chart" in ch_id:
        return _svg_ch10_shapes()
    if "growth_ch10_puberty_prediction" in ch_id:
        return _svg_ch10_velocity()
    if "dent_ch17_anterior_morphology" in ch_id:
        return _svg_ch17_anterior()
    if "dent_ch17_molar_morphology" in ch_id:
        return _svg_ch17_molars()
    if "dent_ch17_number_size" in ch_id:
        return _svg_ch17_number()
    if "dent_ch17_shape" in ch_id:
        return _svg_ch17_shape()
    if "dent_ch17_structure" in ch_id:
        return _svg_ch17_structure()
    if "dent_ch16_gum_pads" in ch_id:
        return _svg_ch16_gumpads()
    if "dent_ch16_primary_dentition" in ch_id:
        return _svg_ch16_spaces()
    if "dent_ch16_terminal_planes" in ch_id:
        return _svg_ch16_planes()
    if "dent_ch16_mixed_dentition" in ch_id:
        return _svg_ch16_leeway()
    if "dent_ch16_self_correcting" in ch_id:
        return _svg_ch16_duckling()
    if "dent_ch16_permanent_andrews" in ch_id:
        return _svg_ch16_keys()
    if "dent_ch15_teething_signs" in ch_id:
        return _svg_ch15_signs()
    if "dent_ch15_teething_management" in ch_id:
        return _svg_ch15_ladder()
    if "dent_ch15_eruption_problems" in ch_id:
        return _svg_ch15_problems()
    if "dent_ch15_natal_neonatal" in ch_id:
        return _svg_ch15_hebling()
    if "dent_ch14_evolution_development" in ch_id:
        return _svg_ch14_nolla()
    if "dent_ch14_eruption_phases" in ch_id:
        return _svg_ch14_phases()
    if "dent_ch14_eruption_theories" in ch_id:
        return _svg_ch14_follicle()
    if "dent_ch14_shedding" in ch_id:
        return _svg_ch14_shedding()
    if "dent_ch14_chronology" in ch_id:
        return _svg_ch14_timeline()
    if "dent_ch14_dental_age_factors" in ch_id:
        return _svg_ch14_dental_age()
    if "ortho_ch37_removable_basics" in ch_id:
        return _svg_ch37_parts()
    if "ortho_ch37_clasps" in ch_id:
        return _svg_ch37_clasps()
    if "ortho_ch37_adams_clasp" in ch_id:
        return _svg_ch37_adams()
    if "ortho_ch37_springs_retractors" in ch_id:
        return _svg_ch37_springs()
    if "ortho_ch37_labial_bow" in ch_id:
        return _svg_ch37_bows()
    if "ortho_ch37_hawley" in ch_id:
        return _svg_ch37_hawley()
    if "ortho_ch37_oral_screen" in ch_id:
        return _svg_ch37_screen()
    if "ortho_ch34_arch_width" in ch_id:
        return _svg_ch34_pont()
    if "ortho_ch34_carey_howe" in ch_id:
        return _svg_ch34_carey()
    if "ortho_ch34_tooth_size" in ch_id:
        return _svg_ch34_bolton()
    if "ortho_ch34_mixed_dentition" in ch_id:
        return _svg_ch34_mixed()
    if "ortho_ch34_moyers" in ch_id:
        return _svg_ch34_moyers()
    if "ortho_ch34_total_space" in ch_id:
        return _svg_ch34_total()
    if "ortho_ch33_myofunctional_basics" in ch_id:
        return _svg_ch33_tree()
    if "ortho_ch33_vestibular_screen_lip_bumper" in ch_id:
        return _svg_ch33_screen()
    if "ortho_ch33_activator" in ch_id:
        return _svg_ch33_activator()
    if "ortho_ch33_function_regulator" in ch_id:
        return _svg_ch33_frankel()
    if "ortho_ch33_bionator" in ch_id:
        return _svg_ch33_bionator()
    if "ortho_ch33_herbst_jasper" in ch_id:
        return _svg_ch33_herbst()
    if "ortho_ch33_twin_block" in ch_id:
        return _svg_ch33_twinblock()
    if "ortho_ch33_headgear_chincap_pendulum" in ch_id:
        return _svg_ch33_extraoral()
    if "ortho_ch32_incipient_diagnosis" in ch_id:
        return _svg_ch32_profiles()
    if "ortho_ch32_incipient_stages" in ch_id:
        return _svg_ch32_planes()
    if "ortho_ch32_preventive_procedures" in ch_id:
        return _svg_ch32_locked()
    if "ortho_ch32_interceptive_procedures" in ch_id:
        return _svg_ch32_flow()
    if "ortho_ch32_space_crowding" in ch_id:
        return _svg_ch32_crowding()
    if "ortho_ch32_crossbite" in ch_id:
        return _svg_ch32_crossbite()
    if "ortho_ch32_midline_diastema" in ch_id:
        return _svg_ch32_diastema()
    if "ortho_ch31_cephalometric_technique" in ch_id:
        return _svg_ch31_cephalostat()
    if "ortho_ch31_landmarks_planes" in ch_id:
        return _svg_ch31_landmarks()
    if "ortho_ch31_downs_analysis" in ch_id:
        return _svg_ch31_downs()
    if "ortho_ch31_steiner_tweed_wits" in ch_id:
        return _svg_ch31_steiner()
    if "ortho_ch36_serial_extraction_basis" in ch_id:
        return _svg_ch36_selection()
    if "ortho_ch36_serial_extraction_methods" in ch_id:
        return _svg_ch36_methods()
    if "ortho_ch36_timely_wilkinson_extraction" in ch_id:
        return _svg_ch36_types()
    if "ortho_ch35_preventive_interceptive" in ch_id:
        return _svg_ch35_timeline()
    if "ortho_ch35_space_loss" in ch_id:
        return _svg_ch35_drift()
    if "ortho_ch35_space_planning" in ch_id:
        return _svg_ch35_decision()
    if "ortho_ch35_space_maintainer_classification" in ch_id:
        return _svg_ch35_tree()
    if "ortho_ch35_band_construction" in ch_id:
        return _svg_ch35_band()
    if "ortho_ch35_band_and_loop" in ch_id:
        return _svg_ch35_loop()
    if "ortho_ch35_arch_holding_appliances" in ch_id:
        return _svg_ch35_arches()
    if "ortho_ch35_distal_shoe" in ch_id:
        return _svg_ch35_distal_shoe()
    if "ortho_ch35_functional_anterior_bonded" in ch_id:
        return _svg_ch35_functional()
    if "ortho_ch35_removable_space_maintainers" in ch_id:
        return _svg_ch35_brauer()
    if "ortho_ch35_space_regainers" in ch_id:
        return _svg_ch35_gerber()
    if "ortho_ch30_habit_classification" in ch_id:
        return _svg_ch30_interplay()
    if "ortho_ch30_thumb_sucking_etiology" in ch_id:
        return _svg_ch30_forces()
    if "ortho_ch30_thumb_sucking_management" in ch_id:
        return _svg_ch30_appliances()
    if "ortho_ch30_tongue_thrust_management" in ch_id:
        return _svg_ch30_foursteps()
    if "ortho_ch30_tongue_thrusting" in ch_id:
        return _svg_ch30_swallow()
    if "ortho_ch30_mouth_breathing" in ch_id:
        return _svg_ch30_mouth_breathing()
    if "ortho_ch30_bruxism" in ch_id:
        return _svg_ch30_bruxism()
    if "ortho_ch30_lip_nail_self_injurious" in ch_id:
        return _svg_ch30_lip()
    if "pulp_ch56_rotary_systems" in ch_id:
        return _svg_ch56_systems()
    if "pulp_ch56_rotary_technique" in ch_id:
        return _svg_ch56_technique()
    if "pulp_ch53_classification_iso" in ch_id:
        return _svg_ch53_iso()
    if "pulp_ch53_basic_obturating" in ch_id:
        return _svg_ch53_basic()
    if "pulp_ch53_files_reamers" in ch_id:
        return _svg_ch53_files()
    if "pulp_ch52_classification_thermal" in ch_id:
        return _svg_ch52_thermal()
    if "pulp_ch52_electric_pulp_test" in ch_id:
        return _svg_ch52_ept()
    if "pulp_ch52_vitality_experimental" in ch_id:
        return _svg_ch52_vitality()
    if "pulp_ch52_limitations" in ch_id:
        return _svg_ch52_limits()
    if "pulp_ch51_pulp_features" in ch_id:
        return _svg_ch51_zones()
    if "pulp_ch51_pulp_diseases" in ch_id:
        return _svg_ch51_diseases()
    if "pulp_ch51_periapical_lesions" in ch_id:
        return _svg_ch51_periapical()
    if "pulp_ch51_diagnosis" in ch_id:
        return _svg_ch51_diagnosis()
    if "pulp_ch50_general_anterior" in ch_id:
        return _svg_ch50_anterior()
    if "pulp_ch50_molars" in ch_id:
        return _svg_ch50_molars()
    if "resto_ch49_anterior_ssc_preveneered" in ch_id:
        return _svg_ch49_steel()
    if "resto_ch49_polycarbonate_strip" in ch_id:
        return _svg_ch49_strip()
    if "resto_ch49_shell_recent_zirconia" in ch_id:
        return _svg_ch49_new()
    if "resto_ch48_ssc_definition_classification" in ch_id:
        return _svg_ch48_types()
    if "resto_ch48_ssc_indications_evaluation" in ch_id:
        return _svg_ch48_decision()
    if "resto_ch48_ssc_selection_preparation" in ch_id:
        return _svg_ch48_preparation()
    if "resto_ch48_ssc_adaptation_cementation" in ch_id:
        return _svg_ch48_adaptation()
    if "resto_ch48_hall_technique" in ch_id:
        return _svg_ch48_hall()
    if "resto_ch48_ssc_modifications_complications" in ch_id:
        return _svg_ch48_modifications()
    if "resto_ch47_art_concept_armamentarium" in ch_id:
        return _svg_ch47_positions()
    if "resto_ch47_art_procedure_evidence" in ch_id:
        return _svg_ch47_steps()
    if "resto_ch46_concept_principles" in ch_id:
        return _svg_ch46_principles()
    if "resto_ch46_site_size_management" in ch_id:
        return _svg_ch46_sites()
    if "resto_ch46_tunnel_slot_proximal" in ch_id:
        return _svg_ch46_proximal()
    if "resto_ch46_prr_lamination_smart" in ch_id:
        return _svg_ch46_prr()
    if "resto_ch46_when_to_restore_deep_caries" in ch_id:
        return _svg_ch46_deep()
    if "resto_ch45_silver_amalgam" in ch_id:
        return _svg_ch45_amalgam()
    if "resto_ch45_mercury_bonded_amalgam" in ch_id:
        return _svg_ch45_bonded()
    if "resto_ch45_composite_types" in ch_id:
        return _svg_ch45_fillers()
    if "resto_ch45_composite_technique" in ch_id:
        return _svg_ch45_curing()
    if "resto_ch45_calcium_hydroxide_liners" in ch_id:
        return _svg_ch45_caoh()
    if "resto_ch45_gic_composition_setting" in ch_id:
        return _svg_ch45_gicset()
    if "resto_ch45_gic_clinical_modifications" in ch_id:
        return _svg_ch45_ion()
    if "resto_ch44_primary_permanent_differences" in ch_id:
        return _svg_ch44_teeth()
    if "resto_ch44_cavity_classification" in ch_id:
        return _svg_ch44_classes()
    if "resto_ch44_cavity_principles" in ch_id:
        return _svg_ch44_principles()
    if "resto_ch44_primary_modifications" in ch_id:
        return _svg_ch44_class2()
    if "resto_ch44_rubber_dam" in ch_id:
        return _svg_ch44_dam()
    if "resto_ch44_matrix_wedges" in ch_id:
        return _svg_ch44_wedge()
    if "resto_ch44_air_abrasion" in ch_id:
        return _svg_ch44_air()
    if "prev_ch03_infant_oral_health_care" in ch_id:
        return _svg_ch03_infant()
    if "prev_ch03_feeding_weaning_pacifiers" in ch_id:
        return _svg_ch03_feeding()
    if "prev_ch03_infant_hygiene_guidance" in ch_id:
        return _svg_ch03_gumpad()
    if "prev_ch03_parent_counselling" in ch_id:
        return _svg_ch03_parent()
    if "prev_ch03_parent_education_by_age" in ch_id:
        return _svg_ch03_age()
    if "prev_ch28_poh_program_positions" in ch_id:
        return _svg_ch28_positions()
    if "prev_ch28_aids_brush_modifications" in ch_id:
        return _svg_ch28_brushes()
    if "prev_ch27_plaque_disclosing_agents" in ch_id:
        return _svg_ch27_plaque()
    if "prev_ch27_dentifrices" in ch_id:
        return _svg_ch27_tube()
    if "prev_ch27_toothbrush_powered" in ch_id:
        return _svg_ch27_brush()
    if "prev_ch27_brushing_techniques" in ch_id:
        return _svg_ch27_techniques()
    if "prev_ch27_interdental_irrigation" in ch_id:
        return _svg_ch27_floss()
    if "prev_ch27_chemical_plaque_control" in ch_id:
        return _svg_ch27_chx()
    if "prev_ch27_home_hygiene_by_age" in ch_id:
        return _svg_ch27_ages()
    if "prev_ch25_principles_diet_caries" in ch_id:
        return _svg_ch25_ladder()
    if "prev_ch25_diary_diet_score" in ch_id:
        return _svg_ch25_day()
    if "prev_ch25_counseling_visit_motivation" in ch_id:
        return _svg_ch25_visit()
    if "prev_ch24_definitions_energy_rda" in ch_id:
        return _svg_ch24_energy()
    if "prev_ch24_vitamins_minerals" in ch_id:
        return _svg_ch24_vitamins()
    if "prev_ch24_food_groups_servings" in ch_id:
        return _svg_ch24_groups()
    if "prev_ch24_pyramid_myplate_goals" in ch_id:
        return _svg_ch24_pyramid()
    if "prev_ch24_aapd_beverages_sugar" in ch_id:
        return _svg_ch24_drinks()
    if "prev_ch29_environment_foods_metabolism" in ch_id:
        return _svg_ch29_metabolism()
    if "prev_ch29_history_milestone_studies" in ch_id:
        return _svg_ch29_history()
    if "prev_ch29_mechanism_of_action" in ch_id:
        return _svg_ch29_mechanism()
    if "prev_ch29_water_school_fluoridation" in ch_id:
        return _svg_ch29_water()
    if "prev_ch29_salt_milk_supplements" in ch_id:
        return _svg_ch29_modes()
    if "prev_ch29_topical_naf_snf2_apf" in ch_id:
        return _svg_ch29_topical()
    if "prev_ch29_varnish_foam_sdf" in ch_id:
        return _svg_ch29_varnish()
    if "prev_ch29_self_applied_slow_release" in ch_id:
        return _svg_ch29_self()
    if "prev_ch29_toxicity_fluorosis" in ch_id:
        return _svg_ch29_toxicity()
    if "prev_ch29_defluoridation_nalgonda" in ch_id:
        return _svg_ch29_nalgonda()
    if "prev_ch29_methods_horizon_vaccine" in ch_id:
        return _svg_ch29_horizon()
    if "prev_ch26_morphology_fissure_caries_history" in ch_id:
        return _svg_ch26_fissures()
    if "prev_ch26_types_properties_products" in ch_id:
        return _svg_ch26_types()
    if "prev_ch26_case_selection_sealant_cycle" in ch_id:
        return _svg_ch26_selection()
    if "prev_ch26_acid_etching_technique" in ch_id:
        return _svg_ch26_etching()
    if "prev_ch26_retention_cost_safety_evidence" in ch_id:
        return _svg_ch26_retention()
    if "caries_ch43_principle_caridex" in ch_id:
        return _svg_ch43_timeline()
    if "caries_ch43_carisolv" in ch_id:
        return _svg_ch43_carisolv()
    if "caries_ch43_papain_gel" in ch_id:
        return _svg_ch43_papain()
    if "caries_ch42_definition_clinical_features" in ch_id:
        return _svg_ch42_patterns()
    if "caries_ch42_treatment_prevention" in ch_id:
        return _svg_ch42_ladder()
    if "caries_ch41_definition_classification_stages" in ch_id:
        return _svg_ch41_stages()
    if "caries_ch41_primary_risk_factors" in ch_id:
        return _svg_ch41_overview()
    if "caries_ch41_secondary_risk_factors" in ch_id:
        return _svg_ch41_rings()
    if "caries_ch41_prevention_barriers" in ch_id:
        return _svg_ch41_timeline()
    if "caries_ch41_management" in ch_id:
        return _svg_ch41_visits()
    if "caries_ch40_classification_conventional" in ch_id:
        return _svg_ch40_tree()
    if "caries_ch40_advanced_radiography" in ch_id:
        return _svg_ch40_dsr()
    if "caries_ch40_light_laser_fluorescence" in ch_id:
        return _svg_ch40_diagnodent()
    if "caries_ch40_electrical_ultrasonic_other" in ch_id:
        return _svg_ch40_meter()
    if "caries_ch39_etiology_risk_factors" in ch_id:
        return _svg_ch39_tetralogy()
    if "caries_ch39_risk_definitions_high_risk" in ch_id:
        return _svg_ch39_balance()
    if "caries_ch39_microbial_tests" in ch_id:
        return _svg_ch39_microbial()
    if "caries_ch39_activity_tests_buffer" in ch_id:
        return _svg_ch39_colors()
    if "caries_ch39_cariogram" in ch_id:
        return _svg_ch39_cariogram()
    if "caries_ch39_cat_aapd_pathways" in ch_id:
        return _svg_ch39_ladder()
    if "caries_ch38_definition_classification" in ch_id:
        return _svg_ch38_classification()
    if "caries_ch38_epidemiology_decline" in ch_id:
        return _svg_ch38_decline()
    if "caries_ch38_theories" in ch_id:
        return _svg_ch38_theories()
    if "caries_ch38_current_concept_stephan" in ch_id:
        return _svg_ch38_stephan()
    if "caries_ch38_histopathology" in ch_id:
        return _svg_ch38_histology()
    if "caries_ch38_saliva" in ch_id:
        return _svg_ch38_saliva()
    if "caries_ch38_diet_studies" in ch_id:
        return _svg_ch38_diet()
    if "caries_ch38_sugar_substitutes" in ch_id:
        return _svg_ch38_sweeteners()
    if "caries_ch38_vaccine_replacement" in ch_id:
        return _svg_ch38_vaccine()
    if "behav_ch23_dentally_handicapped_shcn" in ch_id:
        return _svg_ch23_dental_home()
    if "behav_ch23_mental_retardation_cerebral_palsy" in ch_id:
        return _svg_ch23_cp_position()
    if "behav_ch23_autism_vision_hearing" in ch_id:
        return _svg_ch23_senses()
    if "behav_ch23_adolescent_changes" in ch_id:
        return _svg_ch23_adolescent_map()
    if "behav_ch23_adolescent_psychology" in ch_id:
        return _svg_ch23_identity()
    if "behav_ch22_definitions_guidelines" in ch_id:
        return _svg_ch22_continuum()
    if "behav_ch22_routes_sedation" in ch_id:
        return _svg_ch22_routes()
    if "behav_ch22_nitrous_oxide" in ch_id:
        return _svg_ch22_nitrous()
    if "behav_ch22_sedative_drugs" in ch_id:
        return _svg_ch22_drugs()
    if "behav_ch22_reversal_complications" in ch_id:
        return _svg_ch22_rescue()
    if "behav_ch22_general_anesthesia" in ch_id:
        return _svg_ch22_ga()
    if "behav_ch21_definitions_word_pictures" in ch_id:
        return _svg_ch21_word_pictures()
    if "behav_ch21_factors_dentist_role" in ch_id:
        return _svg_ch21_factors()
    if "behav_ch21_maternal_influence" in ch_id:
        return _svg_ch21_maternal()
    if "behav_ch21_classification_behaviour" in ch_id:
        return _svg_ch21_frankl()
    if "behav_ch21_communication_tsd" in ch_id:
        return _svg_ch21_tsd()
    if "behav_ch21_behaviour_modification" in ch_id:
        return _svg_ch21_contingency()
    if "behav_ch21_distraction_coping_hypnosis" in ch_id:
        return _svg_ch21_hypnosis()
    if "behav_ch21_voice_control_home_restraint" in ch_id:
        return _svg_ch21_home()
    if "behav_ch20_self_report_scales" in ch_id:
        return _svg_ch20_scales()
    if "behav_ch20_observational_picture_scales" in ch_id:
        return _svg_ch20_faces()
    if "behav_ch19_emotions" in ch_id:
        return _svg_ch19_cries()
    if "behav_ch19_fear_anxiety_phobia" in ch_id:
        return _svg_ch19_fear_quadrant()
    if "behav_ch19_dental_fear" in ch_id:
        return _svg_ch19_five_factors()
    if "behav_ch18_definitions_theories" in ch_id:
        return _svg_ch18_theory_tree()
    if "behav_ch18_freud" in ch_id:
        return _svg_ch18_iceberg()
    if "behav_ch18_erikson" in ch_id:
        return _svg_ch18_erikson()
    if "behav_ch18_piaget" in ch_id:
        return _svg_ch18_piaget()
    if "behav_ch18_learning_theories" in ch_id:
        return _svg_ch18_conditioning()
    if "behav_ch18_maslow_mahler" in ch_id:
        return _svg_ch18_maslow()
    if "surg_ch65_maxillofacial_evaluation" in ch_id:
        return _svg_ch65_skull()
    if "surg_ch65_soft_tissue_injuries" in ch_id:
        return _svg_ch65_lip_closure()
    if "surg_ch65_mandibular_fractures" in ch_id:
        return _svg_ch65_mandible()
    if "surg_ch65_midface_fractures" in ch_id:
        return _svg_ch65_lefort()
    if "surg_ch63_classification_etiology" in ch_id:
        return _svg_ch63_classification()
    if "surg_ch63_examination_diagnosis" in ch_id:
        return _svg_ch63_examination()
    if "surg_ch63_crown_root_fractures" in ch_id:
        return _svg_ch63_root_fracture()
    if "surg_ch63_luxation_injuries" in ch_id:
        return _svg_ch63_luxation()
    if "surg_ch63_avulsion_reimplantation" in ch_id:
        return _svg_ch63_avulsion()
    if "surg_ch63_splinting" in ch_id:
        return _svg_ch63_splint()
    if "surg_ch63_primary_dentition_trauma" in ch_id:
        return _svg_ch63_primary()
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
    "intro_ch04_clinic_design": {
        "title": "A Theme Park Queue",
        "analogy": "A good theme park keeps you busy in the queue and leads you in by one gate and out by another, so nobody waiting sees a crying face. The horse-shoe plan does the same (the last point is extra)."
    },
    "intro_ch04_child_likes_parents": {
        "title": "Visiting a Child's Room",
        "analogy": "You kneel down, ask about the toys and do not rearrange the room. In the clinic, eye level, interest and patience work the same way."
    },
    "intro_ch04_equipment_considerations": {
        "title": "School Furniture",
        "analogy": "A primary school has low benches and low taps. A child's clinic is built the same way: the furniture bends to the child."
    },
    "intro_ch03_dental_home_concept": {
        "title": "The Family Tailor",
        "analogy": "A family tailor knows your measurements, keeps your records and is open when a button falls off before a wedding. A shop you visit once knows none of this."
    },
    "intro_ch03_dental_home_advantages": {
        "title": "A Vehicle with a Service Book",
        "analogy": "With one garage and one service book, the next service is planned before the car breaks down. The dental home keeps that book for a child's mouth."
    },
    "intro_ch02_timing_preappointment": {
        "title": "The Trailer Before the Film",
        "analogy": "A good trailer shows what is coming without spoiling the mood. Mailing and modeling are the trailer; a parent's scary story is a bad review."
    },
    "intro_ch02_procedures_infant_examination": {
        "title": "A Bridge of Knees",
        "analogy": "Two people sit knee to knee and make a small bridge. The infant lies on it, holding on to the parent while the dentist looks from the head end."
    },
    "intro_ch01_definitions_aims": {
        "title": "A Seat Kept with a Handbag",
        "analogy": "A primary tooth is like a bag left on a seat for a friend. Take the bag away early and strangers slide in; the friend, the permanent tooth, has nowhere to sit."
    },
    "intro_ch01_pedodontic_triangle": {
        "title": "A Three-Way Phone Call",
        "analogy": "Treating an adult is a call between two people. Treating a child is a three-way call. If the parent talks over the child, or hangs up, the call no longer works."
    },
    "intro_ch01_history": {
        "title": "A Shop That Grew into a Company",
        "analogy": "One study club in Detroit changed its name again and again as it grew. Remember the names as one organization growing up."
    },
    "intro_ch01_isppd_scope": {
        "title": "A Family Doctor for Teeth",
        "analogy": "A pedodontist does a little of every dental branch, sized for a child, as a family doctor does a little of every medical branch."
    },
    "special_ch72_introduction_planning": {
        "title": "School Shoes",
        "analogy": "You do not buy a growing child one pair of shoes for life. You buy a pair that fits now, check it often and change it in time. A child's prosthesis is the same."
    },
    "special_ch72_crowns_post_core": {
        "title": "A Flagpole in the Ground",
        "analogy": "The post is the pole's buried part, the core is the pole above the ground and the crown is the flag. Dig too deep and the seal at the bottom is lost."
    },
    "special_ch72_fixed_partial_denture": {
        "title": "A Bridge on Two Banks",
        "analogy": "The retainers grip the banks, the pontic is the road and the connectors are the joints. A long road on weak banks falls."
    },
    "special_ch72_removable_partial_denture": {
        "title": "A Seat Saved with a Bag",
        "analogy": "The denture keeps the seat of the missing tooth until its owner, the permanent tooth, arrives. When the owner is at the door, the bag must go."
    },
    "special_ch72_complete_denture_child": {
        "title": "A Practice Match",
        "analogy": "The empty tray taken home is a practice match. When the real game comes, the child already knows the ground."
    },
    "special_ch72_ectodermal_dysplasia": {
        "title": "One Bad Batch of Seeds",
        "analogy": "Hair, teeth, nails and sweat glands all grow from the same seed, the ectoderm. A fault in the seed shows in every plant."
    },
    "special_ch72_overdentures_immediate": {
        "title": "Tent Pegs Left in the Ground",
        "analogy": "Take out every peg and the ground sinks and the tent slides. Leave two pegs and both the ground and the tent hold."
    },
    "special_ch72_obturators_infant_appliance": {
        "title": "The Bath Plug",
        "analogy": "Obturare means to stop up. Without the plug, food and air run into the nose; with it, the mouth can again build pressure to suck, swallow and speak."
    },
    "special_ch72_maxillofacial_prosthesis": {
        "title": "The Museum Restorer",
        "analogy": "When a piece of a statue is lost, the restorer makes a matching part instead of cutting the statue further. The prosthesis restores the face with little or no surgery."
    },
    "special_ch71_definitions_history_development": {
        "title": "The Drawbridge",
        "analogy": "The two palatal shelves hang down like the halves of a drawbridge while a ship, the tongue, is passing. When the ship sinks lower, the halves swing up, meet in the middle and lock. If the ship does not move, the bridge stays open."
    },
    "special_ch71_pathogenesis_incidence_etiology": {
        "title": "Wallpaper Without a Wall",
        "analogy": "Skin on both sides with no mesoderm between is like wallpaper stretched over a hole. It looks closed for a while, then it tears."
    },
    "special_ch71_classification": {
        "title": "A Map with One Landmark",
        "analogy": "The incisive foramen is the town square. Everything in front is the primary palate, everything behind is the secondary palate. Once you find the square, every classification is easy to read."
    },
    "special_ch71_clinical_features_growth": {
        "title": "A Tent with One Rope Cut",
        "analogy": "Cut one rope and the tent leans to the side that is still tied. In a one-sided cleft the nose and larger segment are pulled to the normal side."
    },
    "special_ch71_team_parents_counseling": {
        "title": "An Orchestra",
        "analogy": "Each player is skilled, but without one plan there is only noise. The cleft team plays from one sheet, and the child and parents sit in the front row."
    },
    "special_ch71_neonate_feeding": {
        "title": "A Straw with a Hole",
        "analogy": "Try to drink through a straw with a hole in its side: you suck hard and get air. A cleft palate is that hole. Squeeze the drink in, and no sucking is needed."
    },
    "special_ch71_treatment_stages_surgery": {
        "title": "Plaster on a Growing Tree",
        "analogy": "Bind a young tree early and the trunk stays narrow at that point; bind it late and the crack has already done harm. Palate repair is timed between the two."
    },
    "special_ch71_age_branch_intervention": {
        "title": "A Railway Timetable",
        "analogy": "The train stops at fixed stations: lip, palate, bone graft, braces. Miss one station and the next journey is harder, so the team keeps the timetable."
    },
    "special_ch70_definition_classification": {
        "title": "The Stairs and the Wheelchair",
        "analogy": "A person who cannot walk has a disability. The building with only stairs turns it into a handicap. Put in a ramp and the disability is the same, but the handicap is gone."
    },
    "special_ch70_barriers_accessibility_prevention": {
        "title": "A Chain of Doors",
        "analogy": "Reaching the dental chair is like passing through a row of doors: the car park, the ramp, the entrance, the cost, the talking, the staff. One locked door stops the child, however good the dentist is."
    },
    "special_ch70_mental_retardation_down_learning": {
        "title": "One Step of the Recipe at a Time",
        "analogy": "Read a whole recipe aloud and a beginner is lost. Say 'break the egg', wait, praise, then say the next step, and the cake gets made. The same holds in the dental chair."
    },
    "special_ch70_cerebral_palsy": {
        "title": "Faulty Wiring at the Control Desk",
        "analogy": "The muscles are sound lamps; the fault is in the control desk. A fault in one panel jams the lights on (spastic), another makes them flicker (athetoid), a third makes them badly timed (ataxic). The fault does not spread."
    },
    "special_ch70_epilepsy": {
        "title": "A Short Circuit",
        "analogy": "The brain is a house with quiet, orderly wiring. A seizure is a sudden short circuit: in one room (partial) or in the whole house (generalized). You keep people safe, and then the lights come back."
    },
    "special_ch70_childhood_autism": {
        "title": "The Same Train, the Same Seat",
        "analogy": "Think of a traveller who is calm only on the same train, in the same seat, at the same hour. Change the platform and the day falls apart. Keep the dental visit the same each time."
    },
    "special_ch70_visual_hearing_impairment": {
        "title": "Radio and Silent Film",
        "analogy": "For the blind child you are a radio: everything must be told, touched or tasted. For the deaf child you are a silent film: everything must be seen on your face and hands."
    },
    "special_ch70_heart_disease_prophylaxis": {
        "title": "Rough Spot in a Pipe",
        "analogy": "Dirt slides past a smooth pipe but settles on a rough spot. A damaged valve is the rough spot, and bacteria from bleeding gums are the dirt. The single dose of antibiotic cleans the water before it reaches the spot."
    },
    "special_ch70_diabetes_mellitus": {
        "title": "The Locked Pantry",
        "analogy": "Food fills the pantry but the key, insulin, is missing. In type I nobody makes the key; in type II the lock is stiff. The house starves although the pantry is full."
    },
    "special_ch70_respiratory_renal": {
        "title": "Three Blocked Household Systems",
        "analogy": "Cystic fibrosis is glue in the drains, asthma is a window that slams shut now and then, and renal failure is a filter that lets the waste stay in the water."
    },
    "special_ch70_leukemia_anemias": {
        "title": "Weeds in the Nursery",
        "analogy": "The marrow is a plant nursery. In leukemia weeds fill every bed, so no room is left for red cells (pallor), platelets (bleeding) or good white cells (infection)."
    },
    "special_ch70_hemophilia_bleeding_disorders": {
        "title": "Bricks Without Cement",
        "analogy": "Platelets are the bricks that close a hole quickly; clotting factors are the cement. In hemophilia the bricks are laid but the cement is missing, so the wall gives way later."
    },
    "special_ch70_hiv_aids": {
        "title": "The Thief Who Copies the Key",
        "analogy": "GP120 is a key that fits the CD4 lock of the guard's own room. The thief enters, writes its plans into the house records, and makes the guard produce more thieves until the guard dies."
    },
    "hosp_ch69_principles_pediatric_pharmacology": {
        "title": "A New Kitchen",
        "analogy": "The drain is slow, the stove is small and the bin is emptied late. Cook a full adult meal there and the plates pile up. The infant's gut, liver and kidney are that kitchen."
    },
    "hosp_ch69_drug_dosage_formulas": {
        "title": "Cutting a Cake",
        "analogy": "Age and weight rules guess the slice by birthday or by belt size. Surface area measures the plate."
    },
    "hosp_ch69_analgesics": {
        "title": "Rain and the Umbrella",
        "analogy": "Open the umbrella before the rain and keep it open. Analgesics by the clock for 36 to 48 hours keep pain from soaking through."
    },
    "hosp_ch69_antibiotic_therapy_prophylaxis": {
        "title": "Calling Extra Guards",
        "analogy": "Guards hold the door while the owner repairs the lock. Antibiotics hold the infection while the dentist drains or treats the tooth."
    },
    "hosp_ch69_common_antibiotics": {
        "title": "Four Ways to Stop a Factory",
        "analogy": "Break the wall, stop the machines, cut the supplies, or tear up the plans: penicillin, erythromycin, cotrimoxazole and metronidazole."
    },
    "hosp_ch68_definition_indications_premedication": {
        "title": "Switching Off the House",
        "analogy": "Sedation dims the lights. General anesthesia turns off the main switch, so somebody must stand at the door: the airway."
    },
    "hosp_ch68_procedure_monitoring_discharge": {
        "title": "A Flight Checklist",
        "analogy": "The crew checks papers, instruments and fuel before take off, watches the dials in the air, and stays until every passenger is off."
    },
    "hosp_ch68_stages_complications": {
        "title": "Going Down in a Lift",
        "analogy": "The lift passes a noisy floor on its way to the quiet one. Pass delirium quickly, and never let the lift reach the basement."
    },
    "hosp_ch68_anesthetic_drugs": {
        "title": "Ink in a Fountain",
        "analogy": "Pour ink into a small bowl joined to a big tank. The bowl clears in minutes because the ink has moved, not because it is gone. That is redistribution."
    },
    "hosp_ch67_cpr_principles_adult": {
        "title": "A Hand Pump",
        "analogy": "The tank still has water; only the motor has stopped. Work the pump by hand first, then refill the tank."
    },
    "hosp_ch67_cpr_children_infants": {
        "title": "Small Engine, Small Hands",
        "analogy": "The same pump is built in three sizes. The rhythm stays the same; the push gets smaller."
    },
    "hosp_ch66_principles_quick_reference": {
        "title": "A Fire Drill",
        "analogy": "Nobody reads the fire manual during a fire. The doses, the kit and the duties are fixed on a quiet day."
    },
    "hosp_ch66_syncope_shock_pressure": {
        "title": "Water in a Hose",
        "analogy": "Lift one end of a half empty hose and the water runs to the other end. Raise the legs and the blood runs to the brain."
    },
    "hosp_ch66_allergy_anaphylaxis": {
        "title": "A Burglar Alarm",
        "analogy": "An allergy is an alarm that rings for a harmless visitor. In anaphylaxis every alarm in the town rings together."
    },
    "hosp_ch66_respiratory_emergencies": {
        "title": "A Blocked Straw",
        "analogy": "A cork in the straw is obstruction, a pinched straw is asthma, and blowing too fast through an open straw is hyperventilation."
    },
    "hosp_ch66_cardiac_stroke": {
        "title": "A Narrow Fuel Pipe",
        "analogy": "A narrow pipe starves the engine only uphill: angina. A blocked pipe stops it for good: infarction."
    },
    "hosp_ch66_diabetic_adrenal_epilepsy": {
        "title": "Fuel, Reserve Tank and Wiring",
        "analogy": "Low sugar is an empty tank, adrenal failure is a missing reserve tank, and a seizure is a short circuit."
    },
    "hosp_ch66_drug_toxicity_hypochlorite": {
        "title": "A Garden Hose in a Bottle",
        "analogy": "Water returns if the hose is loose in the bottle neck. Jam it tight and open the tap, and the bottom bursts."
    },
    "surg_ch64_principles_flaps_sutures": {
        "title": "A Tent Flap",
        "analogy": "A tent flap stays strong when it is wide where it joins the tent. A gum flap stays alive when it is wide at its base."
    },
    "surg_ch64_mucocele_ranula": {
        "title": "A Leaking Pipe",
        "analogy": "Mopping the puddle does not fix a leaking pipe. Pricking the blister does not stop the gland that fills it."
    },
    "surg_ch64_frenectomy_ankyloglossia": {
        "title": "A Short Leash",
        "analogy": "The frenum is a leash. A short one holds two teeth apart, or holds the tongue down."
    },
    "surg_ch64_cysts_supernumerary": {
        "title": "Balloon in a Box",
        "analogy": "You can take the whole balloon out, or open it and let it shrink first. A very large balloon is safer to open."
    },
    "surg_ch64_osteomyelitis": {
        "title": "Rot Inside a Beam",
        "analogy": "Rot starts inside a wooden beam before the paint shows it. The radiograph stays normal for ten days in the same way."
    },
    "surg_ch64_apicoectomy": {
        "title": "Trimming a Pipe End",
        "analogy": "When the end of a pipe leaks and cannot be reached from the tap, you cut off the end and cap it."
    },
    "surg_ch62_indications_contraindications": {
        "title": "Traffic Lights",
        "analogy": "Green means take the tooth out, amber means wait or ask the physician, and red means a blood vessel tumor lies behind the tooth."
    },
    "surg_ch62_principles_techniques": {
        "title": "A Post in the Ground",
        "analogy": "You rock a fence post to widen its hole, prise it with a bar on a stone, or drive a wedge beside it. Teeth come out by the same three tricks."
    },
    "surg_ch62_primary_teeth": {
        "title": "An Egg Under the Chair",
        "analogy": "The new tooth sits between the roots like an egg between the legs of a chair. Lift the chair without touching the egg."
    },
    "surg_ch62_complications_postop": {
        "title": "Wet Cement",
        "analogy": "The clot is wet cement in the hole. Rinsing, sucking or poking it on the first day washes it out."
    },
    "surg_ch61_basics_mechanism": {
        "title": "A Plug in the Keyhole",
        "analogy": "The nerve message needs sodium to pass through a gate. The drug sits in the gate like a plug in a keyhole, so the message stops there."
    },
    "surg_ch61_agents_doses": {
        "title": "Sugar in a Small Cup",
        "analogy": "Two spoons of sugar are fine in a jug and far too much in a small cup. A child is the small cup, so count by weight."
    },
    "surg_ch61_infiltration_maxillary": {
        "title": "Watering a Flower Pot",
        "analogy": "Water poured on loose soil reaches the roots. A child's thin bone lets the solution soak down to the root in the same way."
    },
    "surg_ch61_mandibular_blocks": {
        "title": "A Window That Rises",
        "analogy": "Picture a window that moves up the wall as the house grows. You must aim lower for the young house and higher for the old one."
    },
    "surg_ch61_topical_recent_trends": {
        "title": "A Slow Tap",
        "analogy": "A balloon filled slowly does not strain. The Wand is a tap that opens slowly every time, so the tissue does not hurt."
    },
    "surg_ch61_complications": {
        "title": "A Sleeping Foot",
        "analogy": "You can stub a sleeping foot and not notice. A child can chew a sleeping lip in the same way."
    },
    "surg_ch60_ppe_hand_hygiene": {
        "title": "Raincoat for Every Trip",
        "analogy": "You cannot tell which cloud will burst, so you wear the raincoat every time. You cannot tell which patient carries a virus either."
    },
    "surg_ch60_sterilization_disinfection": {
        "title": "Washing Up Before the Oven",
        "analogy": "Baking a dirty plate only bakes the dirt on. Clean the instrument first, then let heat finish the job."
    },
    "surg_ch60_biowaste_osha": {
        "title": "Sorting the Household Bins",
        "analogy": "Broken glass is not thrown in with old newspapers. Each kind of waste has its own bin because each has its own danger."
    },
    "growth_ch13_factors": {
        "title": "Seed and Soil",
        "analogy": "The seed sets how tall the plant can be. Soil, water and season decide how close it gets."
    },
    "growth_ch13_pattern_scammon": {
        "title": "Building a School",
        "analogy": "Wiring goes in first (neural), the walls rise in two pushes (general), extra guards leave later (lymphoid), and the last wing opens at puberty (genital)."
    },
    "growth_ch13_spurts_trends": {
        "title": "Catching the Tide",
        "analogy": "Launch the boat while the tide rises. After it turns, you need a crane."
    },
    "growth_ch13_methods": {
        "title": "Film or Photograph",
        "analogy": "Following one child is a film. Photographing many children once is an album: quick, but nobody is seen to grow."
    },
    "growth_ch13_assessment_ages": {
        "title": "Odometer, Not Model Year",
        "analogy": "Two cars of the same year may have run very different distances. The birthday is the year; the bones are the odometer."
    },
    "growth_ch13_skeletal_age": {
        "title": "Traffic Lights at the Wrist",
        "analogy": "The sesamoid is green: the spurt starts. Capping is full speed. Fusion is red."
    },
    "growth_ch13_dental_age": {
        "title": "Reading a Building Site",
        "analogy": "Judge progress by how much is built on the plan, not by the day the roof first shows over the fence."
    },
    "growth_ch13_forecasting": {
        "title": "Weather Forecast",
        "analogy": "It uses averages, helps you plan, and can still be wrong for your street."
    },
    "growth_ch12_prenatal_periods": {
        "title": "Laying the Foundation",
        "analogy": "A mistake while the foundation is poured changes the whole house. The same mistake while painting is a small repair."
    },
    "growth_ch12_face_palate": {
        "title": "Curtains and a Sofa",
        "analogy": "Two curtains cannot meet while a sofa stands between them. When the tongue drops, the shelves can close."
    },
    "growth_ch12_maxilla": {
        "title": "Pushing Off a Wall",
        "analogy": "Stand with your back to a wall and push: you go forward although the push went backward."
    },
    "growth_ch12_mandible": {
        "title": "A Moving Shelf Bracket",
        "analogy": "Fill in behind and shave off in front, and the bracket walks backward, leaving a longer shelf."
    },
    "growth_ch12_neonatal_skull": {
        "title": "Expansion Joints in a Bridge",
        "analogy": "The gaps are not faults. They let the bridge flex at first and are closed when growth is over."
    },
    "growth_ch12_newborn_features": {
        "title": "Starter Software",
        "analogy": "The baby arrives with a few programs already running: suck, swallow, cry, gag. The rest are learned."
    },
    "growth_ch11_definitions_principles": {
        "title": "A Bigger House or a Better One",
        "analogy": "Growth adds floor space. Development adds wiring, plumbing and rooms with different jobs."
    },
    "growth_ch11_genetic_scott_sicher": {
        "title": "Who Pushes the Car?",
        "analogy": "The blueprint, the engine at the front, or the people at the doors: each theory names a different one."
    },
    "growth_ch11_functional_matrix": {
        "title": "A Tent around a Growing Crowd",
        "analogy": "The tent does not decide its size. The crowd inside grows and the cloth has to follow."
    },
    "growth_ch11_limborgh_cybernetics": {
        "title": "A Room Thermostat",
        "analogy": "Set a temperature, compare, correct, compare again. The lower jaw keeps correcting itself to match the upper."
    },
    "growth_ch10_motor_milestones": {
        "title": "Lights Coming On Down a Street",
        "analogy": "The lights come on one by one from the top of the street to the bottom: head first, then the back, then the legs."
    },
    "growth_ch10_language_social": {
        "title": "Radio before Microphone",
        "analogy": "The child receives long before it transmits. It understands you well before it can answer."
    },
    "growth_ch10_reflexes_red_flags": {
        "title": "Scaffolding on a New Building",
        "analogy": "The reflexes hold things up while the building is unfinished. Scaffolding that never comes down means something is wrong inside."
    },
    "growth_ch10_age_chart": {
        "title": "A Railway Timetable",
        "analogy": "Trains may run a little early or late, but the stations always come in the same order."
    },
    "growth_ch10_puberty_prediction": {
        "title": "Two Runners, One Hill",
        "analogy": "The girl sprints first over a smaller hill; the boy starts later and climbs a higher one."
    },
    "dent_ch17_anterior_morphology": {
        "title": "Roof with Uneven Slopes",
        "analogy": "A canine is a roof with one longer side: the long side faces the midline above and away from it below."
    },
    "dent_ch17_molar_morphology": {
        "title": "Small Copies and Originals",
        "analogy": "The second primary molars are pocket copies of the big molars; the first ones are designs of their own."
    },
    "dent_ch17_number_size": {
        "title": "Baker with the Wrong Tray",
        "analogy": "Too few buns, too many, too small or too big: the recipe is normal, but the count or size is off."
    },
    "dent_ch17_shape": {
        "title": "Loaves in the Oven",
        "analogy": "One loaf that splits is gemination, two that bake into each other are fusion, two glued afterwards are concrescence."
    },
    "dent_ch17_structure": {
        "title": "Paint and Plaster",
        "analogy": "In amelogenesis imperfecta the paint is faulty; in dentinogenesis imperfecta the plaster is, and good paint falls off it."
    },
    "dent_ch16_gum_pads": {
        "title": "Egg Tray before the Eggs",
        "analogy": "Ten shallow hollows wait in each pad, one for every tooth to come."
    },
    "dent_ch16_primary_dentition": {
        "title": "Seats for Bigger Guests",
        "analogy": "The gaps between small teeth are like spare chairs set out before larger guests arrive."
    },
    "dent_ch16_terminal_planes": {
        "title": "Buffers at the End of the Line",
        "analogy": "The back walls of the last baby molars are the buffers. Where they stand decides where the next train stops."
    },
    "dent_ch16_mixed_dentition": {
        "title": "A Loan and a Refund",
        "analogy": "The large incisors borrow space in front; the smaller premolars pay some of it back behind."
    },
    "dent_ch16_self_correcting": {
        "title": "Scaffolding on a New House",
        "analogy": "It looks untidy halfway through and comes down by itself when the work is finished."
    },
    "dent_ch16_permanent_andrews": {
        "title": "Six Checks before Take-Off",
        "analogy": "A pilot ticks six boxes; if one fails, the flight is not ready, however good the rest look."
    },
    "dent_ch15_teething_signs": {
        "title": "Blaming the Doorbell",
        "analogy": "A guest rings while the kettle boils over. The bell did not cause the spill; they only happened together, as many illnesses do with teething."
    },
    "dent_ch15_teething_management": {
        "title": "Ice on a Bruise First",
        "analogy": "Try cold and comfort before the medicine cupboard, and open the cupboard one shelf at a time."
    },
    "dent_ch15_eruption_problems": {
        "title": "A Blister over a New Shoe",
        "analogy": "The blue blister settles once the tooth has worked its way through; there is no need to cut it."
    },
    "dent_ch15_natal_neonatal": {
        "title": "An Early Guest",
        "analogy": "A guest who comes a few months early is still the right guest. Send them away only if they are about to fall down the stairs."
    },
    "dent_ch14_evolution_development": {
        "title": "From One Spike to a Grinding Stone",
        "analogy": "A single spike can only stab. Add more points and a flat top, and the same tool can grind."
    },
    "dent_ch14_eruption_phases": {
        "title": "A Lift with a Guide Rail",
        "analogy": "The tooth is the lift, the gubernacular cord is the rail, and the bony ladder fills in the floor beneath as it rises."
    },
    "dent_ch14_eruption_theories": {
        "title": "The Road Crew Goes First",
        "analogy": "The follicle is the road crew. Send the crew and the road opens, even if the vehicle that follows is a dummy."
    },
    "dent_ch14_shedding": {
        "title": "A Tenant Asked to Leave",
        "analogy": "The new tenant pushes at the door and the old walls are taken down in stages, with pauses for repair."
    },
    "dent_ch14_chronology": {
        "title": "A Railway Timetable",
        "analogy": "Each tooth has a scheduled arrival. A few minutes late is normal; a missing train needs an inquiry."
    },
    "dent_ch14_dental_age_factors": {
        "title": "Reading Tree Rings",
        "analogy": "The teeth keep a record of growth that illness and poor diet disturb less than height or weight."
    },
    "ortho_ch37_removable_basics": {
        "title": "A Backpack",
        "analogy": "Straps hold it on (clasps), the bag carries everything (base plate), and what is inside does the work (springs and bows)."
    },
    "ortho_ch37_clasps": {
        "title": "Belt below the Belly",
        "analogy": "A belt stays up when it grips below the widest part. A clasp grips the tooth below its widest part, in the undercut."
    },
    "ortho_ch37_adams_clasp": {
        "title": "Two Fingers and a Handle",
        "analogy": "The arrowheads are two fingertips gripping the corners of the tooth. The bridge is the handle joining them, free of the tooth."
    },
    "ortho_ch37_springs_retractors": {
        "title": "Safety Pin",
        "analogy": "The coil of a safety pin makes it springy. Open the coil a little and the arm presses: this is how a helical retractor is activated."
    },
    "ortho_ch37_labial_bow": {
        "title": "Curtain Rod across the Front",
        "analogy": "One rod runs across the front teeth. Change the loops at its ends and you change how stiff it is and what it can do."
    },
    "ortho_ch37_hawley": {
        "title": "Plaster after a Fracture",
        "analogy": "After the bone is set, plaster holds it until it heals. After teeth are moved, a Hawley's holds them until bone fills in."
    },
    "ortho_ch37_oral_screen": {
        "title": "Closing a Window Slowly",
        "analogy": "Shut a window in one go and people protest. Close it a little each week and nobody notices: the child learns to use the nose."
    },
    "ortho_ch34_arch_width": {
        "title": "Curtain and Window",
        "analogy": "Measure the curtain (four incisors) and you can tell how wide the window (the arch) should be. If the real window is smaller, widen it."
    },
    "ortho_ch34_carey_howe": {
        "title": "Seats on a Bench",
        "analogy": "Carey asks how many centimetres of bench are missing. Howe asks if the floor under the bench is wide enough to take a longer one."
    },
    "ortho_ch34_tooth_size": {
        "title": "Box and Lid",
        "analogy": "The upper teeth are the lid and the lower teeth the box. The lid must be a little larger: the box is 91.3 percent of it."
    },
    "ortho_ch34_mixed_dentition": {
        "title": "Shadow on the Wall",
        "analogy": "A shadow is bigger than the hand. If you know the real hand and its shadow, you can find the real size of anything from its shadow. That is Huckaba."
    },
    "ortho_ch34_moyers": {
        "title": "Packing for Rain",
        "analogy": "The forecast is only a chance, so you carry an umbrella to be safe. Reading at 75 percent is the umbrella against crowding."
    },
    "ortho_ch34_total_space": {
        "title": "Three Rooms",
        "analogy": "The house is short of space, but which room? Measure the front, the middle and the back room one by one."
    },
    "ortho_ch33_myofunctional_basics": {
        "title": "A Sail, Not an Engine",
        "analogy": "A fixed brace is an engine that pushes. A functional appliance is a sail: it makes no force of its own, it only turns the wind of the muscles in the right direction."
    },
    "ortho_ch33_vestibular_screen_lip_bumper": {
        "title": "A Windbreak in the Garden",
        "analogy": "Young plants lean when the wind blows from one side. Put a screen on that side and they straighten by themselves."
    },
    "ortho_ch33_activator": {
        "title": "A Loose Shoe",
        "analogy": "Because the shoe is loose, the foot must grip to keep it on. The activator is loose on purpose: the jaw must come forward to hold it."
    },
    "ortho_ch33_function_regulator": {
        "title": "Tent Poles in the Cheek",
        "analogy": "The shields hold the cheeks out like tent poles. Inside the tent the arch has room to widen."
    },
    "ortho_ch33_bionator": {
        "title": "The Activator on a Diet",
        "analogy": "Same idea, less plastic. With the front of the palate open the child can speak and wear it by day."
    },
    "ortho_ch33_herbst_jasper": {
        "title": "Door Closer and Spring",
        "analogy": "Herbst is the rigid piston on a heavy door. Jasper is the bendy spring that does the same job more gently."
    },
    "ortho_ch33_twin_block": {
        "title": "Two Wedges Sliding",
        "analogy": "Push two wedges together and one must slide forward along the slope. Every bite slides the lower jaw forward."
    },
    "ortho_ch33_headgear_chincap_pendulum": {
        "title": "Reins and a Swing",
        "analogy": "Headgear and chin cap are reins that hold a jaw back. The pendulum is a swing that carries the molars backwards."
    },
    "ortho_ch32_incipient_diagnosis": {
        "title": "Clouds before Rain",
        "analogy": "An incipient malocclusion is a dark cloud, not yet a storm. History, structure and function are the three windows you look through."
    },
    "ortho_ch32_incipient_stages": {
        "title": "A Growing Tree and Its Stake",
        "analogy": "Each stage bends the tree a little: birth, feeding, habits, lost teeth. A small stake early does more than a strong rope later."
    },
    "ortho_ch32_preventive_procedures": {
        "title": "Keeping the Road Clear",
        "analogy": "Nothing is wrong with the traffic yet. You only remove fallen branches, keep the lanes open and teach the drivers."
    },
    "ortho_ch32_interceptive_procedures": {
        "title": "Turning the Wheel Early",
        "analogy": "The car has begun to drift. A small turn now brings it back; wait, and you need a tow truck."
    },
    "ortho_ch32_space_crowding": {
        "title": "Seats on a Bench",
        "analogy": "Slight squeeze: wait, people settle. A little more: ask one person to move in. Far too many: someone has to leave the bench."
    },
    "ortho_ch32_crossbite": {
        "title": "A Door Caught behind Its Frame",
        "analogy": "Closing harder never frees it. Slip a wedge behind the door and push it to the right side of the frame."
    },
    "ortho_ch32_midline_diastema": {
        "title": "A Rope between Two Boats",
        "analogy": "Bring the boats together before you cut and tie the rope. The new knot then holds them side by side instead of apart."
    },
    "ortho_ch31_cephalometric_technique": {
        "title": "The Passport Photo Booth",
        "analogy": "Same seat, same distance, same head position every time. Only then can this year's picture be compared with last year's."
    },
    "ortho_ch31_landmarks_planes": {
        "title": "Towns and Roads",
        "analogy": "Landmarks are towns and planes are the roads between them. Know where the towns are and the roads draw themselves."
    },
    "ortho_ch31_downs_analysis": {
        "title": "A Building Survey",
        "analogy": "Five readings check the frame of the building and five check the windows. Fix your opinion of the frame before you judge the windows."
    },
    "ortho_ch31_steiner_tweed_wits": {
        "title": "Two Flags on One Pole",
        "analogy": "Nasion is the pole; A and B are flags hanging from it. ANB is the gap between the flags. If the pole itself leans, measure on the ground instead: that is the Wits appraisal."
    },
    "ortho_ch36_serial_extraction_basis": {
        "title": "Thinning Seedlings",
        "analogy": "Too many seedlings in one tray never grow straight. A gardener removes a few at the right time and the rest fill the room by themselves."
    },
    "ortho_ch36_serial_extraction_methods": {
        "title": "Musical Chairs in Order",
        "analogy": "The teeth leave one by one, and each empty chair is taken by the next in line. Change the order and someone ends up without a seat."
    },
    "ortho_ch36_timely_wilkinson_extraction": {
        "title": "Making Room on a Bench",
        "analogy": "Serial and timely extraction make room at the front of the bench; Wilkinson's makes room at the back."
    },
    "ortho_ch35_preventive_interceptive": {
        "title": "Mending the Roof before the Rain",
        "analogy": "Prevention repairs the roof while the sky is clear. Interception runs in with a bucket when the first drops fall."
    },
    "ortho_ch35_space_loss": {
        "title": "A Book Missing from the Shelf",
        "analogy": "Pull one book from a tight row and the others lean into the gap. Try to push the book back a year later and there is no room."
    },
    "ortho_ch35_space_planning": {
        "title": "Measure before Buying the Sofa",
        "analogy": "Space analysis measures the wall and the sofa. If the sofa is wider, holding the wall empty does not help."
    },
    "ortho_ch35_space_maintainer_classification": {
        "title": "Reserving a Seat",
        "analogy": "A space maintainer is a bag on a train seat: it keeps the place until the rightful passenger, the permanent tooth, arrives."
    },
    "ortho_ch35_band_construction": {
        "title": "A Ring That Fits",
        "analogy": "A band is a ring for a molar: too tall and it bites the gum or the opposing tooth, too loose and food creeps underneath."
    },
    "ortho_ch35_band_and_loop": {
        "title": "A Doorstop with a Window",
        "analogy": "The band is the hinge and the loop is a doorstop with a hole in it, so the new tooth can walk through."
    },
    "ortho_ch35_arch_holding_appliances": {
        "title": "The Hoop of a Barrel",
        "analogy": "Staves fall inwards when some are missing. One hoop fixed to both sides keeps the whole barrel in shape."
    },
    "ortho_ch35_distal_shoe": {
        "title": "A Railway Buffer",
        "analogy": "The vertical arm stands under the gum like a buffer at the end of a track, so the arriving molar stops in the right place."
    },
    "ortho_ch35_functional_anterior_bonded": {
        "title": "A Bridge That Carries Traffic",
        "analogy": "A loop only fences off the gap. A functional maintainer is a bridge: the child can chew on it."
    },
    "ortho_ch35_removable_space_maintainers": {
        "title": "Spectacles",
        "analogy": "They work only when worn, are easy to clean, and are easily lost at school."
    },
    "ortho_ch35_space_regainers": {
        "title": "Opening a Closed Curtain",
        "analogy": "A spring rod placed between two curtains pushes them apart a little each day; once open, a hook must hold them there."
    },
    "ortho_ch30_habit_classification": {
        "title": "A Path across a Lawn",
        "analogy": "Walk the same line across a lawn every day and a path appears; soon the feet follow it without thinking. A habit is such a path, worn into the muscles by repetition."
    },
    "ortho_ch30_thumb_sucking_etiology": {
        "title": "A Lever and a Clamp",
        "analogy": "The thumb is a lever that tips the front teeth, while the sucking cheeks act like a clamp that squeezes the arch into a V."
    },
    "ortho_ch30_thumb_sucking_management": {
        "title": "Swap the Toy, Do Not Snatch It",
        "analogy": "Snatch a toy and the child holds tighter. Offer another one, like the roller of the blue grass appliance, and the first is forgotten."
    },
    "ortho_ch30_tongue_thrusting": {
        "title": "A Door That Does Not Shut",
        "analogy": "The tongue is like a cat at an open door: it slips through any gap. In simple thrust only the front door is open; in complex thrust the whole house is."
    },
    "ortho_ch30_tongue_thrust_management": {
        "title": "Learning a New Golf Swing",
        "analogy": "First practise the new movement slowly and on purpose, then do it so often that it works even when you are asleep."
    },
    "ortho_ch30_mouth_breathing": {
        "title": "A Tent with a Missing Pole",
        "analogy": "The tongue is the pole that holds the palate wide. Mouth breathing drops the pole, and the cheeks push the tent walls inwards."
    },
    "ortho_ch30_bruxism": {
        "title": "Driving with the Brake On",
        "analogy": "The engine runs all night against a locked brake: the pads (teeth), the hinges (joints) and the engine (muscles) all wear out."
    },
    "ortho_ch30_lip_nail_self_injurious": {
        "title": "A Wedge in a Door",
        "analogy": "The trapped lower lip is a wedge: every swallow drives it deeper, pushing the upper teeth out and the lower teeth in."
    },
    "pulp_ch56_rotary_systems": {
        "title": "From Hand Saw to Power Saw",
        "analogy": "Each new system is a better power tool: first one that shakes, then one that hums, then one that turns fully round with a flexible blade."
    },
    "pulp_ch56_rotary_technique": {
        "title": "A Round Brush in a Flat Tunnel",
        "analogy": "A round brush spinning in a flat, wide tunnel cleans only the middle. You still need a hand brush for the two corners: that is the H file."
    },
    "pulp_ch53_classification_iso": {
        "title": "Shoe Sizes for Files",
        "analogy": "Before standards, one maker's number 3 was another's number 5. ISO made file sizes like shoe sizes: the number and the color mean the same thing in every clinic."
    },
    "pulp_ch53_basic_obturating": {
        "title": "A Plumber's Tool Bag",
        "analogy": "First a thin wire to see if the pipe is open, then a hook to pull out the blockage, then a brush for the walls and lastly a rod to pack the filling. Each endodontic group does one of these jobs."
    },
    "pulp_ch53_files_reamers": {
        "title": "Screw, Drill and Grater",
        "analogy": "A reamer is a drill: it works only when turned. A K file is a rasp. An H file is a cheese grater held one way: it cuts only when pulled."
    },
    "pulp_ch52_classification_thermal": {
        "title": "Knocking on a Door",
        "analogy": "A thermal test is a knock on the door. If someone answers, somebody is home. If nobody answers, the house may be empty, or the person inside may only be deaf for now."
    },
    "pulp_ch52_electric_pulp_test": {
        "title": "Testing a Bulb",
        "analogy": "The electric tester closes a circuit through the tooth like a bulb tester. If a wire touches metal beside the socket, a dead bulb seems to work; if the contact is poor, a good bulb seems dead."
    },
    "pulp_ch52_vitality_experimental": {
        "title": "Traffic Camera for the Pulp",
        "analogy": "Laser Doppler is a speed camera watching red cells move. The pulse oximeter checks what they carry. Neither needs the patient to say a word."
    },
    "pulp_ch52_limitations": {
        "title": "A Smoke Alarm with a Low Battery",
        "analogy": "A silent alarm does not prove that there is no fire, and a beep does not prove that there is one. Pulp tests in children need a second look and a second day."
    },
    "pulp_ch51_pulp_features": {
        "title": "A Tent Inside a Brick Room",
        "analogy": "The pulp is soft tissue inside walls that cannot stretch. When a sprained ankle swells the skin gives way; when a pulp swells nothing gives, so pressure and pain rise at once."
    },
    "pulp_ch51_pulp_diseases": {
        "title": "Doorbell and Fire Alarm",
        "analogy": "Reversible pulpitis is a doorbell: it rings only when pressed and stops at once. Irreversible pulpitis is a fire alarm: it goes off by itself and keeps ringing."
    },
    "pulp_ch51_periapical_lesions": {
        "title": "Smoke Under the Door",
        "analogy": "The pulp is the burning room and the bone at the apex is the corridor. An acute abscess is thick smoke filling it; a sinus tract is a window that lets smoke out, so nobody complains while the fire goes on."
    },
    "pulp_ch51_diagnosis": {
        "title": "A Young Witness",
        "analogy": "A child is a witness who may forget, exaggerate or be afraid. Listen first, then check the story against the evidence: touch, tapping, radiograph and bleeding."
    },
    "pulp_ch50_general_anterior": {
        "title": "A Big Room with Thin Walls",
        "analogy": "A primary tooth is a small house with one big room and thin walls. A nail driven into any wall soon reaches the room, just as a small cavity soon reaches the pulp."
    },
    "pulp_ch50_molars": {
        "title": "Streams in a Delta",
        "analogy": "The canals of a primary molar are not neat pipes. They are flat streams that split and join like a river delta, so a brush in one channel does not clean the others."
    },
    "resto_ch49_anterior_ssc_preveneered": {
        "title": "Armour with a Painted Front",
        "analogy": "The steel crown is strong armour. An open face crown has a window cut in the armour and filled in white. A preveneered crown comes painted from the factory, and the paint chips if the armour is bent."
    },
    "resto_ch49_polycarbonate_strip": {
        "title": "Jelly in a Mould",
        "analogy": "A strip crown is a mould: fill it, let it set and peel the mould away. A polycarbonate crown is a ready cup that is lined, fitted and left in place."
    },
    "resto_ch49_shell_recent_zirconia": {
        "title": "Tailor, Ready-Made and Stone",
        "analogy": "A shell crown is tailored on a model. A Pedo Jacket is a ready-made coat in one size. Zirconia is stone: it will not bend, so the tooth must be shaped to suit it."
    },
    "resto_ch48_ssc_definition_classification": {
        "title": "Ready-Made Shoes",
        "analogy": "A stainless steel crown is a shoe from the shelf, not one made to measure. Some come as plain leather that needs all the shaping, some are half finished and some fit almost at once."
    },
    "resto_ch48_ssc_indications_evaluation": {
        "title": "Helmet for a Cracked Shell",
        "analogy": "When a shell has lost too many walls, one more patch will not hold it. A full helmet does. But nobody buys a helmet for a shell that will be thrown away next month."
    },
    "resto_ch48_ssc_selection_preparation": {
        "title": "Sharpening a Pencil to Fit Its Cap",
        "analogy": "Take a little off the top and shave the two sides smoothly. Leave a step on the side and the cap stops there."
    },
    "resto_ch48_ssc_adaptation_cementation": {
        "title": "Fitting a Jar Lid",
        "analogy": "The lid must be the right height, curved like the jar and turned in at the rim. Then it snaps on, stays on and keeps things out."
    },
    "resto_ch48_hall_technique": {
        "title": "Locking the Thief in an Empty Room",
        "analogy": "The bacteria are not chased out. They are sealed in with no food, so they cannot go on with the damage."
    },
    "resto_ch48_ssc_modifications_complications": {
        "title": "Altering a Ready-Made Belt",
        "analogy": "Too long: overlap and stitch. Too short: sew in an extra piece. The crown is altered in the same way, with a welder in place of a needle."
    },
    "resto_ch47_art_concept_armamentarium": {
        "title": "A Workshop Without Electricity",
        "analogy": "ART is a carpenter with hand tools in a village without power. A good seat, good light, a helper to mix the glue and the right tool for each job matter more than a machine."
    },
    "resto_ch47_art_procedure_evidence": {
        "title": "Pressing Putty into a Window",
        "analogy": "Scrape the edges clean, wet them, press the putty with an oiled thumb until it holds, trim the extra and leave it alone while it hardens."
    },
    "resto_ch46_concept_principles": {
        "title": "Fire in the House",
        "analogy": "The old way knocked down half the house after every fire. Minimal intervention puts out the fire first, saves what is singed, mends only the burnt part and patches old repairs instead of rebuilding."
    },
    "resto_ch46_site_size_management": {
        "title": "Address and Size",
        "analogy": "Site is the address of the lesion and size is how big the crowd is. Two numbers tell the next dentist where to go and how much help is needed."
    },
    "resto_ch46_tunnel_slot_proximal": {
        "title": "Three Ways into a Locked Room",
        "analogy": "The tunnel goes in through the roof and leaves the wall standing. The slot takes out a small piece of the wall. The proximal approach walks in through the neighbour's broken wall."
    },
    "resto_ch46_prr_lamination_smart": {
        "title": "Cushion and Tile",
        "analogy": "Glass ionomer is the cushion that grips the floor. Composite is the hard tile on top. A tile on bare floor lifts, and a bare cushion wears out."
    },
    "resto_ch46_when_to_restore_deep_caries": {
        "title": "Starving the Garrison",
        "analogy": "You need not kill every bacterium in the fort. Seal the gates well and those inside starve. Digging for the last one may break into the pulp."
    },
    "resto_ch45_silver_amalgam": {
        "title": "Sugar Cubes in Syrup",
        "analogy": "Mercury is the syrup and alloy particles are wrapped sugar cubes. Rubbing removes the wrapper, the outside melts and new crystals glue the leftover cubes together."
    },
    "resto_ch45_mercury_bonded_amalgam": {
        "title": "Glue Under the Wallpaper",
        "analogy": "Ordinary amalgam is a plug wedged into a hole; water creeps around it. Bonded amalgam has glue behind it, so the wall is held together and nothing creeps in."
    },
    "resto_ch45_composite_types": {
        "title": "Concrete with Different Stones",
        "analogy": "Resin is cement and filler is stone. Big stones make strong but rough concrete, sand makes it smooth but weak, and a mixture gives both. Too much water and it flows, but it shrinks."
    },
    "resto_ch45_composite_technique": {
        "title": "Painting a Thick Wall",
        "analogy": "One thick coat dries on top and stays wet below. Thin coats dry right through. Composite is the same: thin layers, with the lamp close and straight."
    },
    "resto_ch45_calcium_hydroxide_liners": {
        "title": "A Building Site, Not a Brick Supplier",
        "analogy": "Calcium hydroxide clears the bacteria and fences off the site. The bricks, calcium and phosphate, are brought by the pulp's own blood supply."
    },
    "resto_ch45_gic_composition_setting": {
        "title": "Quick Scaffold, Then Steel",
        "analogy": "Calcium chains are a bamboo scaffold: up in minutes but spoiled by rain. Aluminium chains are the steel frame that comes later. Keep the rain off until the steel is in."
    },
    "resto_ch45_gic_clinical_modifications": {
        "title": "A Rechargeable Battery",
        "analogy": "Glass ionomer gives out fluoride like a battery, strongly at first and then steadily. Fluoride paste or gel charges it again. Compomer is a battery without a charger."
    },
    "resto_ch44_primary_permanent_differences": {
        "title": "A Small House with Thin Walls",
        "analogy": "A primary tooth is a small house with thin walls and very large rooms. Knock a little too hard on the wall and you are inside the pulp. A permanent tooth has thick walls and small rooms."
    },
    "resto_ch44_cavity_classification": {
        "title": "Address and Damage Report",
        "analogy": "Black writes only the address of the damage: which street, which door. Mount and Hume add how bad it is, so the repair can be sized to the damage."
    },
    "resto_ch44_cavity_principles": {
        "title": "Building a Drawer",
        "analogy": "Outline is where you cut. Resistance is a drawer that does not crack under weight. Retention is a drawer that does not fall out. Convenience is a handle you can reach."
    },
    "resto_ch44_primary_modifications": {
        "title": "Digging Above a Water Pipe",
        "analogy": "The pulp horn is a water pipe just below the soil. In a small garden you dig a narrow and shallow bed with rounded corners, because one deep cut floods everything."
    },
    "resto_ch44_rubber_dam": {
        "title": "Raincoat, Hanger and Clip",
        "analogy": "The tooth wears a raincoat, the hanger keeps the coat stretched and the clip keeps it from flying away. The child already knows all three, so nothing new is frightening."
    },
    "resto_ch44_matrix_wedges": {
        "title": "Mould and Doorstop",
        "analogy": "Concrete needs a mould to take its shape: that is the matrix. A doorstop pushed at the bottom keeps the mould tight so nothing leaks out: that is the wedge."
    },
    "resto_ch44_air_abrasion": {
        "title": "Sand on a Windy Beach",
        "analogy": "Wind with fine sand wears away soft paint without touching you with a tool. Air abrasion does the same to a tooth, but in a stream as thin as a needle."
    },
    "prev_ch03_infant_oral_health_care": {
        "title": "Guarding an Empty House",
        "analogy": "It is easier to keep intruders out of an empty house than to throw them out later. The first settlers open the door for worse ones, so the guard must be there before they arrive."
    },
    "prev_ch03_feeding_weaning_pacifiers": {
        "title": "Turning Down the Light",
        "analogy": "Switch off a child's night light at once and there are tears. Dim it over three weeks and the child barely notices. The sleep-time bottle fades the same way, with water."
    },
    "prev_ch03_infant_hygiene_guidance": {
        "title": "A Road Map Before the Trip",
        "analogy": "Anticipatory guidance is a map given before the journey. It shows the next town and the bad stretch of road, so the parent slows down before the bend."
    },
    "prev_ch03_parent_counselling": {
        "title": "Preparing the Soil",
        "analogy": "A good seed fails in poor soil. The child is the seed and the home is the soil, so the dentist works on the parents first."
    },
    "prev_ch03_parent_education_by_age": {
        "title": "From Driver to Passenger",
        "analogy": "At 3 the parent drives. At 10 the parent sits beside the learner. With a teenager the parent can only advise from the back seat, and shouting makes the driving worse."
    },
    "prev_ch28_poh_program_positions": {
        "title": "Same Destination, Different Vehicle",
        "analogy": "Every traveller wants to reach the same city, a clean mouth. One walks alone, one needs a guide, one needs to be carried by two people. The program only chooses the vehicle."
    },
    "prev_ch28_aids_brush_modifications": {
        "title": "Tailor, Not Shop",
        "analogy": "A shop sells one size. A tailor looks at the person first: a strap for the hand that cannot hold, a thick grip for the hand that cannot close, a long handle for the arm that cannot reach."
    },
    "prev_ch27_plaque_disclosing_agents": {
        "title": "Footprints in Fresh and Old Snow",
        "analogy": "Plain dye tells you someone walked there. Two-tone dye tells you when: red marks are fresh steps, blue marks are a path that has been used for days."
    },
    "prev_ch27_dentifrices": {
        "title": "Washing the Dishes",
        "analogy": "The abrasive is the scrubber, the detergent is the soap, water carries both, the humectant keeps the sponge moist, and fluoride is the protective coat put on after washing."
    },
    "prev_ch27_toothbrush_powered": {
        "title": "Broom and Vacuum Cleaner",
        "analogy": "A broom works well in skilled hands. A vacuum cleaner does the moving for you, so it helps most when the hands are weak or the room is full of furniture, like braces."
    },
    "prev_ch27_brushing_techniques": {
        "title": "Learning to Write",
        "analogy": "A child first scribbles in broad strokes and only later joins letters. Scrub is the scribble that still covers the page; Bass is joined writing and needs a trained hand."
    },
    "prev_ch27_interdental_irrigation": {
        "title": "Cleaning Between Books",
        "analogy": "A cloth cleans the front of a bookshelf. Tight books need a thin card slid between them, wide gaps need a brush. Floss is the card and the interproximal brush fills the gap."
    },
    "prev_ch27_chemical_plaque_control": {
        "title": "Paint That Stays Wet",
        "analogy": "Most rinses are like water on a wall, gone in minutes. Chlorhexidine soaks into the wall and keeps seeping out for hours, so germs cannot settle."
    },
    "prev_ch27_home_hygiene_by_age": {
        "title": "Learning to Ride a Bicycle",
        "analogy": "First the parent pushes, then holds the seat, then runs alongside, then only watches. Let go too early and the child falls; in brushing, the fall is caries."
    },
    "prev_ch25_principles_diet_caries": {
        "title": "Rain on a Roof",
        "analogy": "One heavy shower runs off a roof; a drizzle all day soaks it through. Sugar at one meal is the shower, and sticky snacks all day are the drizzle."
    },
    "prev_ch25_diary_diet_score": {
        "title": "A Household Expense Book",
        "analogy": "Nobody knows where the money goes until it is written down. The diary shows where the sugar goes, and the score is the balance: good foods are income, sweets are spending."
    },
    "prev_ch25_counseling_visit_motivation": {
        "title": "A Guide, Not a Driver",
        "analogy": "A directive counselor drives the car and the passenger never learns the road. A nondirective counselor reads the map while the patient drives, so the patient can find the way home alone."
    },
    "prev_ch24_definitions_energy_rda": {
        "title": "Rent, Travel and Bank Charges",
        "analogy": "Basal metabolism is the rent you pay even when you stay in bed. Activity is travel, more on busy days. Specific dynamic action is the bank charge for every deposit, and protein carries the highest charge."
    },
    "prev_ch24_vitamins_minerals": {
        "title": "Tools, Not Bricks",
        "analogy": "Vitamins are the workmen's tools and minerals are part of the bricks. With no tools the bricks lie unused; with no bricks the tools have nothing to build."
    },
    "prev_ch24_food_groups_servings": {
        "title": "A Cricket Team",
        "analogy": "Each food group plays its own position. Eleven bowlers do not make a team, and extra bread cannot do the job of milk."
    },
    "prev_ch24_pyramid_myplate_goals": {
        "title": "From a Map to a Photograph",
        "analogy": "The pyramid is a map that must be explained. The plate is a photograph of dinner: look at your own plate and see what is missing."
    },
    "prev_ch24_aapd_beverages_sugar": {
        "title": "A Daily Sugar Purse",
        "analogy": "A child starts each day with about six coins of sugar to spend. One can of soda costs ten, so the purse is empty before lunch."
    },
    "prev_ch29_environment_foods_metabolism": {
        "title": "Salary, Savings and Spending",
        "analogy": "Fluoride is paid into the blood through the stomach. Some is saved in bone and teeth, and the kidney spends the rest within a day."
    },
    "prev_ch29_history_milestone_studies": {
        "title": "A Detective Story",
        "analogy": "McKay found the stain, Churchill named the suspect and Dean showed how much was a crime and how much was a help."
    },
    "prev_ch29_mechanism_of_action": {
        "title": "Filling a Missing Brick",
        "analogy": "A wall with missing bricks is weak. Fluoride is a brick that fits the gap exactly, so acid finds it harder to pull the wall down."
    },
    "prev_ch29_water_school_fluoridation": {
        "title": "Salt in the Family Pot",
        "analogy": "Seasoning the whole pot reaches everyone at the table without asking each one. If people eat more on hot days, you season it more lightly."
    },
    "prev_ch29_salt_milk_supplements": {
        "title": "Different Delivery Vans",
        "analogy": "The parcel is the same; the van changes. Where there is no water pipe, salt reaches almost every kitchen, while milk reaches only some."
    },
    "prev_ch29_topical_naf_snf2_apf": {
        "title": "Paint That Skins Over",
        "analogy": "Sodium fluoride is like paint that forms a skin: more paint on top does not soak in. Stannous and acidulated fluoride have to be kept wet."
    },
    "prev_ch29_varnish_foam_sdf": {
        "title": "A Plaster Against a Splash",
        "analogy": "A rinse is a splash that runs off. Varnish is a plaster that stays and keeps releasing. SDF stops the rot but leaves a black mark."
    },
    "prev_ch29_self_applied_slow_release": {
        "title": "Drip Irrigation",
        "analogy": "A plant does better with a steady drip than with a bucket once a month. Paste twice a day, or a slow-release device, is the drip."
    },
    "prev_ch29_toxicity_fluorosis": {
        "title": "Dose Makes the Poison",
        "analogy": "One tablet cures, a full bottle harms. Too much at once is an emergency; a little too much for years marks the teeth and stiffens the bones."
    },
    "prev_ch29_defluoridation_nalgonda": {
        "title": "Clearing Muddy Water",
        "analogy": "Alum makes fine particles clump and sink. Fluoride is carried down with the clumps, and the clear water on top is safe to draw."
    },
    "prev_ch29_methods_horizon_vaccine": {
        "title": "Guard Dog or Hired Guard",
        "analogy": "Active immunity trains your own guard dog, which remembers the thief. Passive immunity hires a guard who leaves when the contract ends."
    },
    "prev_ch26_morphology_fissure_caries_history": {
        "title": "Cracks in a Pavement",
        "analogy": "Dirt collects in the cracks of a pavement, not on the flat stone. A brush sweeps the stone but never reaches the bottom of a narrow crack."
    },
    "prev_ch26_types_properties_products": {
        "title": "Choosing a Grout",
        "analogy": "Runny grout fills narrow gaps but wears; stiff grout lasts but may stand proud and need trimming. Unfilled and filled sealants behave the same way."
    },
    "prev_ch26_case_selection_sealant_cycle": {
        "title": "Paint Before the Rust",
        "analogy": "Paint protects sound metal and can hold back a speck of rust. Once the rust has eaten through, painting over it is not enough and the part needs repair."
    },
    "prev_ch26_acid_etching_technique": {
        "title": "Roots in Tilled Soil",
        "analogy": "Etching tills the smooth ground into tiny holes. The resin sends roots into them and locks. A film of saliva is like plastic sheeting over the soil."
    },
    "prev_ch26_retention_cost_safety_evidence": {
        "title": "A Raincoat That Needs Checking",
        "analogy": "A raincoat protects only where it is whole. Sealants work the same way: check them at every visit and patch the gaps."
    },
    "caries_ch43_principle_caridex": {
        "title": "Soaking a Burnt Pan",
        "analogy": "Scrubbing a burnt pan scratches it. Soak it first and only the burnt layer lifts off: that is chemomechanical caries removal."
    },
    "caries_ch43_carisolv": {
        "title": "Three Keys for One Lock",
        "analogy": "Each amino acid carries a different charge, like three keys that together open the whole length of the damaged collagen."
    },
    "caries_ch43_papain_gel": {
        "title": "Raw Papaya and Tough Meat",
        "analogy": "Cooks rub raw papaya on tough meat to soften it. The same enzyme softens the damaged collagen of carious dentin."
    },
    "caries_ch42_definition_clinical_features": {
        "title": "A Forest Fire, Not a Campfire",
        "analogy": "Ordinary caries is a small campfire in one place. Rampant caries is a forest fire: sudden, everywhere, and burning trees that usually do not catch."
    },
    "caries_ch42_treatment_prevention": {
        "title": "Turn Off the Tap Before Mopping",
        "analogy": "Mopping a flooded floor is useless while the tap runs. Control diet, plaque and fluoride first, then restore."
    },
    "caries_ch41_definition_classification_stages": {
        "title": "An Apple Left on the Shelf",
        "analogy": "First a dull patch, then a brown spot, then a soft hole, and at last it breaks in your hand. ECC goes through the same four steps."
    },
    "caries_ch41_primary_risk_factors": {
        "title": "A Night-Long Party",
        "analogy": "Give the bacteria sugar at bedtime, send the cleaning staff (saliva) home, and the party runs all night on the upper front teeth."
    },
    "caries_ch41_secondary_risk_factors": {
        "title": "Why Some Houses Leak",
        "analogy": "Rain falls on every house. Thin roofs, poor repairs and no money for a plumber decide which ones leak."
    },
    "caries_ch41_prevention_barriers": {
        "title": "Guarding the Gate",
        "analogy": "Germs enter from the mother's mouth as the first teeth appear. Guard that gate, and the rest of the wall is easier to defend."
    },
    "caries_ch41_management": {
        "title": "Put Out the Fire, Find the Stove, Rebuild",
        "analogy": "Visit one puts out the fire, visit two finds what caused it, visit three rebuilds the house."
    },
    "caries_ch40_classification_conventional": {
        "title": "Finding a Leak in a Wall",
        "analogy": "You look for a stain, tap the wall, shine a torch, or take an X-ray. Poking a damp patch with a screwdriver finds the leak but makes the hole."
    },
    "caries_ch40_advanced_radiography": {
        "title": "Spot the Difference",
        "analogy": "Lay two nearly identical pictures over each other and cancel what matches. Only what changed is left: that is subtraction radiography."
    },
    "caries_ch40_light_laser_fluorescence": {
        "title": "Torch Through a Hand",
        "analogy": "Shine a torch through your fingers and the bones show as shadows. Decay blocks light in the same way in transillumination."
    },
    "caries_ch40_electrical_ultrasonic_other": {
        "title": "Dry Wood and Wet Wood",
        "analogy": "Dry wood does not carry current; wet wood does. Sound enamel is dry wood, and a carious pore full of saliva is wet wood."
    },
    "caries_ch39_etiology_risk_factors": {
        "title": "Fire Needs Four Things",
        "analogy": "Fuel, a spark, something to burn and enough time make a fire. Remove any one and it goes out: that is the caries tetralogy."
    },
    "caries_ch39_risk_definitions_high_risk": {
        "title": "Weather Forecast, Not a Thermometer",
        "analogy": "A thermometer tells today's temperature, like an activity test. A forecast tells what is coming, like risk assessment."
    },
    "caries_ch39_microbial_tests": {
        "title": "Counting Ants on Sugar",
        "analogy": "Leave a strip out and count the ants that stick to it. Many ants mean the kitchen invites them, though the wall may still be sound."
    },
    "caries_ch39_activity_tests_buffer": {
        "title": "How Fast Does the Milk Turn Sour?",
        "analogy": "Milk full of bacteria turns sour quickly. The Snyder and Alban tubes ask the same of saliva, with color in place of taste."
    },
    "caries_ch39_cariogram": {
        "title": "Slices of a Pizza",
        "analogy": "Four people take slices from the pizza and what remains is yours. The green slice is the child's chance of staying free of caries."
    },
    "caries_ch39_cat_aapd_pathways": {
        "title": "Traffic Lights for Teeth",
        "analogy": "Green means routine checks, amber means slow down and watch, red means stop and act every three months."
    },
    "caries_ch38_definition_classification": {
        "title": "Many Labels, One Leak",
        "analogy": "A leaking roof can be described by where it leaks, how fast, how old it is and how many rooms are wet. Caries is the same: one disease, named from several angles."
    },
    "caries_ch38_epidemiology_decline": {
        "title": "Fewer Fires in Town",
        "analogy": "When fires fall in a town, it may be the smoke alarms, the wiring or the fire brigade. Caries fell for many reasons at once, with fluoride toothpaste as the alarm in every house."
    },
    "caries_ch38_theories": {
        "title": "Solving a Crime Over Centuries",
        "analogy": "First a worm was blamed, then the body's fluids, then acid, then germs. Miller put the germs and the acid at the same scene and closed most of the case."
    },
    "caries_ch38_current_concept_stephan": {
        "title": "A Bank Account of Mineral",
        "analogy": "Every sugar snack is a withdrawal of mineral and every quiet hour is a deposit by saliva. Caries starts when withdrawals come faster than deposits."
    },
    "caries_ch38_histopathology": {
        "title": "A Wall Rotting Behind the Paint",
        "analogy": "The paint on a damp wall may look sound while the plaster behind it has turned porous. The surface zone is the paint and the body of the lesion is the plaster."
    },
    "caries_ch38_saliva": {
        "title": "The River That Cleans the City",
        "analogy": "A flowing river carries away rubbish, brings minerals and dilutes acid spills. When the river dries, the rubbish and acid stay where they fall."
    },
    "caries_ch38_diet_studies": {
        "title": "One Meal or a Dripping Tap",
        "analogy": "A bucket of water poured once drains away; a tap dripping all day rots the floor. Sticky sugar between meals is the dripping tap."
    },
    "caries_ch38_sugar_substitutes": {
        "title": "A Key That Fits but Does Not Turn",
        "analogy": "Sugar substitutes fit the lock of the taste bud, but the bacteria cannot turn them into acid."
    },
    "caries_ch38_vaccine_replacement": {
        "title": "Guards or a Better Tenant",
        "analogy": "A vaccine posts guards who stop S. mutans at the door. Replacement therapy lets the room to a harmless tenant who never leaves."
    },
    "behav_ch23_dentally_handicapped_shcn": {
        "title": "A Ramp Beside the Stairs",
        "analogy": "A building with only stairs shuts some people out, though nothing is wrong with the rooms inside. The dental home is the ramp: the same care, with the route made fit for the child."
    },
    "behav_ch23_mental_retardation_cerebral_palsy": {
        "title": "One Step at a Time on a Moving Bus",
        "analogy": "A child who tires or loses focus needs one short instruction at a time; a child whose muscles move on their own needs a firm hold and a warning before each turn, like a passenger on a moving bus."
    },
    "behav_ch23_autism_vision_hearing": {
        "title": "Use the Door That Is Open",
        "analogy": "If one door is locked, use the next. The blind child learns the clinic by touch, the deaf child by sight, and the autistic child by finding everything exactly where it was last time."
    },
    "behav_ch23_adolescent_changes": {
        "title": "A House Under Renovation",
        "analogy": "The adolescent is a house being rebuilt while people live in it: walls move, wiring changes and the bill comes later. The dentist checks each room, because a stain may point to a leak elsewhere."
    },
    "behav_ch23_adolescent_psychology": {
        "title": "Learning to Drive",
        "analogy": "A learner needs his own hands on the wheel with a calm instructor beside him. Grab the wheel and he resists; leave the car and he crashes. Firm but kind is the instructor's seat."
    },
    "behav_ch22_definitions_guidelines": {
        "title": "A Dimmer Switch, Not an On-Off Button",
        "analogy": "Sedation works like a dimmer: each turn makes the room darker, and it is easy to go further than planned. Conscious sedation is the setting where the light is low but the child still answers and breathes for himself."
    },
    "behav_ch22_routes_sedation": {
        "title": "Six Roads to the Same Town",
        "analogy": "One road is quick but needs an expert driver, another is easy but slow and hard to turn back on. The dentist picks the road by the child, the distance and the help available."
    },
    "behav_ch22_nitrous_oxide": {
        "title": "Floating in Warm Water",
        "analogy": "The child feels light and warm, still hears you and can answer, and the feeling drains away in minutes once the gas is changed to oxygen."
    },
    "behav_ch22_sedative_drugs": {
        "title": "Tools of Different Strength",
        "analogy": "A toolbox has a small hammer and a heavy one. Midazolam is the small quick tool for short jobs; propofol and the barbiturates are heavy tools that need an expert hand."
    },
    "behav_ch22_reversal_complications": {
        "title": "Keep the Fire Extinguisher Next to the Stove",
        "analogy": "Nobody plans a kitchen fire, but the extinguisher stays within reach. Flumazenil, naloxone, oxygen and a bag-mask are the extinguisher for every sedation."
    },
    "behav_ch22_general_anesthesia": {
        "title": "Preparing an Aircraft for Take-off",
        "analogy": "Checks two weeks before, fuel rules, a checklist at the gate and oxygen before take-off. General anesthesia is safe because each check is done in order."
    },
    "behav_ch21_definitions_word_pictures": {
        "title": "Reading the Label Before Using the Product",
        "analogy": "A label tells you what to expect from what is inside. A word picture is the label for an age: it tells you a two-year-old will listen for a few minutes only, while a five-year-old can follow a whole story, so you plan the visit to fit."
    },
    "behav_ch21_factors_dentist_role": {
        "title": "Preparing for a Guest",
        "analogy": "You cannot change the guest's past or mood, but you can tidy the house, choose the right hour and greet them warmly. The dentist works the same way: control the clinic, the clock and your own conduct, and allow for the rest."
    },
    "behav_ch21_maternal_influence": {
        "title": "The Plant and the Gardener",
        "analogy": "Too much water, too little water or a cramped pot each make a plant grow differently. The way a mother gives care, freedom or control shapes the child who arrives in the chair, so look at the gardener to understand the plant."
    },
    "behav_ch21_classification_behaviour": {
        "title": "Traffic Signals With an Arrow",
        "analogy": "Red, amber and green tell a driver what to do now, and an arrow shows where things are heading. The Frankl ratings show the child's behavior today and the arrow records whether it is getting better."
    },
    "behav_ch21_communication_tsd": {
        "title": "Teaching a Child to Swim",
        "analogy": "A good coach explains the water, lets the child dip a hand, and only then goes in, doing exactly what was promised. Tell-show-do builds trust in the same order."
    },
    "behav_ch21_behaviour_modification": {
        "title": "Climbing Stairs One Step at a Time",
        "analogy": "Nobody jumps to the top floor. The child climbs from the easy polish to the injection one step at a time, with praise on every landing, and watching another child climb first makes it easier."
    },
    "behav_ch21_distraction_coping_hypnosis": {
        "title": "Watching a Film on a Long Flight",
        "analogy": "A passenger absorbed in a film hardly notices the bumps. Distraction, imagery and hypnosis fill the child's attention so that less is left for the drill."
    },
    "behav_ch21_voice_control_home_restraint": {
        "title": "The Emergency Brake",
        "analogy": "The brake under glass is there for rare moments, with rules on who may use it and for how long. Hand over mouth and restraint are the emergency brake of behavior management, never the way to drive."
    },
    "behav_ch20_self_report_scales": {
        "title": "A Weather Forecast Before the Trip",
        "analogy": "Checking the forecast before a trip tells you whether to pack an umbrella. A two-minute anxiety questionnaire in the waiting room is the forecast for the appointment: a high score means plan a slower, gentler visit before the storm arrives in the chair."
    },
    "behav_ch20_observational_picture_scales": {
        "title": "Pointing at a Mood Chart",
        "analogy": "A child too young to describe feelings can still point to a sad or happy face on a chart. Picture scales let the child point; observational scales let the dentist read the signs - from a relaxed smile at 0 to a child who must be held at 5."
    },
    "behav_ch19_emotions": {
        "title": "Reading a Baby's Different Alarms",
        "analogy": "A house has different alarms - fire, burglar, low battery - and each needs a different response. A child's cries are alarms too: a siren-like wail is protest, sobbing with floods of tears is being overwhelmed, a single quiet tear is real hurt, and a steady hum is the child covering the noise of the drill."
    },
    "behav_ch19_fear_anxiety_phobia": {
        "title": "A Dog Seen, a Dog Imagined",
        "analogy": "Shaking at a barking dog in front of you is fear; dreading that a dog might be round the next corner is anxiety; replaying yesterday's dog in your head is worry; refusing to walk down any street where a dog ever lived is phobia."
    },
    "behav_ch19_dental_fear": {
        "title": "Five Locks on One Door",
        "analogy": "Dental fear is a door held shut by five locks - pain, broken trust, losing control, not knowing, and someone in your personal space. Opening one lock is not enough; the dentist works on each: painless technique, honesty, small choices, tell-show-do, and respect for the child's space."
    },
    "behav_ch18_definitions_theories": {
        "title": "Different Maps of the Same City",
        "analogy": "A road map, a metro map and a tourist map all show the same city but help with different trips. The theories of child psychology are maps of the same child: some show the inner forces and stages (psychodynamic), others show how habits are learned (learning theories). The dentist picks the map that fits the problem in the chair."
    },
    "behav_ch18_freud": {
        "title": "An Iceberg With Three Crew Members",
        "analogy": "Only the tip of an iceberg shows above water; most of it is hidden. Freud saw the mind that way, steered by three crew: an impatient passenger who wants everything now (id), a captain who checks the weather and decides (ego), and a strict rule-keeper (superego)."
    },
    "behav_ch18_erikson": {
        "title": "Eight Levels of a Video Game",
        "analogy": "Each level of a game has one boss to beat before the next level opens. Erikson's eight stages are levels, each with one crisis; a child who skips a boss carries that weakness into every later level, so the dentist helps the child win the boss of the current level."
    },
    "behav_ch18_piaget": {
        "title": "Software Upgrades of the Mind",
        "analogy": "A phone with old software cannot run a new app, however clearly you explain it. A 5-year-old runs 'preoperational' software, so explain brushing as 'it makes teeth shiny'; by 12 the mind has the upgrade to understand germs, acids and prevention."
    },
    "behav_ch18_learning_theories": {
        "title": "The Doorbell and the Biscuit Jar",
        "analogy": "A dog that hears the doorbell every time biscuits arrive soon drools at the bell alone (classical conditioning). Give a child a sticker after a calm visit and calm visits become more likely (operant). Let the child watch a calm sibling first and the child copies the calm (social learning)."
    },
    "behav_ch18_maslow_mahler": {
        "title": "Building a House From the Foundation Up",
        "analogy": "You cannot paint the top floor of a house that has no foundation. A hungry, frightened child is missing the lower floors - food and safety - so praise and explanations (the upper floors) cannot hold until the child first feels safe."
    },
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
    "surg_ch63_classification_etiology": {
        "title": "Sorting Damage After a Car Crash",
        "analogy": "An insurer could list a crash only by how much of the bumper broke (Ellis and Davey numbers), or separately record the body, the axle, the road and the paint (Andreasen's groups). The second takes longer to write but tells the mechanic exactly what to fix - and how hard the car was hit, by what and from which side (Hallet's factors) predicts the damage."
    },
    "surg_ch63_examination_diagnosis": {
        "title": "A Mechanic Checks the Driver First",
        "analogy": "After an accident the paramedic checks the driver's breathing and head before anyone looks at the dented door. Likewise the injured child is screened for airway and head injury first; only then are the face, the gums and each tooth examined, always comparing with an undamaged tooth so the child's answers can be trusted."
    },
    "surg_ch63_crown_root_fractures": {
        "title": "A Cracked Branch on a Young Tree",
        "analogy": "If only the bark is chipped you paint it (enamel); a deeper cut needs sealing so rot cannot get in (dentin); a cut into the living core must be dressed quickly and kept alive so the young tree can keep growing (pulp in an open apex). A crack low in the trunk heals if splinted; one at the soil line lets infection in."
    },
    "surg_ch63_luxation_injuries": {
        "title": "A Fence Post Knocked in Different Directions",
        "analogy": "A fence post that is only shaken stays upright but sore (concussion), one that wobbles is loose (subluxation), one driven deeper looks shorter (intrusion), one pulled up looks taller (extrusion), and one knocked sideways jams in the broken ground (lateral luxation) and must be freed before it can be straightened."
    },
    "surg_ch63_avulsion_reimplantation": {
        "title": "Replanting a Seedling",
        "analogy": "A seedling pulled from the soil survives if pushed straight back or kept in a wet tray; left to dry in the sun its fine root hairs die within minutes. The living hairs on a tooth root are the periodontal ligament cells: milk or Hank's solution is the wet tray, and the drying time decides whether the root reattaches or fuses with the bone."
    },
    "surg_ch63_splinting": {
        "title": "A Soft Cast, Not a Plaster Block",
        "analogy": "A sprained ankle heals better in a supportive brace that allows slight movement than in a rigid block that stiffens the joint. A thin flexible wire bonded to the neighbours holds a loosened tooth while letting it move slightly, which helps the ligament heal instead of fusing to bone."
    },
    "surg_ch63_primary_dentition_trauma": {
        "title": "A Baby Tooth Sitting on an Egg",
        "analogy": "A baby tooth sits directly over its permanent successor like a stone resting on an egg. Treatment is planned around protecting the egg: often the gentlest choice is to watch and wait, and a knocked-out baby tooth is never pushed back because it could crack the egg or be inhaled."
    },
    "surg_ch65_maxillofacial_evaluation": {
        "title": "A Green Twig and a Dry Stick",
        "analogy": "Bend a dry stick and it snaps cleanly; bend a green twig and it only cracks on one side. A child's face is the green twig - springy, padded with fat and tucked under a large skull - so it fractures less often and differently, but it is still growing, so any damage can show up years later as a crooked face."
    },
    "surg_ch65_soft_tissue_injuries": {
        "title": "Mending a Torn Sleeve Neatly",
        "analogy": "A tailor washes the grit out of a torn sleeve, lines up the seams and the edge of the cuff first, then stitches the lining, the cloth and finally the visible outer layer. Close a child's facial wound the same way - clean, align the landmarks (vermilion border, eyelid margin), and close inside to outside - or the mismatch shows for life."
    },
    "surg_ch65_mandibular_fractures": {
        "title": "Splinting a Box Full of Eggs",
        "analogy": "A child's jaw is like a carton holding eggs (the developing teeth): you cannot drive nails through it, so you clamp a moulded cover over it with straps around the outside (cap splint and circummandibular wires) for a short time, and you keep the hinge (condyle) moving so it does not seize."
    },
    "surg_ch65_midface_fractures": {
        "title": "A Building Without a Basement Yet",
        "analogy": "The child's midface is like a house whose basement rooms (the sinuses) have not been dug yet - solid, low and protected under a large roof, so it rarely collapses. Once the rooms are hollowed out in adolescence the house develops weak floors, and the classic Le Fort cracks appear."
    },
}

FLASHCARDS = {
    "intro_ch04_clinic_design": [
        {"q": "Compartments of a pedodontic clinic?", "a": "Four to five: play, waiting, front desk, consulting, operatory, with staff area (TPD4 p57-58)."},
        {"q": "Horse-shoe pattern?", "a": "In by one door and out by a second (TPD4 p62)."},
        {"q": "Best distraction?", "a": "Audio-visual (TPD4 p62)."}
    ],
    "intro_ch04_child_likes_parents": [
        {"q": "Example of an 'I' message?", "a": "I like children who listen to me carefully (TPD4 p58)."},
        {"q": "Language competence, Pinkham?", "a": "None before 2 years; all normal children after 4 (TPD4 p60)."},
        {"q": "Parent's answer about pain?", "a": "Say you do not know (TPD4 p60)."}
    ],
    "intro_ch04_equipment_considerations": [
        {"q": "Door knob height?", "a": "About 5 ft (TPD4 p62)."},
        {"q": "Child's position in the chair?", "a": "Supine, parallel to the floor, feet slightly elevated (TOP p39)."},
        {"q": "Four handed dentistry?", "a": "Assistant's hands constantly employed in treatment (TOP p40)."}
    ],
    "intro_ch03_dental_home_concept": [
        {"q": "Dental home begins by?", "a": "No later than 12 months of age (TPD4 p53)."},
        {"q": "Medical home: body and year?", "a": "American Academy of Pediatrics, 1992 (TPD4 p53)."},
        {"q": "Seven characteristics?", "a": "Accessible, family centered, continuous, comprehensive, coordinated, compassionate, culturally competent (TPD4 p54)."}
    ],
    "intro_ch03_dental_home_advantages": [
        {"q": "Basis of recall in a dental home?", "a": "Individual risk (TPD4 p55)."},
        {"q": "Preventive step that is tracked?", "a": "Sealants on permanent first molars (TPD4 p55)."},
        {"q": "Dentist sees the child more than the physician from?", "a": "2 or 3 years of age (TPD4 p55)."}
    ],
    "intro_ch02_timing_preappointment": [
        {"q": "AAPD 1986 on the first visit?", "a": "Within 6 months of eruption of the first primary tooth (TPD4 p47)."},
        {"q": "Two preappointment methods?", "a": "Mailing and modeling (TPD4 p48, p52)."},
        {"q": "Best live model?", "a": "Older sibling of the same sex (TPD4 p49)."}
    ],
    "intro_ch02_procedures_infant_examination": [
        {"q": "Forbidden on the first visit?", "a": "Invasive, stressful, painful or traumatic procedures (TPD4 p49)."},
        {"q": "Head position in knee to knee examination?", "a": "Cradled on the dentist's lap (TPD4 p50)."},
        {"q": "Recall for infants?", "a": "Individualized, not a fixed 6 months (TPD4 p51)."}
    ],
    "intro_ch01_definitions_aims": [
        {"q": "AAPD 1999 key phrase?", "a": "Age-defined specialty; primary and comprehensive, preventive and therapeutic care (TPD4 p40)."},
        {"q": "Four functions of primary teeth?", "a": "Chewing, speech, space, smile (TPD4 p40)."},
        {"q": "Earliest attempt at prevention?", "a": "At the expectant mother (TPD4 p40)."}
    ],
    "intro_ch01_pedodontic_triangle": [
        {"q": "Pedodontic triangle by?", "a": "Wright 1975; modified by McDonald et al. 2004 (TPD4 p40)."},
        {"q": "Isosceles triangle?", "a": "Authoritative or over indulgent parent (TPD4 p41)."},
        {"q": "Square model by?", "a": "Padmanabhan et al.; adds the pediatrician (TPD4 p42)."}
    ],
    "intro_ch01_history": [
        {"q": "Father of Pedodontics?", "a": "Robert Bunon, 1764 (TPD4 p44)."},
        {"q": "Pedodontics in India began?", "a": "Government Dental College, Amritsar, 1950 (TPD4 p44)."},
        {"q": "AAP renamed AAPD?", "a": "1984 (TPD4 p44)."}
    ],
    "intro_ch01_isppd_scope": [
        {"q": "Basis of the ISPPD emblem?", "a": "Keyes' triad, 1960 (TPD4 p42)."},
        {"q": "First president of ISPPD?", "a": "ML Gauba (TOP p11)."},
        {"q": "Belief of ISPPD?", "a": "Every child in India has a fundamental right to total dental health (TPD4 p43)."}
    ],
    "special_ch72_introduction_planning": [
        {"q": "First choice for esthetic needs?", "a": "Resin bonding and laminate veneers (TPD p870)."},
        {"q": "Earliest age for fixed treatment?", "a": "Often 12 to 14 years (TPD p870)."},
        {"q": "Child's denture mucosa?", "a": "Thicker and well circulated (TOP p604)."}
    ],
    "special_ch72_crowns_post_core": [
        {"q": "Shoulder depth, all-ceramic?", "a": "0.8 mm (TPD p871)."},
        {"q": "Apical seal left for a post?", "a": "3 to 6 mm (TPD p873)."},
        {"q": "Functional cusp reduction?", "a": "1.5 mm (TPD p872)."}
    ],
    "special_ch72_fixed_partial_denture": [
        {"q": "Rochette, 1973?", "a": "Resin bonded retainers (TPD p875)."},
        {"q": "Three parts of an FPD?", "a": "Retainer, connector, pontic (TPD p875)."},
        {"q": "Commonest failure of resin bonded?", "a": "Debonding (TPD p875)."}
    ],
    "special_ch72_removable_partial_denture": [
        {"q": "Brauer Class 7?", "a": "One or more anterior teeth (TOP p609)."},
        {"q": "Bone needed over the successor?", "a": "More than 1 mm (TOP p609)."},
        {"q": "Main function of clasps?", "a": "Retention (TOP p609)."}
    ],
    "special_ch72_complete_denture_child": [
        {"q": "Tiny upper tray?", "a": "Dental mirror head (TOP p606)."},
        {"q": "Which arch first?", "a": "Lower (TOP p606; TPD p878)."},
        {"q": "First recall?", "a": "24 hours (TOP p608)."}
    ],
    "special_ch72_ectodermal_dysplasia": [
        {"q": "Triad?", "a": "Hypotrichosis, hypodontia or anodontia, hypohidrosis (TPD p877)."},
        {"q": "Hidrotic type?", "a": "Clouston, 1929 (TPD p877)."},
        {"q": "Reline and replace?", "a": "2 to 4 years; 4 to 6 years (TPD p878)."}
    ],
    "special_ch72_overdentures_immediate": [
        {"q": "Age for a primary overdenture?", "a": "3 years (TOP p610)."},
        {"q": "Main complication?", "a": "Decay of abutments (TPD p879)."},
        {"q": "Three types?", "a": "Immediate, transitional, remote (TOP p616)."}
    ],
    "special_ch72_obturators_infant_appliance": [
        {"q": "Obturare?", "a": "To stop up (TPD p879)."},
        {"q": "Soft palate defect?", "a": "Speech bulb obturator (TOP p617)."},
        {"q": "Long-term orotracheal tube?", "a": "Palatal groove, acquired cleft palate (TOP p618)."}
    ],
    "special_ch72_maxillofacial_prosthesis": [
        {"q": "Skull plate?", "a": "Implant craniofacial prosthesis (TPD p880)."},
        {"q": "Partly removed tongue?", "a": "Palatal augmentation prosthesis (TPD p881)."},
        {"q": "Number of objectives?", "a": "Five (TPD p880)."}
    ],
    "special_ch71_definitions_history_development": [
        {"q": "When do the shelves become horizontal?", "a": "8th week (TPD p852)."},
        {"q": "When is fusion complete?", "a": "12th week (TPD p852; TOP p581)."},
        {"q": "Define submucous cleft.", "a": "Cleft of the muscle layer of the soft palate with intact mucosa (TPD p850)."}
    ],
    "special_ch71_pathogenesis_incidence_etiology": [
        {"q": "Dursy-His?", "a": "Median nasal and maxillary processes fail to fuse (TPD p851)."},
        {"q": "Sex and cleft palate alone?", "a": "Female (TOP p582)."},
        {"q": "Lip pits?", "a": "Van der Woude syndrome (TPD p857)."}
    ],
    "special_ch71_classification": [
        {"q": "Veau III?", "a": "Complete unilateral cleft of palate, alveolus and lip (TPD p854)."},
        {"q": "Millard's addition to the Y?", "a": "Nasal floor (TPD p855)."},
        {"q": "Tessier's landmark?", "a": "Orbit (TPD p855)."}
    ],
    "special_ch71_clinical_features_growth": [
        {"q": "Tooth usually missing?", "a": "Lateral incisor beside the cleft (TPD p857)."},
        {"q": "Onset of otitis media?", "a": "1st month of life (TPD p857)."},
        {"q": "Midface in an unrepaired cleft?", "a": "Functionally normal growth (TOP p587)."}
    ],
    "special_ch71_team_parents_counseling": [
        {"q": "Who proposed the team?", "a": "Copper (TPD p858)."},
        {"q": "Ten parental attitudes?", "a": "Weachter, 1959 (TPD p858)."},
        {"q": "Recurrence with one affected child?", "a": "2 to 5 percent (TPD p867)."}
    ],
    "special_ch71_neonate_feeding": [
        {"q": "Feeder with a one-way valve and large nipple?", "a": "Haberman (TPD p860)."},
        {"q": "Feeding time?", "a": "No more than 30 minutes (TPD p861)."},
        {"q": "Head position in TOP?", "a": "Raised about 45 degrees (TOP p590)."}
    ],
    "special_ch71_treatment_stages_surgery": [
        {"q": "Rule of ten?", "a": "10 weeks, 10 pounds, 10 gm% hemoglobin (TPD p861)."},
        {"q": "Schweckendiek?", "a": "Soft palate first, hard palate at 4 years or 4-5 years (TPD p863; TOP p593)."},
        {"q": "Alveolar graft timing?", "a": "Just before the canine erupts (TOP p596)."}
    ],
    "special_ch71_age_branch_intervention": [
        {"q": "Palate repair in the TOP protocol?", "a": "12 months (TOP p588)."},
        {"q": "Bone graft in TOP?", "a": "9 years (TOP p590)."},
        {"q": "Speech check after palate repair?", "a": "Three months later (TPD p866)."}
    ],
    "special_ch70_definition_classification": [
        {"q": "Handicap versus disability?", "a": "Disability: departure from the norm in performance. Handicap: its social and environmental consequence (TPD p827)."},
        {"q": "Agerholm, 1975?", "a": "Intrinsic handicap cannot be separated from the person; extrinsic can (TPD p830)."},
        {"q": "Nowak, 1976: number of groups?", "a": "Nine (TOP p543)."}
    ],
    "special_ch70_barriers_accessibility_prevention": [
        {"q": "Slope: walkway and interior ramp?", "a": "1:12 and 1:20 (TPD p829)."},
        {"q": "Three wheelchair transfers?", "a": "Self, partially assisted, fully assisted (TPD p830)."},
        {"q": "Brushing method advised?", "a": "Horizontal scrub (TOP p544)."}
    ],
    "special_ch70_mental_retardation_down_learning": [
        {"q": "IQ formula?", "a": "Mental age / chronological age x 100 (TPD p832)."},
        {"q": "Causes of Down's syndrome in percent?", "a": "Trisomy 21 95, translocation 3, mosaicism 2 (TOP p546)."},
        {"q": "Caries and periodontal disease in Down's?", "a": "Low caries, severe early periodontal disease (TOP p547)."}
    ],
    "special_ch70_cerebral_palsy": [
        {"q": "Lesion: spastic, athetoid, ataxic?", "a": "Cortex, basal ganglion, cerebellum (TPD p834-835)."},
        {"q": "Occlusion: spastic and athetoid?", "a": "Class II division 2; Class II division 1 (TPD p834-835)."},
        {"q": "Three persistent reflexes?", "a": "Asymmetric tonic neck, tonic labyrinthine, startle (TPD p835)."}
    ],
    "special_ch70_epilepsy": [
        {"q": "Length of the tonic phase?", "a": "10 to 30 seconds (TOP p551)."},
        {"q": "Sedative of choice?", "a": "Diazepam, an anticonvulsant (TOP p552)."},
        {"q": "Drugs to avoid?", "a": "Phenothiazines and IV local anesthetics (TOP p552)."}
    ],
    "special_ch70_childhood_autism": [
        {"q": "Discarded theory?", "a": "Refrigerator mother (TPD p837)."},
        {"q": "Flags at 12, 16 and 24 months?", "a": "No babble or gesture; no single word; no 2-word phrase (TPD p838)."},
        {"q": "Key to behavior modification?", "a": "Positive reinforcement (TPD p839)."}
    ],
    "special_ch70_visual_hearing_impairment": [
        {"q": "Definition of blindness in numbers?", "a": "20/200 in the better eye, or a field of 20 degrees (TPD p839)."},
        {"q": "Conductive or sensorineural: cochlea?", "a": "Sensorineural (TPD p841)."},
        {"q": "Before using the handpiece on a deaf child?", "a": "Adjust the hearing aid (TPD p842)."}
    ],
    "special_ch70_heart_disease_prophylaxis": [
        {"q": "Child dose of amoxicillin?", "a": "50 mg/kg, once, 30 to 60 minutes before (TPD p843)."},
        {"q": "Which LA injection needs cover?", "a": "Intraligamentary (TPD p843)."},
        {"q": "Space maintainer to avoid?", "a": "Distal shoe (TOP p555)."}
    ],
    "special_ch70_diabetes_mellitus": [
        {"q": "Skin and pulse in hypoglycemia?", "a": "Sweaty; strong and bounding (TOP p559)."},
        {"q": "Best appointment?", "a": "Early morning after a normal breakfast (TPD p844)."},
        {"q": "In doubt between the comas?", "a": "Treat as hypoglycemia (TOP p559)."}
    ],
    "special_ch70_respiratory_renal": [
        {"q": "Dialysis and dental visit?", "a": "1 day after dialysis (TOP p573)."},
        {"q": "Sedation of choice in asthma?", "a": "Nitrous oxide-oxygen (TOP p560)."},
        {"q": "Lamina dura in renal failure?", "a": "Partly or totally lost (TOP p572)."}
    ],
    "special_ch70_leukemia_anemias": [
        {"q": "Platelets for routine care?", "a": "At least 50,000/mm3 (TPD p845)."},
        {"q": "Numb chin syndrome?", "a": "Mental neuropathy in leukemia (TPD p845)."},
        {"q": "Skull in thalassemia?", "a": "Hair-on-end (TOP p566)."}
    ],
    "special_ch70_hemophilia_bleeding_disorders": [
        {"q": "Factors in A, B, C?", "a": "VIII, IX, XI (TPD p845; TOP p567)."},
        {"q": "Factor level for a block?", "a": "At least 40 percent (TPD p846)."},
        {"q": "Bleeding time: hemophilia and Von Willebrand's?", "a": "Normal; prolonged (TOP p567-568)."}
    ],
    "special_ch70_hiv_aids": [
        {"q": "Virus protein and receptor?", "a": "GP120 and CD4 (TOP p574)."},
        {"q": "Linear gingival erythema?", "a": "Red band 2 to 3 mm, no response to plaque removal (TOP p577)."},
        {"q": "Autoclave for HIV?", "a": "121 C, 15 minutes (TPD p846)."}
    ],
    "hosp_ch69_principles_pediatric_pharmacology": [
        {"q": "Drugs favored by low gut acidity?", "a": "Weakly acidic, e.g. penicillin (TPD p820)."},
        {"q": "Drugs avoided in porphyria?", "a": "Barbiturates (TPD p821)."},
        {"q": "Least oxygen in anesthesia?", "a": "20 percent (TPD p821)."}
    ],
    "hosp_ch69_drug_dosage_formulas": [
        {"q": "Young's rule?", "a": "Age / (age + 12) (TPD p821)."},
        {"q": "Fried's rule?", "a": "Months / 150 (TPD p822)."},
        {"q": "BSA rule?", "a": "Child's BSA / 1.7 (TPD p822)."}
    ],
    "hosp_ch69_analgesics": [
        {"q": "Paracetamol for a child?", "a": "10-15 mg/kg/dose (TPD p823)."},
        {"q": "Analgesics by the clock for?", "a": "36 to 48 hours (TPD p822)."},
        {"q": "Aspirin is contraindicated below?", "a": "12 years (TOP p534)."}
    ],
    "hosp_ch69_antibiotic_therapy_prophylaxis": [
        {"q": "Facial swelling: how many days?", "a": "Seven (TPD p824)."},
        {"q": "First oral streptococcus?", "a": "S. salivarius (TOP p535)."},
        {"q": "Avulsion: alternative to tetracycline?", "a": "Penicillin V (TPD p824)."}
    ],
    "hosp_ch69_common_antibiotics": [
        {"q": "Amoxicillin for a child?", "a": "20-40 mg/kg/day, 8 hourly (TPD p823)."},
        {"q": "Tetracycline from what age?", "a": "8 years (TPD p823)."},
        {"q": "Erythromycin binds to?", "a": "50S ribosome (TOP p539)."}
    ],
    "hosp_ch68_definition_indications_premedication": [
        {"q": "Ether, 1846?", "a": "Morton (TPD p811)."},
        {"q": "Cardinal features?", "a": "No pain, sleep, immobility, no reflexes (TPD p811)."},
        {"q": "Atropine is for?", "a": "Less secretion (TPD p812)."}
    ],
    "hosp_ch68_procedure_monitoring_discharge": [
        {"q": "Minimum team?", "a": "Three (TPD p814)."},
        {"q": "Monitor in an intubated patient?", "a": "End-tidal CO2 (TPD p815)."},
        {"q": "Water after GA?", "a": "Usually after 5 hours (TPD p815)."}
    ],
    "hosp_ch68_stages_complications": [
        {"q": "Guedel's year?", "a": "1920 (TPD p815)."},
        {"q": "Plane 1 sign?", "a": "Roving eyeballs (TPD p816)."},
        {"q": "Stage 4?", "a": "Medullary paralysis (TPD p816)."}
    ],
    "hosp_ch68_anesthetic_drugs": [
        {"q": "Propofol dose?", "a": "2 mg/kg, then 9 mg/kg/hr (TPD p818)."},
        {"q": "Why is thiopentone short?", "a": "Redistribution (TPD p817)."},
        {"q": "MAC of N2O?", "a": "105 percent (TPD p816)."}
    ],
    "hosp_ch67_cpr_principles_adult": [
        {"q": "C-A-B?", "a": "Compressions, Airway, Breathing (TPD p806)."},
        {"q": "Adult depth?", "a": "At least 2 inches (TPD p807)."},
        {"q": "Change compressors?", "a": "Every 2 minutes (TPD p807)."}
    ],
    "hosp_ch67_cpr_children_infants": [
        {"q": "Two-rescuer child ratio?", "a": "15:2 (TPD p808)."},
        {"q": "Infant depth?", "a": "About 1½ inches (TPD p809)."},
        {"q": "Alone with a child: phone?", "a": "After 2 minutes of CPR (TPD p808)."}
    ],
    "hosp_ch66_principles_quick_reference": [
        {"q": "Best emergency therapy?", "a": "Prevention (TPD p804)."},
        {"q": "Weights behind child doses?", "a": "30 and 60 pounds (TPD p802)."},
        {"q": "Child epinephrine 1:1000?", "a": "0.125 to 0.25 cc (TPD p804)."}
    ],
    "hosp_ch66_syncope_shock_pressure": [
        {"q": "Atropine dose?", "a": "0.6 mg in 5 mL, slowly IV (TPD p803)."},
        {"q": "Tilt in shock?", "a": "15 degree Trendelenburg (TPD p796)."},
        {"q": "Delay after syncope?", "a": "24 hours (TPD p803)."}
    ],
    "hosp_ch66_allergy_anaphylaxis": [
        {"q": "Most life threatening type?", "a": "Type 1, IgE (TPD p796)."},
        {"q": "Drug of choice?", "a": "Epinephrine (TPD p797)."},
        {"q": "Why not steroids first?", "a": "Too slow (TPD p797)."}
    ],
    "hosp_ch66_respiratory_emergencies": [
        {"q": "Choking infant?", "a": "Back slaps and chest thrusts (TPD p798)."},
        {"q": "Albuterol?", "a": "2 puffs every 2 minutes (TPD p798)."},
        {"q": "Paper bag rate?", "a": "6 to 10 breaths a minute (TPD p798)."}
    ],
    "hosp_ch66_cardiac_stroke": [
        {"q": "Nitroglycerin?", "a": "0.5 mg SL every 5 minutes (TPD p800)."},
        {"q": "Aspirin?", "a": "Chew 162 to 325 mg (TPD p800)."},
        {"q": "Surgery after infarction?", "a": "Not for 6 months (TPD p799)."}
    ],
    "hosp_ch66_diabetic_adrenal_epilepsy": [
        {"q": "Oral glucose?", "a": "20 gm (TPD p800)."},
        {"q": "Hydrocortisone in adrenal crisis?", "a": "100 mg IV, every 6 hours (TPD p801)."},
        {"q": "Child diazepam?", "a": "0.2 to 0.5 mg/kg (TPD p802)."}
    ],
    "hosp_ch66_drug_toxicity_hypochlorite": [
        {"q": "Lidocaine maximum?", "a": "4.4 mg/kg plain, 7.0 with epinephrine (TPD p802)."},
        {"q": "Delayed toxicity?", "a": "Impaired biotransformation (TPD p801)."},
        {"q": "Hypochlorite accident cause?", "a": "Needle locked in the canal (TPD p801)."}
    ],
    "surg_ch64_principles_flaps_sutures": [
        {"q": "Releasing incision angle?", "a": "About 100 degrees (TOP p483)."},
        {"q": "Biopsy fluid?", "a": "10 percent formal saline (TOP p484)."},
        {"q": "Polyglycolic acid absorbed in?", "a": "90 days (TOP p484)."}
    ],
    "surg_ch64_mucocele_ranula": [
        {"q": "Epstein's pearls site?", "a": "Median palatal raphe (TPD p770)."},
        {"q": "Mucocele site?", "a": "Lower lip, lateral to the midline (TPD p771)."},
        {"q": "Best operation for ranula?", "a": "Marsupialization (TOP p485)."}
    ],
    "surg_ch64_frenectomy_ankyloglossia": [
        {"q": "Frenectomy?", "a": "Complete excision of the frenum (TPD p773)."},
        {"q": "Test for an abnormal frenum?", "a": "Blanching on lip stretching (TPD p774)."},
        {"q": "Tongue shape in tongue-tie?", "a": "Heart-shaped on protrusion (TPD p775)."}
    ],
    "surg_ch64_cysts_supernumerary": [
        {"q": "Cyst without epithelium?", "a": "Traumatic bone cyst (TOP p488)."},
        {"q": "SLOB?", "a": "Same lingual, opposite buccal (TOP p490)."},
        {"q": "Odontoma types?", "a": "Compound and complex (TOP p490)."}
    ],
    "surg_ch64_osteomyelitis": [
        {"q": "Infantile organism?", "a": "Staphylococcus aureus (TOP p493)."},
        {"q": "Radiograph silent for?", "a": "The first ten days (TOP p494)."},
        {"q": "Contraindicated in the acute stage?", "a": "Curettage (TOP p494)."}
    ],
    "surg_ch64_apicoectomy": [
        {"q": "Root removed?", "a": "Less than one-third (TPD p777)."},
        {"q": "Retrofilling in TOP?", "a": "Zinc free amalgam (TOP p496)."},
        {"q": "Pressure after closure?", "a": "10 minutes (TOP p496)."}
    ],
    "surg_ch62_indications_contraindications": [
        {"q": "Absolute contraindications?", "a": "Haemangioma and arteriovenous fistula (TOP p479)."},
        {"q": "Wait after irradiation?", "a": "At least 1 year (TPD p728)."},
        {"q": "Extract at once in which acute infection?", "a": "Dentoalveolar abscess with cellulitis (TOP p478)."}
    ],
    "surg_ch62_principles_techniques": [
        {"q": "Three principles?", "a": "Socket expansion, lever and fulcrum, wedge (TPD p728-729)."},
        {"q": "Operator for the lower right quadrant?", "a": "Behind the patient (TPD p729)."},
        {"q": "Moon's probe?", "a": "Detaches the cervical gingiva (TPD p730)."}
    ],
    "surg_ch62_primary_teeth": [
        {"q": "Most critical step?", "a": "Giving local anesthesia (TPD p733)."},
        {"q": "Curette a granuloma?", "a": "No; radiograph at 6 to 8 months (TOP p481)."},
        {"q": "Root tip near the bud?", "a": "Leave it (TPD p734)."}
    ],
    "surg_ch62_complications_postop": [
        {"q": "Gauze time?", "a": "Half an hour (TPD p734; TOP p481)."},
        {"q": "Best socket pack?", "a": "Gel foam in thrombin; no removal needed (TOP p482)."},
        {"q": "No rinsing for?", "a": "24 hours (TOP p482)."}
    ],
    "surg_ch61_basics_mechanism": [
        {"q": "Reducing agent?", "a": "Sodium metabisulfite, 0.05 to 0.1 percent (TPD p710)."},
        {"q": "Most accepted theory?", "a": "Specific receptor, Strichartz 1987 (TOP p470)."},
        {"q": "Amides are broken down in?", "a": "The liver (TOP p471)."}
    ],
    "surg_ch61_agents_doses": [
        {"q": "Lidocaine with vasoconstrictor?", "a": "7 mg/kg (TPD p713); 4 mg/kg (TOP p477)."},
        {"q": "Articaine in a child?", "a": "5 mg/kg (TPD p716)."},
        {"q": "Antidote for methemoglobinemia?", "a": "Methylene blue 1 to 2 mg/kg IV (TPD p715)."}
    ],
    "surg_ch61_infiltration_maxillary": [
        {"q": "Infiltration needle?", "a": "1 inch, 25 gauge (TOP p471)."},
        {"q": "Root missed by the PSA block?", "a": "Mesiobuccal root of the first molar (TPD p719)."},
        {"q": "Greater palatine foramen?", "a": "1 cm from the gingival margin, between second and third molars (TPD p720)."}
    ],
    "surg_ch61_mandibular_blocks": [
        {"q": "Foramen below 5 years?", "a": "0.5 cm below the occlusal plane (TOP p474)."},
        {"q": "Vazirani-Akinosi depth?", "a": "25 mm (TPD p723)."},
        {"q": "Mental block depth?", "a": "5 to 6 mm (TPD p723)."}
    ],
    "surg_ch61_topical_recent_trends": [
        {"q": "Wand flow rates?", "a": "0.5 and 1.8 mL/min (TPD p724)."},
        {"q": "EMLA contents?", "a": "Lidocaine and prilocaine 1:1 (TPD p724)."},
        {"q": "Spray onset?", "a": "About 1 minute (TOP p475)."}
    ],
    "surg_ch61_complications": [
        {"q": "First sign of toxicity?", "a": "Light headedness, numb tongue (TOP p477)."},
        {"q": "Facial paralysis cause?", "a": "Solution in the parotid (TOP p476)."},
        {"q": "Why is syncope rare in children?", "a": "They move and cry (TOP p476)."}
    ],
    "surg_ch60_ppe_hand_hygiene": [
        {"q": "First protective item worn?", "a": "Gown (TPD p697)."},
        {"q": "Strike through?", "a": "Liquid passing through the mask (TPD p697)."},
        {"q": "Handwash rub time?", "a": "30 to 60 seconds (TPD p699)."}
    ],
    "surg_ch60_sterilization_disinfection": [
        {"q": "Autoclave standard cycle?", "a": "121 C, 15 psi, 15 to 20 minutes (TPD p703)."},
        {"q": "Chemiclave?", "a": "131 C, 20 psi, 30 minutes (TPD p703)."},
        {"q": "Most accepted indicator?", "a": "Biological spore test (TPD p704)."}
    ],
    "surg_ch60_biowaste_osha": [
        {"q": "Extracted teeth: which bag?", "a": "Yellow (TPD p706)."},
        {"q": "Sharps box limit?", "a": "Three fourths full (TPD p706)."},
        {"q": "Water line limit?", "a": "Less than 500 CFU/mL (TPD p705)."}
    ],
    "growth_ch13_factors": [
        {"q": "Group II hormone?", "a": "Parathormone (TPD p122)."},
        {"q": "Exercise and height?", "a": "No relation with linear growth (TPD p123)."},
        {"q": "Birth size from the fetal genome?", "a": "18 percent (TPD p121)."}
    ],
    "growth_ch13_pattern_scammon": [
        {"q": "Which curve reaches almost 200 percent?", "a": "Lymphoid (TPD p125)."},
        {"q": "Neural adult size by?", "a": "6 to 7 years (TPD p124)."},
        {"q": "Legs grow how many times?", "a": "5 (TOP p73)."}
    ],
    "growth_ch13_spurts_trends": [
        {"q": "Adolescent spurt, girls and boys?", "a": "11 to 13 and 14 to 16 years (TPD p125)."},
        {"q": "Poor growth trend?", "a": "Type B (TPD p126)."},
        {"q": "Normal ANB?", "a": "2 degrees (TPD p126)."}
    ],
    "growth_ch13_methods": [
        {"q": "Vital staining, who and when?", "a": "Belchier, 1736 (TOP p83)."},
        {"q": "Design that masks the spurt?", "a": "Cross-sectional (TOP p82)."},
        {"q": "Isotope for rapid bone growth?", "a": "99mTc (TOP p84)."}
    ],
    "growth_ch13_assessment_ages": [
        {"q": "Late maturing build?", "a": "Ectomorph (TPD p127)."},
        {"q": "Stages of sexual age?", "a": "Five (TPD p128)."},
        {"q": "Ultimate goal of assessment?", "a": "Facial age (TPD p128)."}
    ],
    "growth_ch13_skeletal_age": [
        {"q": "Ulnar sesamoid means?", "a": "Spurt begins (TPD p131)."},
        {"q": "Capping means?", "a": "Peak of the spurt (TPD p131)."},
        {"q": "Grave and Brown stages?", "a": "Nine (TPD p130)."}
    ],
    "growth_ch13_dental_age": [
        {"q": "Nolla stage 6?", "a": "Crown completed (TPD p132)."},
        {"q": "Demirjian stage D?", "a": "Crown complete to the CEJ (TPD p133)."},
        {"q": "Demirjian stage H?", "a": "Apex closed (TPD p133)."}
    ],
    "growth_ch13_forecasting": [
        {"q": "Pioneer of forecasting?", "a": "Ricketts (TPD p133)."},
        {"q": "Cranial base grows?", "a": "2 mm a year (TPD p135)."},
        {"q": "VTO designed by?", "a": "Bench (TPD p136)."}
    ],
    "growth_ch12_prenatal_periods": [
        {"q": "Period of embryo?", "a": "End of week 1 to week 8 (TPD p111)."},
        {"q": "Dental lamina forms?", "a": "24 to 25 days (TOP p50)."},
        {"q": "Safe trimester?", "a": "Second (TOP p49)."}
    ],
    "growth_ch12_face_palate": [
        {"q": "Lateral upper lip?", "a": "Maxillary process (TPD p115)."},
        {"q": "Shelves meet by?", "a": "8.5 weeks (TPD p117)."},
        {"q": "Posterior third of tongue?", "a": "Cranial hypobranchial eminence (TPD p117)."}
    ],
    "growth_ch12_maxilla": [
        {"q": "Primary displacement?", "a": "From tuberosity growth (TPD p118)."},
        {"q": "Width of maxilla?", "a": "Median suture (TOP p78)."},
        {"q": "Nasal side of palate?", "a": "Resorbs (TOP p79)."}
    ],
    "growth_ch12_mandible": [
        {"q": "Ossification begins?", "a": "7th week (TPD p116)."},
        {"q": "Angle, newborn and adult?", "a": "135 and 100 degrees (TOP p80)."},
        {"q": "Foramen in the adult?", "a": "7 mm above the occlusal plane (TOP p60)."}
    ],
    "growth_ch12_neonatal_skull": [
        {"q": "Anterior fontanelle closes?", "a": "18 to 24 months (TOP p57)."},
        {"q": "Neonatal bones?", "a": "270 (TOP p54)."},
        {"q": "Spheno-occipital closes?", "a": "17 to 20 years (TOP p57)."}
    ],
    "growth_ch12_newborn_features": [
        {"q": "Infantile swallow ends?", "a": "When primary molars erupt (TOP p65)."},
        {"q": "Gag reflex begins?", "a": "18 1/2 weeks in utero (TOP p65)."},
        {"q": "Conditioned oral reflex?", "a": "Mastication (TOP p65)."}
    ],
    "growth_ch11_definitions_principles": [
        {"q": "Todd: growth?", "a": "Increase in size (TPD p104)."},
        {"q": "Todd: development?", "a": "Increase in complexity (TPD p104)."},
        {"q": "Deposition in Enlow's V?", "a": "Inner side and wide ends (TPD p108)."}
    ],
    "growth_ch11_genetic_scott_sicher": [
        {"q": "Nasal septum theory?", "a": "Scott, 1953 (TPD p105)."},
        {"q": "Cartilage that fails in culture?", "a": "Condylar (TPD p105)."},
        {"q": "Suture in an abdominal pouch?", "a": "Does not grow (TPD p106)."}
    ],
    "growth_ch11_functional_matrix": [
        {"q": "Periosteal matrix gives?", "a": "Transformation (TPD p106)."},
        {"q": "Capsular matrix gives?", "a": "Translation (TPD p106)."},
        {"q": "Neurocranial capsule lies between?", "a": "Skin and dura mater (TPD p106)."}
    ],
    "growth_ch11_limborgh_cybernetics": [
        {"q": "Hormones are which factor?", "a": "General epigenetic (TPD p107)."},
        {"q": "Gain?", "a": "Output divided by input (TPD p108)."},
        {"q": "Theory behind functional appliances?", "a": "Petrovic's cybernetics (TOP p78)."}
    ],
    "growth_ch10_motor_milestones": [
        {"q": "Neck holding?", "a": "3 months (TPD p87)."},
        {"q": "Pincer grasp?", "a": "9 months (TPD p89)."},
        {"q": "Walks without support?", "a": "13 months (TPD p87)."},
        {"q": "Order of development?", "a": "Cephalic to caudal, proximal to distal (TPD p87)."}
    ],
    "growth_ch10_language_social": [
        {"q": "First measurable social milestone?", "a": "The smile (TPD p92)."},
        {"q": "Emotions present at birth?", "a": "Anger, joy, fear (TPD p93)."},
        {"q": "Ten words with meaning?", "a": "18 months (TPD p92)."}
    ],
    "growth_ch10_reflexes_red_flags": [
        {"q": "Sucking reflex onset?", "a": "28 weeks of gestation (TPD p95)."},
        {"q": "Reflex that appears after birth?", "a": "Landau, 3 months (TPD p95)."},
        {"q": "Motor red flag at 9 months?", "a": "Inability to sit (TPD p93)."}
    ],
    "growth_ch10_age_chart": [
        {"q": "Shape copied at 4 years?", "a": "Square (TPD p101)."},
        {"q": "Speech clear at 3 years?", "a": "75 percent (TPD p100)."},
        {"q": "Premature birth weight?", "a": "2500 g or less (TOP p67)."}
    ],
    "growth_ch10_puberty_prediction": [
        {"q": "Girls' peak height velocity?", "a": "10 to 12 years (TOP p71)."},
        {"q": "Adult weight, boys?", "a": "5 x weight at 2 years (TOP p73)."},
        {"q": "Best index of nutrition?", "a": "Body weight (TOP p73)."}
    ],
    "dent_ch17_anterior_morphology": [
        {"q": "Primary tooth wider than tall?", "a": "Maxillary central incisor (TPD p175)."},
        {"q": "Upper canine, longer edge?", "a": "Mesioincisal (TPD p176)."},
        {"q": "Lower canine, longer edge?", "a": "Distoincisal (TPD p177)."}
    ],
    "dent_ch17_molar_morphology": [
        {"q": "Outline of the upper first molar?", "a": "Triangular (TPD p177)."},
        {"q": "Key feature of the lower first molar?", "a": "Heavy transverse ridge (TPD p178)."},
        {"q": "Lower second molar resembles?", "a": "Mandibular first permanent molar (TPD p179)."}
    ],
    "dent_ch17_number_size": [
        {"q": "Syndrome of hypodontia?", "a": "Hereditary ectodermal dysplasia (TOP p104)."},
        {"q": "Types of supernumerary teeth?", "a": "Mesiodens, supplemental, paramolar, distomolar (TOP p104)."},
        {"q": "Common single microdont?", "a": "Maxillary lateral incisor (TOP p106)."}
    ],
    "dent_ch17_shape": [
        {"q": "Concrescence, joined by?", "a": "Cementum (TOP p107)."},
        {"q": "Gemination, how many canals?", "a": "One (TOP p106)."},
        {"q": "Taurodontism, cause?", "a": "Error of Hertwig's root sheath (TOP p109)."}
    ],
    "dent_ch17_structure": [
        {"q": "Hypocalcified enamel at eruption?", "a": "Orange-yellow (TOP p110)."},
        {"q": "Pulp in dentinogenesis imperfecta?", "a": "Obliterated (TOP p111)."},
        {"q": "Ghost teeth?", "a": "Regional odontodysplasia (TOP p112)."}
    ],
    "dent_ch16_gum_pads": [
        {"q": "Segments in a gum pad?", "a": "Ten (TPD p160)."},
        {"q": "Lateral sulcus?", "a": "Between canine and first molar segments (TPD p160)."},
        {"q": "Where do the pads touch?", "a": "Molar region (TPD p161)."}
    ],
    "dent_ch16_primary_dentition": [
        {"q": "Upper primate space?", "a": "Mesial to the canine (TPD p161)."},
        {"q": "Lower primate space?", "a": "Distal to the canine (TPD p161)."},
        {"q": "Average physiologic space?", "a": "4 mm upper, 3 mm lower (TPD p162)."}
    ],
    "dent_ch16_terminal_planes": [
        {"q": "Commonest terminal plane?", "a": "Flush, 74 percent (TPD p162)."},
        {"q": "Late mesial shift uses?", "a": "Leeway space (TPD p166)."},
        {"q": "Distal step leads to?", "a": "Class II (TPD p166)."}
    ],
    "dent_ch16_mixed_dentition": [
        {"q": "Incisor liability?", "a": "7 mm upper, 5 mm lower (TPD p166)."},
        {"q": "Leeway space?", "a": "1.8 mm upper, 3.4 mm lower (TPD p167)."},
        {"q": "E-space?", "a": "E wider than the second premolar (TPD p167)."}
    ],
    "dent_ch16_self_correcting": [
        {"q": "Ugly duckling stage, who?", "a": "Broadbent, 1937 (TPD p168)."},
        {"q": "What closes the gap?", "a": "Canine eruption (TPD p168)."},
        {"q": "Predentate anomalies?", "a": "Retrognathic mandible, open bite, infantile swallow (TPD p172)."}
    ],
    "dent_ch16_permanent_andrews": [
        {"q": "Andrews' sample?", "a": "120 patients (TPD p169)."},
        {"q": "Curve of Spee limit?", "a": "1.5 mm (TPD p171)."},
        {"q": "Upper incisor inclination?", "a": "Positive (TPD p170)."}
    ],
    "dent_ch15_teething_signs": [
        {"q": "First treatise on teething?", "a": "Hippocrates (TPD p159)."},
        {"q": "Who began gum lancing?", "a": "Ambroise Pare, 1575 (TPD p151)."},
        {"q": "Carpenter: posterior teeth?", "a": "78 percent had symptoms (TPD p152)."}
    ],
    "dent_ch15_teething_management": [
        {"q": "Systemic drug of choice?", "a": "Sugar-free paracetamol elixir (TPD p153)."},
        {"q": "Dose at 3 to 12 months?", "a": "60 to 120 mg (TPD p154)."},
        {"q": "Risk of alcohol on gums?", "a": "Hypoglycemia (TPD p154)."}
    ],
    "dent_ch15_eruption_problems": [
        {"q": "Color of an eruption hematoma?", "a": "Bluish purple (TPD p154)."},
        {"q": "Site of the sequestrum?", "a": "Central fossa of the first permanent molar (TPD p155)."},
        {"q": "Treatment of the hematoma?", "a": "Usually none (TPD p155)."}
    ],
    "dent_ch15_natal_neonatal": [
        {"q": "Neonatal period?", "a": "First 30 days (TPD p155)."},
        {"q": "Commonest natal tooth?", "a": "Lower primary central incisor (TPD p156)."},
        {"q": "When to extract?", "a": "Danger of aspiration (TPD p157)."}
    ],
    "dent_ch14_evolution_development": [
        {"q": "Human tooth attachment?", "a": "Thecodont (TOP p93)."},
        {"q": "Nolla's stage for crown complete?", "a": "6 (TOP p96)."},
        {"q": "Original mammalian teeth?", "a": "44 (TOP p93)."}
    ],
    "dent_ch14_eruption_phases": [
        {"q": "Latin root of eruption?", "a": "Erumpere, to break out (TPD p140)."},
        {"q": "Stage of clinical emergence?", "a": "Stage III (TPD p141)."},
        {"q": "What guides the tooth?", "a": "Gubernacular cord (TPD p141)."}
    ],
    "dent_ch14_eruption_theories": [
        {"q": "Two most comprehensive theories?", "a": "Bony remodeling and PDL traction (TPD p150)."},
        {"q": "Vascularity theory?", "a": "Constant, 1896 (TPD p144)."},
        {"q": "When do teeth erupt most?", "a": "At night (TOP p100)."}
    ],
    "dent_ch14_shedding": [
        {"q": "Where do osteoclasts sit?", "a": "Howship's lacunae (TPD p145)."},
        {"q": "Most often retained primary tooth?", "a": "Upper lateral incisor (TPD p146)."},
        {"q": "First sign of resorption?", "a": "4 to 5 years (TOP p101)."}
    ],
    "dent_ch14_chronology": [
        {"q": "First primary tooth?", "a": "Mandibular central incisor, 6 months (TPD p147)."},
        {"q": "Teeth in the jaws at 6 years?", "a": "48 (TPD p146)."},
        {"q": "Upper permanent canine?", "a": "11 to 12 years (TPD p147)."}
    ],
    "dent_ch14_dental_age_factors": [
        {"q": "Teeth used up to 9 years?", "a": "46, 44, 43, 11 (TOP p102)."},
        {"q": "Teeth used from 10 years?", "a": "47, 44, 43, 13 (TOP p102)."},
        {"q": "Syndrome with early eruption?", "a": "Turner's (TOP p102)."}
    ],
    "ortho_ch37_removable_basics": [
        {"q": "First removable appliance?", "a": "Charles Hawley, 1908 (TPD p455)."},
        {"q": "Three parts?", "a": "Retentive, active, base plate (TPD p455-456)."},
        {"q": "Movement not possible?", "a": "Bodily movement (TPD p456)."}
    ],
    "ortho_ch37_clasps": [
        {"q": "Simplest clasp?", "a": "Circumferential (TPD p458)."},
        {"q": "Clasp for front teeth?", "a": "Southend (TPD p458)."},
        {"q": "Clasp of the twin block?", "a": "Delta, 0.8 mm (TPD p458)."}
    ],
    "ortho_ch37_adams_clasp": [
        {"q": "Year of Adam's clasp?", "a": "1948 (TPD p457)."},
        {"q": "Bridge to tooth distance?", "a": "2 mm (TPD p457)."},
        {"q": "Wire on deciduous molars?", "a": "0.6 mm (TPD p457)."}
    ],
    "ortho_ch37_springs_retractors": [
        {"q": "Coffin spring?", "a": "Expands the maxillary arch (TPD p459)."},
        {"q": "Helix diameter of retractors?", "a": "3 mm (TPD p460)."},
        {"q": "Buccal self-supported wire?", "a": "0.7 mm (TPD p460)."}
    ],
    "ortho_ch37_labial_bow": [
        {"q": "Bow for diastema?", "a": "Split labial bow (TPD p461)."},
        {"q": "Mills retractor is also called?", "a": "Extended labial bow (TPD p461)."},
        {"q": "Bows for retention only?", "a": "Reverse loop and fitted (TPD p461)."}
    ],
    "ortho_ch37_hawley": [
        {"q": "Deep bite modification?", "a": "Anterior bite plane (TPD p462)."},
        {"q": "Crossbite modification?", "a": "Posterior bite plane with springs (TPD p462)."},
        {"q": "Recall?", "a": "4 to 6 weeks (TPD p462)."}
    ],
    "ortho_ch37_oral_screen": [
        {"q": "Oral screen introduced by?", "a": "Newell, 1912 (TPD p460)."},
        {"q": "Before use in mouth breathers?", "a": "ENT clearance (TPD p462)."},
        {"q": "Holes closed at each visit?", "a": "10 of about 50 (TPD p462)."}
    ],
    "ortho_ch34_arch_width": [
        {"q": "Pont's premolar formula?", "a": "SI x 100 / 80 (TPD p409)."},
        {"q": "Linder Harth premolar divisor?", "a": "85 (TPD p409)."},
        {"q": "Instrument of Korkhaus?", "a": "Orthometer (TPD p409)."}
    ],
    "ortho_ch34_carey_howe": [
        {"q": "Discrepancy of 4 mm?", "a": "Extract second premolars (TPD p410)."},
        {"q": "Discrepancy of 6 mm?", "a": "Extract first premolars (TPD p410)."},
        {"q": "PMBAW under 37 percent?", "a": "Basal deficiency, extraction (TPD p411)."}
    ],
    "ortho_ch34_tooth_size": [
        {"q": "Bolton overall ratio?", "a": "91.3 percent (TPD p411)."},
        {"q": "Bolton anterior ratio?", "a": "77.2 percent (TPD p411)."},
        {"q": "Peck index, lower central?", "a": "88 to 92 percent (TPD p412)."}
    ],
    "ortho_ch34_mixed_dentition": [
        {"q": "Huckaba formula?", "a": "Y1 = X1 x Y2 / X2 (TPD p413)."},
        {"q": "Tanaka-Johnston, lower?", "a": "Half the lower incisors + 10.5 (TPD p416)."},
        {"q": "Tanaka-Johnston, upper?", "a": "Half the lower incisors + 11.0 (TPD p416)."}
    ],
    "ortho_ch34_moyers": [
        {"q": "Probability level used?", "a": "75 percent (TPD p413)."},
        {"q": "Teeth measured?", "a": "Four mandibular incisors (TPD p413)."},
        {"q": "Boy, 23 mm, lower?", "a": "21.9 mm (TPD p414)."}
    ],
    "ortho_ch34_total_space": [
        {"q": "Total space analysis by?", "a": "Merrifield (TPD p413)."},
        {"q": "TMIA degrees to mm?", "a": "x 0.8 (TPD p413)."},
        {"q": "Yearly posterior increase?", "a": "3 mm, 1.5 mm a side (TPD p415)."}
    ],
    "ortho_ch33_myofunctional_basics": [
        {"q": "Roux studied?", "a": "Dolphin tail fins, 1883 (TPD p397)."},
        {"q": "Only true tissue-borne appliance?", "a": "Frankel functional regulator (TOP p431)."},
        {"q": "Best time to start?", "a": "Late mixed dentition (TOP p433)."}
    ],
    "ortho_ch33_vestibular_screen_lip_bumper": [
        {"q": "Wax relief for the screen?", "a": "2 to 3 mm (TPD p399)."},
        {"q": "Lip bumper tube?", "a": "0.93 mm (TPD p403)."},
        {"q": "Maxillary lip bumper?", "a": "Denholtz appliance (TPD p403)."}
    ],
    "ortho_ch33_activator": [
        {"q": "Construction bite?", "a": "4 to 5 mm forward, 2 to 3 mm beyond freeway space (TPD p399)."},
        {"q": "Labial bow wire?", "a": "0.8 to 0.9 mm (TPD p399)."},
        {"q": "Class III modification?", "a": "Wunderer's (TPD p400)."}
    ],
    "ortho_ch33_function_regulator": [
        {"q": "FR Ib or Ic for 9 mm overjet?", "a": "FR Ic (TPD p401)."},
        {"q": "FR IV?", "a": "Open bite and bimaxillary protrusion (TPD p401)."},
        {"q": "Full time wear from?", "a": "After 8 weeks (TPD p401)."}
    ],
    "ortho_ch33_bionator": [
        {"q": "Palatal arch wire?", "a": "1.2 mm (TPD p402)."},
        {"q": "Vestibular wire?", "a": "0.9 mm (TPD p402)."},
        {"q": "Also called?", "a": "Open activator (TOP p431)."}
    ],
    "ortho_ch33_herbst_jasper": [
        {"q": "Herbst tube is fixed at?", "a": "Maxillary molar (TPD p402)."},
        {"q": "Who revived the Herbst?", "a": "Pancherz, 1979 (TPD p402)."},
        {"q": "Jasper skeletal to dental ratio?", "a": "40:60 (TPD p403)."}
    ],
    "ortho_ch33_twin_block": [
        {"q": "Angle of the blocks?", "a": "70 degrees (TPD p404)."},
        {"q": "Active phase?", "a": "6 to 9 months (TPD p405)."},
        {"q": "Support phase appliance?", "a": "Upper plate with anterior inclined plane (TPD p406)."}
    ],
    "ortho_ch33_headgear_chincap_pendulum": [
        {"q": "Headgear force?", "a": "400 g on either side (TOP p432)."},
        {"q": "Pendulum springs?", "a": "0.032 TMA (TOP p432)."},
        {"q": "Chin cap suits which face?", "a": "Short vertical height (TOP p432)."}
    ],
    "ortho_ch32_incipient_diagnosis": [
        {"q": "Incipient means?", "a": "Beginning to exist (TOP p371)."},
        {"q": "Normal nasolabial angle?", "a": "110 degrees (TOP p376)."},
        {"q": "Simple tongue thrust swallow?", "a": "Teeth together (TOP p379)."}
    ],
    "ortho_ch32_incipient_stages": [
        {"q": "Crowding chance with no primary spaces?", "a": "7 in 10 (TOP p382)."},
        {"q": "Best terminal plane for Class I?", "a": "Mild mesial step (TOP p384)."},
        {"q": "Most mesial drift follows loss of?", "a": "Second primary molar (TOP p386)."}
    ],
    "ortho_ch32_preventive_procedures": [
        {"q": "Shedding difference between quadrants?", "a": "Not more than 3 months (TPD p387)."},
        {"q": "Stop the bottle by?", "a": "18 to 24 months (TPD p385)."},
        {"q": "Milwaukee brace treats?", "a": "Scoliosis (TPD p388)."}
    ],
    "ortho_ch32_interceptive_procedures": [
        {"q": "Level of prevention?", "a": "Secondary (TOP p412)."},
        {"q": "Tongue elastic size?", "a": "5/16 inch (TPD p394)."},
        {"q": "Face mask is for?", "a": "Maxillary deficiency in Class III (TPD p395)."}
    ],
    "ortho_ch32_space_crowding": [
        {"q": "Crowding under 2 mm?", "a": "Observe (TOP p416)."},
        {"q": "Surface disked first?", "a": "Mesial of deciduous canine (TOP p416)."},
        {"q": "Intercanine width with little risk?", "a": "28 mm or more (TOP p416)."}
    ],
    "ortho_ch32_crossbite": [
        {"q": "Tongue blade time?", "a": "1 to 2 hours a day, 10 to 14 days (TOP p420)."},
        {"q": "Inclined plane angle?", "a": "45 degrees (TOP p420)."},
        {"q": "Jackscrew activation?", "a": "1/4 turn a week (TOP p423)."}
    ],
    "ortho_ch32_midline_diastema": [
        {"q": "Diastema size?", "a": "More than 0.5 mm (TOP p426)."},
        {"q": "Frenectomy when?", "a": "After at least partial closure (TPD p387)."},
        {"q": "Retention?", "a": "Bonded multistranded wire (TOP p428)."}
    ],
    "ortho_ch31_cephalometric_technique": [
        {"q": "Pioneer of cephalometrics?", "a": "B Holly Broadbent (TPD p383)."},
        {"q": "First cephalometer?", "a": "TW Todd (TPD p383)."},
        {"q": "Plane parallel to the floor?", "a": "Frankfort horizontal (TPD p371)."}
    ],
    "ortho_ch31_landmarks_planes": [
        {"q": "Point A?", "a": "Subspinale (TPD p372)."},
        {"q": "Frankfort plane points?", "a": "Porion and orbitale (TPD p375)."},
        {"q": "Facial axis?", "a": "Pt point to gnathion (TPD p375)."}
    ],
    "ortho_ch31_downs_analysis": [
        {"q": "Downs sample?", "a": "20 Caucasians, 12 to 17 years (TPD p376)."},
        {"q": "Mean facial angle?", "a": "87.8 degrees (TPD p376)."},
        {"q": "Mean interincisal angle?", "a": "135.4 degrees (TPD p378)."}
    ],
    "ortho_ch31_steiner_tweed_wits": [
        {"q": "SNA, SNB, ANB?", "a": "82, 80 and 2 degrees (TPD p379)."},
        {"q": "Tweed angles?", "a": "FMA 25, IMPA 90, FMIA 65 (TPD p381)."},
        {"q": "Wits in Class II?", "a": "BO behind AO (TPD p382)."}
    ],
    "ortho_ch36_serial_extraction_basis": [
        {"q": "Who coined serial extraction?", "a": "Kjellgren, 1929 (TPD p449)."},
        {"q": "Father of serial extraction?", "a": "Nance (TPD p454)."},
        {"q": "Which malocclusion suits it?", "a": "Class I (TPD p449)."}
    ],
    "ortho_ch36_serial_extraction_methods": [
        {"q": "Dewel's sequence?", "a": "C-D-4 (TPD p454)."},
        {"q": "Tweed's sequence?", "a": "D-C-4 (TPD p454)."},
        {"q": "Moyer's sequence?", "a": "B-C-D-4 (TPD p454)."}
    ],
    "ortho_ch36_timely_wilkinson_extraction": [
        {"q": "Teeth spared in timely extraction?", "a": "Permanent teeth (TOP p418)."},
        {"q": "Wilkinson's tooth?", "a": "First molar (TOP p419)."},
        {"q": "Crowding for timed extraction?", "a": "4 to 9 mm (TOP p419)."}
    ],
    "ortho_ch35_preventive_interceptive": [
        {"q": "Graber's preventive orthodontics: year?", "a": "1966 (TPD p418)."},
        {"q": "Prevention versus interception?", "a": "Timing (TPD p418)."},
        {"q": "Suspicious shedding difference?", "a": "More than 3 months (TOP p390)."}
    ],
    "ortho_ch35_space_loss": [
        {"q": "Third year loss after maxillary E?", "a": "8.0 mm (TPD p422)."},
        {"q": "Most immediate loss?", "a": "Within 76 hours (TPD p422)."},
        {"q": "Tooth impacted after maxillary E loss?", "a": "Second premolar (TPD p420)."}
    ],
    "ortho_ch35_space_planning": [
        {"q": "Bone resorption over a successor?", "a": "1 mm in 4 to 5 months (TPD p423)."},
        {"q": "Tanaka and Johnson constants?", "a": "10.5 mandible, 11.0 maxilla (TOP p395)."},
        {"q": "Most accurate analysis?", "a": "Hixon and Oldfather (TOP p395)."}
    ],
    "ortho_ch35_space_maintainer_classification": [
        {"q": "Who coined space maintenance?", "a": "JC Brauer, 1941 (TPD p419)."},
        {"q": "Hinrichsen Class II?", "a": "Cantilever type (TPD p422)."},
        {"q": "Commonest failure of band and loop?", "a": "Decementation (TPD p443)."}
    ],
    "ortho_ch35_band_construction": [
        {"q": "Primary molar band thickness?", "a": "0.005 inch (TPD p425)."},
        {"q": "Flame zone for soldering?", "a": "Reducing zone (TPD p425)."},
        {"q": "Side of band next to the tooth?", "a": "Dull side (TPD p426)."}
    ],
    "ortho_ch35_band_and_loop": [
        {"q": "Loop wire size?", "a": "0.030 to 0.035 inch (TOP p401)."},
        {"q": "Reverse band and loop: banded tooth?", "a": "First primary molar (TPD p431)."},
        {"q": "Meyne's maintainer?", "a": "Half loop (TPD p431)."}
    ],
    "ortho_ch35_arch_holding_appliances": [
        {"q": "Nance button diameter?", "a": "0.5 inch (TPD p433)."},
        {"q": "Lingual arch: when?", "a": "After the lower laterals erupt (TPD p433)."},
        {"q": "Hotz arch loop?", "a": "U-loop for regaining (TPD p433)."}
    ],
    "ortho_ch35_distal_shoe": [
        {"q": "Indication?", "a": "E lost before 6 erupts (TPD p436)."},
        {"q": "Roche's extension?", "a": "V-shaped (TOP p403)."},
        {"q": "Depth?", "a": "1 mm below the mesial marginal ridge (TPD p437)."}
    ],
    "ortho_ch35_functional_anterior_bonded": [
        {"q": "Wire of the direct technique?", "a": "0.030 Blue elgiloy (TPD p440)."},
        {"q": "Abutment of the cantilever?", "a": "First permanent molar (TPD p441)."},
        {"q": "First bonded maintainer?", "a": "Palmer, 1979 (TOP p405)."}
    ],
    "ortho_ch35_removable_space_maintainers": [
        {"q": "Brauer Class 8?", "a": "Complete primary (TPD p443)."},
        {"q": "Minimum mental age?", "a": "2 1/2 years (TPD p443)."},
        {"q": "Medical contraindication?", "a": "Epilepsy (TPD p443)."}
    ],
    "ortho_ch35_space_regainers": [
        {"q": "Regainer without laboratory work?", "a": "Gerber's (TPD p446)."},
        {"q": "Easier movement?", "a": "Tipping (TPD p445)."},
        {"q": "Anterior regainer?", "a": "Bayardo, 1986 (TPD p447)."}
    ],
    "ortho_ch30_habit_classification": [
        {"q": "Who gave useful and harmful habits?", "a": "James, 1923 (TPD p351)."},
        {"q": "Who gave empty and meaningful habits?", "a": "Klein, 1971 (TPD p351)."},
        {"q": "A nonpressure habit?", "a": "Mouth breathing (TPD p352)."}
    ],
    "ortho_ch30_thumb_sucking_etiology": [
        {"q": "Most common Subtelny type?", "a": "Type A, almost 50 percent (TPD p352)."},
        {"q": "Sucking reflex first seen?", "a": "29 weeks of intrauterine life (TPD p353)."},
        {"q": "Oral drive theory: authors?", "a": "Sears and Wise, 1982 (TPD p353)."}
    ],
    "ortho_ch30_thumb_sucking_management": [
        {"q": "Best age for an appliance?", "a": "3 to 4 1/2 years (TPD p356)."},
        {"q": "Blue grass appliance: inventor?", "a": "Haskell, 1991 (TPD p357)."},
        {"q": "Three alarm system: authors?", "a": "Norton and Gellin, 1968 (TPD p356)."}
    ],
    "ortho_ch30_tongue_thrusting": [
        {"q": "Teeth in complex thrust swallow?", "a": "Apart (TPD p361)."},
        {"q": "Muscle silent in complex thrust?", "a": "Temporalis (TPD p361)."},
        {"q": "Prognosis of simple thrust?", "a": "Excellent (TPD p362)."}
    ],
    "ortho_ch30_tongue_thrust_management": [
        {"q": "What are the 4S?", "a": "Spot, salivate, squeeze, swallow (TOP p450)."},
        {"q": "Speech therapy not before?", "a": "8 years (TOP p450)."},
        {"q": "Fixed crib base wire?", "a": "0.040 inch (TOP p451)."}
    ],
    "ortho_ch30_mouth_breathing": [
        {"q": "Fog on top of the mirror?", "a": "Nasal breather (TPD p365)."},
        {"q": "Change in blood gases?", "a": "20 percent more CO2, 20 percent less O2 (TOP p453)."},
        {"q": "Lip exercise dose?", "a": "15 to 30 minutes a day, 4 to 5 months (TPD p365)."}
    ],
    "ortho_ch30_bruxism": [
        {"q": "What is bruxomania?", "a": "Daytime bruxism (TPD p365)."},
        {"q": "Most damaging sleep stage?", "a": "Rapid eye movement (TOP p458)."},
        {"q": "Splint for a child?", "a": "Soft, on the mandibular model (TOP p460)."}
    ],
    "ortho_ch30_lip_nail_self_injurious": [
        {"q": "Does lip habit self-correct?", "a": "No (TPD p367)."},
        {"q": "Nail biting absent before?", "a": "3 years (TOP p463)."},
        {"q": "Type A self-injury?", "a": "Superimposed on a pre-existing lesion (TPD p368)."}
    ],
    "pulp_ch56_rotary_systems": [
        {"q": "First rotary Ni-Ti?", "a": "ProFile, 1994 (TPD p668)."},
        {"q": "First endodontic handpiece?", "a": "Rollins, 1889 (TPD p668)."},
        {"q": "Speed of Light-speed?", "a": "1500 rpm (TPD p668)."}
    ],
    "pulp_ch56_rotary_technique": [
        {"q": "Best ProTaper file for primary molars?", "a": "S2 (TPD p669)."},
        {"q": "Entries allowed for each file?", "a": "Two (TPD p670)."},
        {"q": "Files discarded after?", "a": "Five primary teeth (TPD p671)."}
    ],
    "pulp_ch53_classification_iso": [
        {"q": "Difference between D0 and D16?", "a": "0.32 mm (TPD p634)."},
        {"q": "Who first proposed standardization?", "a": "Trebitsch, 1929 (TPD p633)."},
        {"q": "Color of a size 30 file?", "a": "Blue (TPD p634)."}
    ],
    "pulp_ch53_basic_obturating": [
        {"q": "Miller needle?", "a": "Smooth broach (TPD p635)."},
        {"q": "Direction of barbs?", "a": "Towards the handle (TPD p636)."},
        {"q": "Instrument for paste in primary teeth?", "a": "Lentulo-spiral (TPD p637)."}
    ],
    "pulp_ch53_files_reamers": [
        {"q": "Flutes per mm of a K file?", "a": "1.5 to 2.5 (TPD p636)."},
        {"q": "File recommended by Kennedy?", "a": "H file (TPD p637)."},
        {"q": "Nickel content of Ni-Ti?", "a": "55 percent (TPD p637)."}
    ],
    "pulp_ch52_classification_thermal": [
        {"q": "Who first reported thermal tests?", "a": "Jack, 1899 (TPD p624)."},
        {"q": "Longest time for heat?", "a": "5 seconds (TPD p625)."},
        {"q": "Lingering pain means?", "a": "Irreversible pulpitis (TPD p624)."}
    ],
    "pulp_ch52_electric_pulp_test": [
        {"q": "Conducting medium?", "a": "Toothpaste (TPD p626)."},
        {"q": "Probe site?", "a": "Labial, incisal or occlusal two-thirds (TPD p626)."},
        {"q": "Low current response?", "a": "Acute pulpitis (TOP p340)."}
    ],
    "pulp_ch52_vitality_experimental": [
        {"q": "Wavelengths of the pulse oximeter?", "a": "640 and 940 nm (TPD p628)."},
        {"q": "Laser Doppler: who and when?", "a": "Gazelius, 1986 (TPD p627)."},
        {"q": "Last resort test?", "a": "Test cavity (TPD p629)."}
    ],
    "pulp_ch52_limitations": [
        {"q": "Unreliable below what age?", "a": "10 years (TPD p631)."},
        {"q": "Sensitivity of a pulp test finds?", "a": "Nonvital teeth (TPD p630)."},
        {"q": "Test that works with an open apex?", "a": "Carbon dioxide snow (TPD p630)."}
    ],
    "pulp_ch51_pulp_features": [
        {"q": "Life of a primary pulp?", "a": "8.3 years on average (TPD p616)."},
        {"q": "Intrapulpal pressure?", "a": "10 mm Hg (TOP p336)."},
        {"q": "Zone of Weil?", "a": "Cell free zone under the odontoblasts (TOP p336)."}
    ],
    "pulp_ch51_pulp_diseases": [
        {"q": "Two signs of irreversible pulpitis?", "a": "Lingering and spontaneous pain (TPD p617)."},
        {"q": "Pink tooth?", "a": "Internal resorption (TPD p618)."},
        {"q": "Localized pulp calcification?", "a": "Pulp stones (TPD p618)."}
    ],
    "pulp_ch51_periapical_lesions": [
        {"q": "Hallmark of acute apical periodontitis?", "a": "Percussion sensitivity (TPD p619)."},
        {"q": "Radiopaque periapical lesion?", "a": "Condensing osteitis (TPD p620)."},
        {"q": "Treatment of a sinus tract?", "a": "None special; treat the tooth (TPD p619)."}
    ],
    "pulp_ch51_diagnosis": [
        {"q": "Three C's?", "a": "Color, contour, consistency (TPD p621)."},
        {"q": "Grade 3 mobility?", "a": "Over 2 mm and vertical (TPD p621)."},
        {"q": "Deep red blood at exposure?", "a": "Inflammation in the canals (TPD p621)."}
    ],
    "pulp_ch50_general_anterior": [
        {"q": "When are primary roots complete?", "a": "16 to 20 months after eruption (TPD p609)."},
        {"q": "Which mandibular incisor has a constriction?", "a": "Central (TPD p610)."},
        {"q": "Longest primary canal?", "a": "Canine (TPD p611)."}
    ],
    "pulp_ch50_molars": [
        {"q": "Pulp horns of the mandibular second molar?", "a": "Five (TPD p614)."},
        {"q": "Horn to surface distance?", "a": "As little as 2 mm (TPD p611)."},
        {"q": "Why does the furcation perforate?", "a": "It lies close to the cementoenamel junction (TPD p612)."}
    ],
    "resto_ch49_anterior_ssc_preveneered": [
        {"q": "Tooth for a facial cut out crown?", "a": "Maxillary canine (TPD p597)."},
        {"q": "Facial and lingual reduction?", "a": "1 mm and 0.5 mm (TPD p598)."},
        {"q": "Year of Cheng crowns?", "a": "1987 (TPD p599)."}
    ],
    "resto_ch49_polycarbonate_strip": [
        {"q": "Form used for strip crowns?", "a": "Celluloid (TPD p601)."},
        {"q": "Where are vent holes?", "a": "Mesial and distal incisal corners (TPD p603)."},
        {"q": "Contraindication of polycarbonate crowns?", "a": "Bruxism, deep bite (TPD p600; TOP p321)."}
    ],
    "resto_ch49_shell_recent_zirconia": [
        {"q": "Filler in Artglass?", "a": "75 percent (TPD p604)."},
        {"q": "Form left on the tooth?", "a": "Pedo Jacket (TPD p604)."},
        {"q": "Reduction for zirconia?", "a": "1.5 to 2 mm (AAPD Restorative p9)."}
    ],
    "resto_ch48_ssc_definition_classification": [
        {"q": "Untrimmed crown example?", "a": "Rocky Mountain (TPD p580)."},
        {"q": "Alloy of Ion crowns?", "a": "Inconel 600 (TPD p581)."},
        {"q": "Best occlusal anatomy?", "a": "Unitek (TPD p580)."}
    ],
    "resto_ch48_ssc_indications_evaluation": [
        {"q": "Carious surfaces that call for a crown?", "a": "Three or more (TPD p579)."},
        {"q": "Safe bite opening?", "a": "Less than 2 mm (TOP p324)."},
        {"q": "Allergy that forbids it?", "a": "Nickel (TPD p580)."}
    ],
    "resto_ch48_ssc_selection_preparation": [
        {"q": "Occlusal reduction?", "a": "1.0 to 1.5 mm (TPD p582); 1.5 to 2.0 mm (TOP p326)."},
        {"q": "Finish line?", "a": "Feather edge (TPD p582)."},
        {"q": "Which surface first?", "a": "Occlusal (TOP p326)."}
    ],
    "resto_ch48_ssc_adaptation_cementation": [
        {"q": "Crimping pliers?", "a": "No. 417 (TPD p587)."},
        {"q": "Cement fill?", "a": "Two-thirds (TPD p588)."},
        {"q": "Second molar gingival shape?", "a": "Smile (TPD p586)."}
    ],
    "resto_ch48_hall_technique": [
        {"q": "Named after?", "a": "Dr Norna Hall (TPD p581)."},
        {"q": "Mandatory first step?", "a": "Separators (TPD p582)."},
        {"q": "Bite time?", "a": "2 to 3 minutes (TPD p582)."}
    ],
    "resto_ch48_ssc_modifications_complications": [
        {"q": "Oversized crown?", "a": "Cut, overlap, spot weld (TOP p331)."},
        {"q": "Band for an undersized crown?", "a": "0.004 inch (TOP p331)."},
        {"q": "Swallowed crown passes in?", "a": "5 to 10 days (TOP p332)."}
    ],
    "resto_ch47_art_concept_armamentarium": [
        {"q": "ART began in?", "a": "Zimbabwe and Thailand (TPD p572)."},
        {"q": "Eye to tooth distance?", "a": "30 to 35 cm (TPD p572)."},
        {"q": "Head tilt for lower teeth?", "a": "Forwards (TPD p574)."}
    ],
    "resto_ch47_art_procedure_evidence": [
        {"q": "Matrix in ART?", "a": "Gloved finger (TOP p315)."},
        {"q": "Average life?", "a": "Two years (TPD p577)."},
        {"q": "Avoid biting for?", "a": "At least half an hour (TPD p575)."}
    ],
    "resto_ch46_concept_principles": [
        {"q": "How many principles?", "a": "Four (TPD p566)."},
        {"q": "First principle?", "a": "Control the disease (TPD p566)."},
        {"q": "Pioneers?", "a": "Knight and Hunt, 1984 (TPD p571)."}
    ],
    "resto_ch46_site_size_management": [
        {"q": "Site 2?", "a": "Contact areas (TPD p567)."},
        {"q": "Size 0?", "a": "No cavitation, may heal (TPD p567)."},
        {"q": "Glass ionomer in a fissure is called?", "a": "Fissure protection (TPD p568)."}
    ],
    "resto_ch46_tunnel_slot_proximal": [
        {"q": "Depth for a tunnel?", "a": "2 to 2.5 mm below the ridge (TPD p569)."},
        {"q": "Teeth for a slot?", "a": "Deciduous (TPD p569)."},
        {"q": "Material for proximal approach?", "a": "Radiopaque glass ionomer (TPD p570)."}
    ],
    "resto_ch46_prr_lamination_smart": [
        {"q": "Group C needs?", "a": "Bevel, unfilled then filled resin (TOP p313)."},
        {"q": "Why does PRR fail early?", "a": "Insufficient etching (TOP p314)."},
        {"q": "Etch time in lamination?", "a": "15 seconds (TOP p318)."}
    ],
    "resto_ch46_when_to_restore_deep_caries": [
        {"q": "Partial excavation at 5 years?", "a": "80 percent (AAPD Restorative p2)."},
        {"q": "Stepwise at 5 years?", "a": "56 percent (AAPD Restorative p2)."},
        {"q": "Infiltration is for?", "a": "Noncavitated interproximal and white-spot lesions (AAPD Restorative p3)."}
    ],
    "resto_ch45_silver_amalgam": [
        {"q": "Mercury for lathe-cut alloy?", "a": "About 50 percent (TPD p554)."},
        {"q": "Gamma 2 phase?", "a": "Sn7Hg, in low copper amalgam (TPD p554; TOP p311)."},
        {"q": "Condense within?", "a": "4 minutes (TOP p311)."}
    ],
    "resto_ch45_mercury_bonded_amalgam": [
        {"q": "Safe mercury level?", "a": "50 micrograms per cubic metre of air per day (TPD p554)."},
        {"q": "Scrap storage?", "a": "Sealed container with water (TPD p555)."},
        {"q": "Coats of copal varnish?", "a": "Two (TOP p312)."}
    ],
    "resto_ch45_composite_types": [
        {"q": "Who classified composites by filler?", "a": "Lutz and Phillips, 1983 (TPD p556)."},
        {"q": "Coupling agent?", "a": "Silane (TOP p306)."},
        {"q": "Composite for contact point?", "a": "Condensable (TPD p557)."}
    ],
    "resto_ch45_composite_technique": [
        {"q": "Etching depth?", "a": "20 to 30 micrometres (TOP p308)."},
        {"q": "Depth of cure of hybrid?", "a": "4 to 5 mm (TOP p309)."},
        {"q": "Curing distance?", "a": "Less than 1 mm at 90 degrees (TPD p557)."}
    ],
    "resto_ch45_calcium_hydroxide_liners": [
        {"q": "Enzyme activated by calcium hydroxide?", "a": "Alkaline phosphatase (TPD p559)."},
        {"q": "Contact time for enterococci?", "a": "24 hours (TPD p559)."},
        {"q": "Lining of choice?", "a": "Glass ionomer (TOP p313)."}
    ],
    "resto_ch45_gic_composition_setting": [
        {"q": "First marketed GIC?", "a": "ASPA IV, 1973 (TPD p560)."},
        {"q": "Type VIII GIC?", "a": "For ART (TPD p561)."},
        {"q": "Strong chain in set GIC?", "a": "Aluminium polyacrylate (TOP p303)."}
    ],
    "resto_ch45_gic_clinical_modifications": [
        {"q": "Conditioner?", "a": "10 percent polyacrylic acid, 10 seconds (TOP p303)."},
        {"q": "Steady fluoride level?", "a": "About 10 ppm (TOP p305)."},
        {"q": "Cermet by?", "a": "McLean and Gasser (TPD p564)."}
    ],
    "resto_ch44_primary_permanent_differences": [
        {"q": "Enamel thickness: primary and permanent?", "a": "About 1 mm and 2 to 3 mm (TPD p537; TOP p281)."},
        {"q": "Accessory canals in primary teeth?", "a": "Furcation area (TPD p537)."},
        {"q": "Dentin forming cells active for?", "a": "360 days primary, 700 days permanent (TOP p283)."}
    ],
    "resto_ch44_cavity_classification": [
        {"q": "Who added Class VI?", "a": "Simon (TPD p538)."},
        {"q": "Compound cavity?", "a": "Two surfaces (TOP p286)."},
        {"q": "Code 3.4?", "a": "Cervical site, extensive size (TOP p286)."}
    ],
    "resto_ch44_cavity_principles": [
        {"q": "Four initial steps?", "a": "Outline, resistance, retention, convenience (TPD p539)."},
        {"q": "Heat that causes pulp necrosis?", "a": "Above 55 degrees C (TOP p289)."},
        {"q": "Recent concept?", "a": "Constriction with conservation (TOP p288)."}
    ],
    "resto_ch44_primary_modifications": [
        {"q": "Total depth of primary Class I?", "a": "1.5 to 2.0 mm (TPD p540)."},
        {"q": "Rodda's depth?", "a": "1 mm (TPD p540)."},
        {"q": "Why no gingival bevel?", "a": "Rods run horizontally or occlusally (TPD p540)."}
    ],
    "resto_ch44_rubber_dam": [
        {"q": "Who introduced rubber dam?", "a": "Barnum, 1864 (TPD p542)."},
        {"q": "Dam for endodontics?", "a": "Medium, 0.20 mm (TOP p294)."},
        {"q": "Clamp for primary incisors?", "a": "0 Ivory (TOP p294)."}
    ],
    "resto_ch44_matrix_wedges": [
        {"q": "Unilateral matrix?", "a": "Ivory No. 1 (TPD p541)."},
        {"q": "Wedge height decides?", "a": "Contact point (TPD p542)."},
        {"q": "Matrix for posterior composite?", "a": "Sectional with G-rings (TOP p298)."}
    ],
    "resto_ch44_air_abrasion": [
        {"q": "Particle in air abrasion?", "a": "Aluminium oxide, 27 or 50 micrometres (TPD p550)."},
        {"q": "Cutting pressure?", "a": "100 psi (TPD p550)."},
        {"q": "First unit?", "a": "Airdent, 1951 (TPD p549)."}
    ],
    "prev_ch03_infant_oral_health_care": [
        {"q": "When do microbes settle in the mouth?", "a": "Within 6 to 8 hours of birth (TOP p217)."},
        {"q": "First dental visit?", "a": "Within six months of the first primary tooth (TOP p219)."},
        {"q": "Recall for high risk?", "a": "Every 3 months (TOP p218)."}
    ],
    "prev_ch03_feeding_weaning_pacifiers": [
        {"q": "Antibody in colostrum?", "a": "IgA (TOP p220)."},
        {"q": "Vegetables or fruits first?", "a": "Vegetables (TOP p220)."},
        {"q": "Dilution of the bottle?", "a": "1/3, 2/3, then only water (TOP p223)."}
    ],
    "prev_ch03_infant_hygiene_guidance": [
        {"q": "Who described anticipatory guidance?", "a": "Nowak, 1995 (TOP p221)."},
        {"q": "Gum pad cleaning starts?", "a": "First week of birth (TOP p222)."},
        {"q": "First health care provider?", "a": "Usually the pediatrician (TOP p223)."}
    ],
    "prev_ch03_parent_counselling": [
        {"q": "Five things parents must not do?", "a": "Voice fear, threaten, shame, promise, bribe (TOP p225-226)."},
        {"q": "Whose anxiety matters most?", "a": "The maternal figure's (TOP p225)."},
        {"q": "Professional fluoride from?", "a": "3 years (TOP p227)."}
    ],
    "prev_ch03_parent_education_by_age": [
        {"q": "Fluoride paste at 3-6, 6-12, adolescent?", "a": "Once, twice, thrice daily (TOP p228-229)."},
        {"q": "Best time for parent brushing?", "a": "Bedtime (TOP p228)."},
        {"q": "Peak age of primary tooth injury?", "a": "12 to 30 months (TOP p230)."}
    ],
    "prev_ch28_poh_program_positions": [
        {"q": "Who leads the POH program?", "a": "Usually the dental hygienist (TPD p317)."},
        {"q": "How is it monitored?", "a": "Checklist of staff compliance (TPD p317)."},
        {"q": "First step with a wheelchair?", "a": "Lock the wheels (TPD p321)."}
    ],
    "prev_ch28_aids_brush_modifications": [
        {"q": "Child cannot grasp?", "a": "Velcro strap with palm pocket (TPD p318)."},
        {"q": "Risk of aspiration?", "a": "Vac-U-Brush (TPD p319)."},
        {"q": "Fluoride gel: method of choice?", "a": "Toothbrush after normal brushing (TPD p321)."}
    ],
    "prev_ch27_plaque_disclosing_agents": [
        {"q": "Which plaque causes gingivitis?", "a": "Marginal plaque (TPD p296)."},
        {"q": "Old plaque with two-tone solution?", "a": "Blue (TPD p297)."},
        {"q": "Easlick's solution?", "a": "Bismark brown (TPD p297)."}
    ],
    "prev_ch27_dentifrices": [
        {"q": "Detergent in toothpaste?", "a": "Sodium lauryl sulphate (TPD p298)."},
        {"q": "Humectants?", "a": "Glycerin and sorbitol, 20-40 percent (TPD p298)."},
        {"q": "0.24 percent NaF gives?", "a": "1100 ppm fluoride (TPD p298)."}
    ],
    "prev_ch27_toothbrush_powered": [
        {"q": "First nylon brush?", "a": "DuPont, 24 February 1938 (TPD p300)."},
        {"q": "First electric brush?", "a": "Woog, Switzerland, 1954 (TPD p300)."},
        {"q": "Head size at 6-12 years?", "a": "22 mm (TPD p301)."}
    ],
    "prev_ch27_brushing_techniques": [
        {"q": "Technique for small children?", "a": "Scrub (TPD p305)."},
        {"q": "Bass angle?", "a": "45 degrees apically, into the sulcus (TPD p306)."},
        {"q": "Jenkins concept?", "a": "Brush before meals (TPD p302)."}
    ],
    "prev_ch27_interdental_irrigation": [
        {"q": "Inventor of floss?", "a": "Parmly, 1819 (TPD p306)."},
        {"q": "Floss length, string method?", "a": "18 inches (TPD p307)."},
        {"q": "ADA Type III floss?", "a": "Contains a drug (TPD p307)."}
    ],
    "prev_ch27_chemical_plaque_control": [
        {"q": "Chlorhexidine rinse strength?", "a": "0.12 to 0.2 percent (TPD p312)."},
        {"q": "Key feature of chlorhexidine?", "a": "Substantivity (TPD p312)."},
        {"q": "Agent that does not stain?", "a": "Triclosan, nonionic (TPD p313)."}
    ],
    "prev_ch27_home_hygiene_by_age": [
        {"q": "Paste for an infant?", "a": "None (TPD p314)."},
        {"q": "Age of brushing and flossing skill?", "a": "10 or 11 years (TPD p315)."},
        {"q": "Problem in adolescence?", "a": "Motivation (TPD p315)."}
    ],
    "prev_ch25_principles_diet_caries": [
        {"q": "Most cariogenic pattern?", "a": "Adherent sucrose foods, often between meals (TOP p232)."},
        {"q": "Rule 2 of diet management?", "a": "Vary from the normal diet as little as possible (TPD p274)."},
        {"q": "Whom to counsel under 6 years?", "a": "The mother (TOP p235)."}
    ],
    "prev_ch25_diary_diet_score": [
        {"q": "Acid time per exposure?", "a": "20 minutes (TOP p237)."},
        {"q": "Sweet score multipliers?", "a": "Liquid 5, sticky 10, slowly dissolving 15 (TPD p275)."},
        {"q": "Score that needs diet modification?", "a": "56 or less (TPD p275)."}
    ],
    "prev_ch25_counseling_visit_motivation": [
        {"q": "Recommended counseling approach?", "a": "Nondirective (TPD p277)."},
        {"q": "Follow-up visit?", "a": "2 weeks later with a second 5-day diary (TPD p278)."},
        {"q": "Five stages of change?", "a": "Awareness, interest, involvement, action, habit (TPD p279)."}
    ],
    "prev_ch24_definitions_energy_rda": [
        {"q": "Define BMR.", "a": "Kilocalories expended per square meter of body surface per hour (TPD p262)."},
        {"q": "SDA of protein?", "a": "12 percent (TPD p262)."},
        {"q": "RDA published since?", "a": "1943, by the Food and Nutrition Board (TPD p262)."}
    ],
    "prev_ch24_vitamins_minerals": [
        {"q": "Magenta tongue?", "a": "Riboflavin deficiency (TPD p263)."},
        {"q": "RDA of vitamin C?", "a": "60 mg/day (TPD p263)."},
        {"q": "What in spinach binds calcium?", "a": "Oxalic acid (TPD p264)."}
    ],
    "prev_ch24_food_groups_servings": [
        {"q": "Most economical food group?", "a": "Bread and cereal (TPD p265)."},
        {"q": "Milk servings for a child?", "a": "3 to 4 (TPD p265); 1 1/2 to 2 (TOP p239)."},
        {"q": "RDA covered by foundation foods?", "a": "75 to 100 percent (TOP p232)."}
    ],
    "prev_ch24_pyramid_myplate_goals": [
        {"q": "First food guide?", "a": "Basic seven, 1943 (TPD p267)."},
        {"q": "First food pyramid?", "a": "Sweden, 1974 (TPD p269)."},
        {"q": "My Plate percentages?", "a": "Grains 30, vegetables 30, fruits 20, protein 20 (TPD p269)."}
    ],
    "prev_ch24_aapd_beverages_sugar": [
        {"q": "Juice before 1 year?", "a": "None (AAPD Diet p2)."},
        {"q": "Daily added sugar limit for a child?", "a": "Under 25 g, about 6 teaspoons (AAPD Diet p3)."},
        {"q": "Sugar in a 12 oz soda?", "a": "About 10 teaspoons (AAPD Diet p3)."}
    ],
    "prev_ch29_environment_foods_metabolism": [
        {"q": "Plasma half-life of fluoride?", "a": "4 to 10 hours (TPD p326)."},
        {"q": "Dental tissue with the most fluoride?", "a": "Cementum, 4500 ppm (TPD p326)."},
        {"q": "Water with the highest fluoride?", "a": "Lake Nakuru, Kenya, 2800 ppm (TPD p324)."}
    ],
    "prev_ch29_history_milestone_studies": [
        {"q": "Who did the Shoe Leather Survey?", "a": "H Trendley Dean: 1197 sent, 632 replies, 97 localities (TPD p327)."},
        {"q": "Who measured 13.7 ppm in Bauxite?", "a": "Churchill, 1931 (TPD p327)."},
        {"q": "First city to fluoridate its water?", "a": "Grand Rapids, 25 January 1945 (TPD p329)."}
    ],
    "prev_ch29_mechanism_of_action": [
        {"q": "What is the void theory?", "a": "Fluoride fills the gap left by a missing hydroxyl and steadies the crystal (TPD p329)."},
        {"q": "Enzyme inhibited by fluoride?", "a": "Enolase (TPD p329)."},
        {"q": "Form that enters bacteria?", "a": "HF (TOP p251)."}
    ],
    "prev_ch29_water_school_fluoridation": [
        {"q": "Galagan and Vermillion formula?", "a": "ppm F = 0.34/E; E = -0.038 + 0.0062 x t (TPD p331)."},
        {"q": "Fluoride level in school water?", "a": "4.5 times normal (TPD p332)."},
        {"q": "What is the halo effect?", "a": "Benefit carried by drinks bottled in fluoridated areas (TOP p258)."}
    ],
    "prev_ch29_salt_milk_supplements": [
        {"q": "Who introduced salt and milk fluoridation?", "a": "Wespi 1955 and Ziegler 1956 (TPD p332)."},
        {"q": "Supplement doses below 0.3 ppm?", "a": "0.25, 0.50 and 1.00 mg (TPD p333)."},
        {"q": "When is no supplement needed?", "a": "Before 6 months, or above 0.6 ppm (TPD p333)."}
    ],
    "prev_ch29_topical_naf_snf2_apf": [
        {"q": "Knutson's technique?", "a": "2 percent NaF, 4 weekly applications at 3, 7, 11 and 13 years (TPD p333)."},
        {"q": "What is choking off?", "a": "The first CaF2 layer blocks further fluoride (TPD p334)."},
        {"q": "pH of APF solution?", "a": "3.0 (TPD p335)."}
    ],
    "prev_ch29_varnish_foam_sdf": [
        {"q": "Fluoride in Duraphat and Fluor Protector?", "a": "22,600 and 7000 ppm (TPD p336)."},
        {"q": "Why no cotton rolls with varnish?", "a": "It sticks to cotton (TPD p337)."},
        {"q": "Main drawback of SDF?", "a": "Permanent black staining of the lesion (AAPD Guideline, SDF p5)."}
    ],
    "prev_ch29_self_applied_slow_release": [
        {"q": "MFP in toothpaste?", "a": "0.76 percent, 0.1 percent F (TPD p338)."},
        {"q": "Weekly school rinse?", "a": "0.2 percent NaF, 900 ppm (TOP p267)."},
        {"q": "Longest-acting device?", "a": "Fluoride glass, up to 2 years (TPD p345)."}
    ],
    "prev_ch29_toxicity_fluorosis": [
        {"q": "Safe, toxic and lethal doses?", "a": "8-16, 16-32, 32-64 mg/kg (TPD p339)."},
        {"q": "Above 15 mg/kg?", "a": "Hospital, cardiac monitoring, slow 10 percent calcium gluconate (TPD p339)."},
        {"q": "Dean's score for questionable fluorosis?", "a": "0.5 (TPD p341)."}
    ],
    "prev_ch29_defluoridation_nalgonda": [
        {"q": "Three Nalgonda chemicals?", "a": "Lime, bleaching powder, alum, in order (TPD p343)."},
        {"q": "Who gave the technique?", "a": "Nawalakhe, 1974 (TPD p343)."},
        {"q": "What is Defluoron-2?", "a": "Sulphonated coal on the aluminum cycle, 1968 (TPD p343)."}
    ],
    "prev_ch29_methods_horizon_vaccine": [
        {"q": "Main antibody in saliva?", "a": "Secretory IgA (TOP p276)."},
        {"q": "Drawback of passive immunization?", "a": "Temporary; repeated applications (TOP p277)."},
        {"q": "Which gum gave the highest plaque pH?", "a": "Urea (TOP p275)."}
    ],
    "prev_ch26_morphology_fissure_caries_history": [
        {"q": "Define a fissure.", "a": "Deep clefts between adjoining cusps (TPD p280)."},
        {"q": "Commonest fissure type?", "a": "V type, 34 percent (TPD p281)."},
        {"q": "First commercial sealant?", "a": "Nuva-Seal, 1971 (TPD p281)."}
    ],
    "prev_ch26_types_properties_products": [
        {"q": "Four generations?", "a": "UV light, self cure, visible light, fluoride releasing (TPD p282-284)."},
        {"q": "Who gave the requisites of a sealant?", "a": "Brauer, 1978 (TPD p284)."},
        {"q": "pH at which ACP is released?", "a": "5.9 (TPD p292)."}
    ],
    "prev_ch26_case_selection_sealant_cycle": [
        {"q": "Age for sealing first permanent molars?", "a": "6-7 years (TOP p242)."},
        {"q": "Which Simonsen group is sealed?", "a": "Group 2, moderate risk (TOP p242)."},
        {"q": "Longest recall for a high-risk child?", "a": "12 months (TPD p285)."}
    ],
    "prev_ch26_acid_etching_technique": [
        {"q": "Etching time?", "a": "Primary 30 s, permanent 20 s (TPD p287)."},
        {"q": "Depth of the three etched zones?", "a": "10, 20 and 20 microns (TPD p287)."},
        {"q": "Saliva touches etched enamel?", "a": "Re-etch for 10 seconds (TPD p288)."}
    ],
    "prev_ch26_retention_cost_safety_evidence": [
        {"q": "Complete retention at 15 years?", "a": "27.6 percent (TPD p289)."},
        {"q": "Cost ratio of unsealed to sealed?", "a": "1.64 over 10 years (TPD p290)."},
        {"q": "Reduction in occlusal caries?", "a": "76 percent at 2-3 years (AAPD Guideline p5)."}
    ],
    "caries_ch43_principle_caridex": [
        {"q": "First chemomechanical agent?", "a": "GK-101 (TPD p533)."},
        {"q": "Caridex is also called?", "a": "GK-101E (TPD p525)."},
        {"q": "FDA approval of Caridex?", "a": "1984 (TPD p525)."}
    ],
    "caries_ch43_carisolv": [
        {"q": "Amino acids of Carisolv?", "a": "Glutamic acid, leucine, lysine (TPD p526)."},
        {"q": "Waiting time?", "a": "At least 30 seconds (TPD p530)."},
        {"q": "Volume needed?", "a": "0.2-1.0 mL (TPD p531)."}
    ],
    "caries_ch43_papain_gel": [
        {"q": "Where was Papacarie developed?", "a": "Brazil, 2003 (TPD p531)."},
        {"q": "Work time of the gel?", "a": "30 to 40 seconds (TPD p532)."},
        {"q": "Sign that caries is gone?", "a": "Vitreous cavity (TPD p532)."}
    ],
    "caries_ch42_definition_clinical_features": [
        {"q": "New lesions per year in rampant caries?", "a": "More than 5 (TPD p520)."},
        {"q": "Who defined it in 1945?", "a": "Massler (TPD p520)."},
        {"q": "Lower incisors in rampant caries?", "a": "Affected (TOP p214)."}
    ],
    "caries_ch42_treatment_prevention": [
        {"q": "Diet record length?", "a": "3 consecutive days (TPD p521)."},
        {"q": "APF schedule?", "a": "1.23 percent F, four times a year (TPD p522)."},
        {"q": "Weaning period for the bottle?", "a": "2 or 3 weeks (TPD p521)."}
    ],
    "caries_ch41_definition_classification_stages": [
        {"q": "Age limit in the AAPD definition of ECC?", "a": "71 months or younger (TPD p510)."},
        {"q": "Which type spares lower incisors?", "a": "Type II (TPD p509)."},
        {"q": "Age of the traumatic stage?", "a": "36-48 months (TPD p510)."}
    ],
    "caries_ch41_primary_risk_factors": [
        {"q": "Infant infection at maternal 10^5 CFU?", "a": "52 percent (TPD p512)."},
        {"q": "Slowest glucose clearance?", "a": "Labial of maxillary incisors (TPD p513)."},
        {"q": "Protective milk protein?", "a": "Casein (TPD p513)."}
    ],
    "caries_ch41_secondary_risk_factors": [
        {"q": "Most susceptible time for a tooth?", "a": "Immediately after eruption (TPD p514)."},
        {"q": "Source of oral IgG?", "a": "Serum and crevicular fluid (TPD p514)."},
        {"q": "Low birth weight?", "a": "Under 2500 g (TOP p212)."}
    ],
    "caries_ch41_prevention_barriers": [
        {"q": "RAPIDD items?", "a": "38, on a five-point scale (TPD p515)."},
        {"q": "Dental home by?", "a": "12 months (AAPD p2)."},
        {"q": "Smear of toothpaste carries?", "a": "About 0.1 mg fluoride (AAPD p2)."}
    ],
    "caries_ch41_management": [
        {"q": "Second visit timing?", "a": "One week after the first (TOP p213)."},
        {"q": "Recall interval?", "a": "Every 3 months (TOP p213)."},
        {"q": "When in doubt today?", "a": "Seal, repair or remineralize (TOP p738)."}
    ],
    "caries_ch40_classification_conventional": [
        {"q": "Accuracy of visual examination?", "a": "25 to 50 percent (TPD p499)."},
        {"q": "Floss sign of proximal caries?", "a": "Resistance on withdrawal and torn fibers (TPD p500)."},
        {"q": "Dye application time?", "a": "About 10 seconds (TPD p501)."}
    ],
    "caries_ch40_advanced_radiography": [
        {"q": "DSR above zero?", "a": "Caries progression (TPD p502)."},
        {"q": "Radiographs per TACT image?", "a": "Eight (TPD p506)."},
        {"q": "Risk with phosphor screens?", "a": "Cross infection (TPD p506)."}
    ],
    "caries_ch40_light_laser_fluorescence": [
        {"q": "DIAGNOdent wavelength?", "a": "655 nm (TPD p503)."},
        {"q": "DIAGNOdent above 18.01?", "a": "Inner half of dentin (TPD p504)."},
        {"q": "QLF in demineralization?", "a": "Autofluorescence is reduced (TPD p503)."}
    ],
    "caries_ch40_electrical_ultrasonic_other": [
        {"q": "Caries meter yellow?", "a": "250-600 K, enamel caries, observe (TPD p504)."},
        {"q": "CarieScan accuracy?", "a": "92.5 percent sensitivity and specificity (TPD p505)."},
        {"q": "Method for lesion activity?", "a": "Infrared thermography, Kaneko 1999 (TPD p506)."}
    ],
    "caries_ch39_etiology_risk_factors": [
        {"q": "Fourth factor of the tetralogy?", "a": "Time, Newbrun 1982 (TOP p194)."},
        {"q": "First window of infectivity?", "a": "7-24 months (TOP p196)."},
        {"q": "pH at which fluorapatite also dissolves?", "a": "4.5 and below (TOP p194)."}
    ],
    "caries_ch39_risk_definitions_high_risk": [
        {"q": "Risk assessment versus activity test?", "a": "Future caries versus present disease state (TPD p490)."},
        {"q": "Sugar exposures in a high risk child?", "a": "Solid over 3, liquid over 5 (TOP p200)."},
        {"q": "Most susceptible primary tooth?", "a": "Second molar (TOP p201)."}
    ],
    "caries_ch39_microbial_tests": [
        {"q": "Strip Mutans incubation?", "a": "48 hours at 35-37 C (TPD p492)."},
        {"q": "Who introduced the lactobacillus count?", "a": "Hadley, 1933 (TPD p493)."},
        {"q": "High lactobacillus count?", "a": "More than 10,000 per mL (TPD p493)."}
    ],
    "caries_ch39_activity_tests_buffer": [
        {"q": "Snyder indicator?", "a": "Bromcresol green (TPD p493)."},
        {"q": "Test for an uncooperative child?", "a": "Swab test, Grainger 1965 (TPD p494)."},
        {"q": "Dentobuff blue?", "a": "Normal buffer capacity (TPD p495)."}
    ],
    "caries_ch39_cariogram": [
        {"q": "Green sector?", "a": "Chance of avoiding caries (TPD p495)."},
        {"q": "Light blue sector?", "a": "Fluoride program, saliva secretion, buffer capacity (TPD p496)."},
        {"q": "Developer?", "a": "Douglas Bratthall, 1997 (TPD p495)."}
    ],
    "caries_ch39_cat_aapd_pathways": [
        {"q": "Decay-free period for low risk?", "a": "24 months (TPD p497)."},
        {"q": "Recall in high risk?", "a": "3 months (AAPD p4)."},
        {"q": "Does CAT diagnose?", "a": "No (TPD p497)."}
    ],
    "caries_ch38_definition_classification": [
        {"q": "Which definition calls caries irreversible?", "a": "Shafer, 1993 (TPD p466)."},
        {"q": "Fluoride bombs?", "a": "Occult caries masked by intact fissure enamel (TOP p186)."},
        {"q": "Depth dividing Billings grades 2 and 3?", "a": "0.50 mm (TOP p187)."}
    ],
    "caries_ch38_epidemiology_decline": [
        {"q": "Highest rated factor in the decline?", "a": "Fluoride toothpastes, 95 (TPD p487)."},
        {"q": "DMFT at 15-16 years in India?", "a": "About 4 rural, 5 urban (TOP p191)."},
        {"q": "First national survey planned?", "a": "1984, Indian Dental Association (TOP p191)."}
    ],
    "caries_ch38_theories": [
        {"q": "Chemical theory?", "a": "Robertson, 1835 (TPD p469)."},
        {"q": "Miller's two stages?", "a": "Decalcification, then dissolution of the softened residue (TPD p470)."},
        {"q": "Proteolysis-chelation?", "a": "Schatz et al, 1955 (TPD p470)."}
    ],
    "caries_ch38_current_concept_stephan": [
        {"q": "Critical pH of enamel?", "a": "About 5.5 (TPD p472)."},
        {"q": "Recovery time of plaque pH?", "a": "30 to 60 minutes (TPD p472)."},
        {"q": "Orland's germ-free rats?", "a": "22 of 22 caries free; 38 of 39 controls carious (TPD p471)."}
    ],
    "caries_ch38_histopathology": [
        {"q": "Pore volume of the dark zone?", "a": "2 to 4 percent (TPD p474)."},
        {"q": "Which enamel zone is the advancing front?", "a": "Translucent zone (TPD p473)."},
        {"q": "Zone 4 of dentinal caries?", "a": "Dentinal sclerosis (TPD p475)."}
    ],
    "caries_ch38_saliva": [
        {"q": "Unstimulated salivary flow?", "a": "About 0.3 mL/min (TPD p475)."},
        {"q": "Statherin?", "a": "43 amino acids, molecular weight 5,380; prevents precipitation (TPD p476)."},
        {"q": "Main salivary buffer?", "a": "Bicarbonate (TPD p477)."}
    ],
    "caries_ch38_diet_studies": [
        {"q": "Hopewood DMF?", "a": "1.6 against 10.7 in NSW (TPD p478)."},
        {"q": "Vipeholm's worst sugar habit?", "a": "Retentive sugar between meals (TPD p479)."},
        {"q": "Enzyme lacking in HFI?", "a": "Fructose-1-phosphate aldolase (TPD p479)."}
    ],
    "caries_ch38_sugar_substitutes": [
        {"q": "Oldest artificial sweetener?", "a": "Saccharin (TPD p480)."},
        {"q": "Sweetness of sorbitol?", "a": "Half of sucrose (TPD p480)."},
        {"q": "Sweetness of neotame?", "a": "6000 to 9000 times sucrose (TPD p480-481)."}
    ],
    "caries_ch38_vaccine_replacement": [
        {"q": "Three vaccine targets?", "a": "Adhesins, GTF, glucan binding proteins (TPD p482)."},
        {"q": "Bacteriocin of the effector strain?", "a": "Mutacin 1140 (TPD p486)."},
        {"q": "Protection by plant S-IgA?", "a": "At least 4 months (TPD p484)."}
    ],
    "behav_ch23_dentally_handicapped_shcn": [
        {"q": "Three effects that make a person dentally handicapped?", "a": "Restricts diet, delays or alters growth, inhibits a major life activity (TPD p255)."},
        {"q": "Who gave five reasons for inadequate care?", "a": "Plummer (TPD p255)."},
        {"q": "Next step if stabilization fails?", "a": "Sedation or general anesthesia (TPD p258)."}
    ],
    "behav_ch23_mental_retardation_cerebral_palsy": [
        {"q": "Best time for a child with mental retardation?", "a": "Early in the day, short appointment (TPD p256)."},
        {"q": "Transfer from the wheelchair if no preference?", "a": "Two person lift (TPD p256)."},
        {"q": "Two reflexes to guard against in cerebral palsy?", "a": "Startle and gag (TPD p256)."}
    ],
    "behav_ch23_autism_vision_hearing": [
        {"q": "Rewards in autism?", "a": "Sweet foods early, social rewards later (TPD p256)."},
        {"q": "Blindness limits?", "a": "20/200 in the better eye with lenses; field 20 degrees (TPD p256)."},
        {"q": "What is done before the handpiece runs in a deaf child?", "a": "Adjust the hearing aid (TPD p257)."}
    ],
    "behav_ch23_adolescent_changes": [
        {"q": "When do third molars erupt and complete?", "a": "17 to 21 years; roots as late as 25 (TOP p176-177)."},
        {"q": "What does erosion suggest in an adolescent?", "a": "Bulimia (TOP p181)."},
        {"q": "Medical limits of adolescence?", "a": "Secondary sex characters to cessation of somatic growth (TOP p175)."}
    ],
    "behav_ch23_adolescent_psychology": [
        {"q": "Five personality types?", "a": "Self-directed, adaptive, submissive, defiant, unadjusted (TOP p178-179)."},
        {"q": "Disorder specific to adolescence?", "a": "Acute identity confusion (TOP p178)."},
        {"q": "Three sub-stages?", "a": "Early, middle, late (TOP p180)."}
    ],
    "behav_ch22_definitions_guidelines": [
        {"q": "Fasting for clear liquids, breast milk and formula?", "a": "2, 4 and 6 hours (TPD p239)."},
        {"q": "Expand SOAPME.", "a": "Suction, oxygen, airway, pharmacy, monitors, special equipment (TPD p239)."},
        {"q": "Who gave the objectives of relative analgesia?", "a": "Benett, 1978 (TOP p164)."}
    ],
    "behav_ch22_routes_sedation": [
        {"q": "Recommended route in pediatric dentistry?", "a": "Inhalation (TPD p241)."},
        {"q": "IM site in small children?", "a": "Anterior thigh, vastus lateralis (TPD p242)."},
        {"q": "Onset of IV sedation?", "a": "Within 30 seconds (TPD p243)."}
    ],
    "behav_ch22_nitrous_oxide": [
        {"q": "Working concentration of nitrous oxide?", "a": "30% with 70% oxygen (TPD p253)."},
        {"q": "Concentrations of planes I to IV?", "a": "5-25, 25-45, 45-65, beyond 65-85% (TOP p165-166)."},
        {"q": "How is diffusion hypoxia prevented?", "a": "Oxygen for 3 to 5 minutes at the end (TPD p245)."}
    ],
    "behav_ch22_sedative_drugs": [
        {"q": "Midazolam doses?", "a": "Oral 0.5-0.75, intranasal 0.2-0.4, rectal 0.3-0.4 mg/kg (TPD p247-248)."},
        {"q": "Chloral hydrate dose?", "a": "50 mg/kg, range 40-60 (TPD p248)."},
        {"q": "What is dissociative anesthesia?", "a": "Dissociation of cortical and limbic systems by ketamine (TPD p249)."}
    ],
    "behav_ch22_reversal_complications": [
        {"q": "Flumazenil dose?", "a": "0.01 mg/kg, repeated up to 4 times (TPD p249)."},
        {"q": "Naloxone dose in children?", "a": "0.1 mg/kg under 20 kg; 2 mg over 20 kg (TPD p249)."},
        {"q": "Commonest complication of moderate sedation?", "a": "Airway obstruction (TPD p249)."}
    ],
    "behav_ch22_general_anesthesia": [
        {"q": "Atropine premedication dose?", "a": "0.02 mg/kg IV at anesthesia or IM 30 minutes before (TOP p170)."},
        {"q": "Expand STATICS.", "a": "Scope, tube, airway, tape, introducer, connector, suction (TOP p171)."},
        {"q": "Absolute contraindications of thiopental?", "a": "Respiratory obstruction, shock, severe asthma, porphyria (TOP p172)."}
    ],
    "behav_ch21_definitions_word_pictures": [
        {"q": "Attention span at 2, 3, 4 and 5 years?", "a": "1-5, 4-8, 8-12 and 12-28 minutes (TPD p215-216)."},
        {"q": "Who defined behavior management and when?", "a": "Wright, 1975 (TPD p215; TOP p153)."},
        {"q": "Who gave the objectives of behavior management?", "a": "Snowder, 1980 (TPD p215)."}
    ],
    "behav_ch21_factors_dentist_role": [
        {"q": "Jenks' six categories (1964)?", "a": "Data gathering and observation, structuring, externalization, empathy and support, flexible authority, education and training (TOP p149)."},
        {"q": "Effect of an older sibling?", "a": "Little at 3, most noticeable at 4, none at 5 years (TOP p150)."},
        {"q": "Ideal appointment for a young child?", "a": "Early morning, less than 30 minutes (TOP p148)."}
    ],
    "behav_ch21_maternal_influence": [
        {"q": "Child of an authoritarian mother?", "a": "Evasive and dawdling (TOP p151)."},
        {"q": "Two axes of the mother-child relationship?", "a": "Autonomy versus control, hostility versus love (TPD p218)."},
        {"q": "Age helped by the mother's presence?", "a": "42 to 49 months, Frankl (TPD p220)."}
    ],
    "behav_ch21_classification_behaviour": [
        {"q": "Frankl's four ratings?", "a": "Definitely negative, negative, positive, definitely positive - 1962 (TPD p220-221)."},
        {"q": "Wilson's four types (1933)?", "a": "Normal or bold, tasteful or timid, hysterical or rebellious, nervous or fearful (TOP p146)."},
        {"q": "What does stoic behavior suggest?", "a": "Physical abuse (TPD p222; TOP p148)."}
    ],
    "behav_ch21_communication_tsd": [
        {"q": "Who gave tell-show-do?", "a": "Addleston, 1959 (TPD p223; TOP p155)."},
        {"q": "Euphemism for rubber dam and matrix?", "a": "Raincoat; fence for filling (TPD p223)."},
        {"q": "Who defined reframing?", "a": "Benjamin Peretz, 1999 (TOP p154)."}
    ],
    "behav_ch21_behaviour_modification": [
        {"q": "Howitt and Stricker hierarchy?", "a": "Injection, dental environment, drill, rubber dam, hand instruments, prophylaxis (TPD p225)."},
        {"q": "Time-out versus negative reinforcement?", "a": "Pleasant stimulus withdrawn versus unpleasant stimulus withdrawn (TPD p226)."},
        {"q": "Types of models?", "a": "Mastery and coping (TPD p225)."}
    ],
    "behav_ch21_distraction_coping_hypnosis": [
        {"q": "What is audio analgesia?", "a": "White noise - Gardner, Licklider 1959 (TOP p157)."},
        {"q": "Who first suggested hypnosis?", "a": "Franz A Mesmer, 1773 (TPD p229)."},
        {"q": "Age for drawings and for poetry?", "a": "3 to 5 years; above 7 years (TPD p229)."}
    ],
    "behav_ch21_voice_control_home_restraint": [
        {"q": "HOME age and duration?", "a": "3-6 years; not more than 20-30 seconds (TOP p159)."},
        {"q": "HOMAR?", "a": "Nostrils pinched for 15 seconds; Belanger 1993 advised avoiding it (TOP p159)."},
        {"q": "Active versus passive restraint?", "a": "Without versus with a restraining device (TOP p159)."}
    ],
    "behav_ch20_self_report_scales": [
        {"q": "DAS scoring bands?", "a": "a-e scored 1-5, total 20; 9-12 moderate, 13-14 high, 15-20 severe or phobia (TPD p208)."},
        {"q": "MDAS range and cut off?", "a": "5-25; 19 or above highly anxious, possibly phobic (Humphris 1995, TPD p210)."},
        {"q": "CFSS-DS range and clinical cut off?", "a": "15-75; 38 or more (Cuthbert and Melamed, TPD p209)."}
    ],
    "behav_ch20_observational_picture_scales": [
        {"q": "Venham's two scales?", "a": "Anxiety rating scale and uncooperative behavior rating scale, each 0-5 (Venham et al 1980, TPD p212)."},
        {"q": "Faces indicating high anxiety on FIS?", "a": "Faces four and five (TPD p212)."},
        {"q": "Three subtests of the CDFP (Klingberg 1994)?", "a": "Dental setting pictures, pointing pictures, sentence completion task (TOP p144)."}
    ],
    "behav_ch19_emotions": [
        {"q": "Emotion present at birth?", "a": "Distress or cry (TOP p137)."},
        {"q": "Four types of cry (Elsbach 1963)?", "a": "Obstinate, frightened, hurt, compensatory (TOP p137-138)."},
        {"q": "How does a two-year-old express anger?", "a": "Attacks other children with an intention to hurt (TOP p138)."}
    ],
    "behav_ch19_fear_anxiety_phobia": [
        {"q": "Fear vs anxiety vs worry vs phobia?", "a": "Known danger; unknown anticipated stimuli; thinking about a known stimulus; anxiety about a specific thing (TPD p200)."},
        {"q": "Define dental anxiety.", "a": "A state of apprehension that something dreadful is going to happen in relation to dental treatment, coupled with a sense of losing control (TPD p200)."},
        {"q": "Objective vs subjective fear?", "a": "Direct sense-organ stimulation, generally not parental vs suggested by others without personal experience (TPD p202)."}
    ],
    "behav_ch19_dental_fear": [
        {"q": "Five factors of dental fear?", "a": "Pain or its anticipation, betrayal, loss of control, the unknown, intrusion (TPD p202-204)."},
        {"q": "Prevalence of dental fear in children?", "a": "5-20 percent across countries (TPD p204); 3-21 percent (TOP p139)."},
        {"q": "Steps of the reality approach?", "a": "Grant reality of symptoms; explore thoroughly; positive assurance; admit not knowing all answers; search for psychological treatment (TPD p204-205)."}
    ],
    "behav_ch18_definitions_theories": [
        {"q": "Define child psychology.", "a": "The science that deals with the mental power or an interaction through (TPD) / between (TOP) the conscious and subconscious element in a child (TPD p182; TOP p128)."},
        {"q": "Define behaviour management (Wright 1975).", "a": "The means by which the dental health team effectively and efficiently performs treatment for a child and simultaneously instills a positive dental attitude in the child (TOP p128)."},
        {"q": "Two groups of child psychology theories?", "a": "Psychodynamic (Freud, Piaget, Erikson) and learning / behavioural (Pavlov, Skinner, Maslow, Bandura) (TPD p183)."}
    ],
    "behav_ch18_freud": [
        {"q": "Psychic triad and governing principles?", "a": "Id - pleasure; ego - reality; superego - conscience (TPD p185)."},
        {"q": "Freud's stages with TPD ages?", "a": "Oral 0-1.5, anal 1.5-3, urethral 3-4, phallic 4-5, latency 5-puberty, genital puberty on (TPD p185-187)."},
        {"q": "Symptoms of oral fixation?", "a": "Smoking, nail biting, drinking, sarcasm (TPD p185)."}
    ],
    "behav_ch18_erikson": [
        {"q": "Erikson's first four crises?", "a": "Trust vs mistrust, autonomy vs doubt, initiative vs guilt, industry vs inferiority (TPD p188-189)."},
        {"q": "Stage of the first dental visit?", "a": "Initiative vs guilt - exploratory visit with little work (TPD p189)."},
        {"q": "Adolescent rule for orthodontics?", "a": "Treat if the child wants it; done for him, not to him (TPD p190)."}
    ],
    "behav_ch18_piaget": [
        {"q": "Piaget's stages (TPD)?", "a": "Sensorimotor 0-2, preoperational 2-7, concrete 7-11, formal beyond 11 (TPD p192)."},
        {"q": "Assimilation vs accommodation?", "a": "Fitting new information into existing schemas vs altering schemas (TPD p191-192)."},
        {"q": "Three areas of focus in the preoperational stage?", "a": "Constructivism, cognitive equilibrium, animism (TPD p193)."}
    ],
    "behav_ch18_learning_theories": [
        {"q": "Principles of classical conditioning?", "a": "Acquisition, generalization, extinction, discrimination (TPD p195)."},
        {"q": "Four types of operant conditioning?", "a": "Positive reinforcement, negative reinforcement, omission (time out), punishment (TPD p196)."},
        {"q": "Processes of modeling (Bandura)?", "a": "Attentional, retention, motoric reproduction, reinforcement and motivation (TPD p197)."}
    ],
    "behav_ch18_maslow_mahler": [
        {"q": "Maslow's five levels?", "a": "Physiologic, safety, love and belonging, esteem, self-actualization (TPD p197-198)."},
        {"q": "Mahler's separation-individualisation subphases?", "a": "Differentiation 5-10, practicing 10-16, rapprochement 16-24, consolidation 24-36 months (TOP p132-133)."},
        {"q": "Characteristic anxiety of differentiation?", "a": "Stranger anxiety (TOP p133)."}
    ],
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
    "surg_ch63_classification_etiology": [
        {"q": "Prevalence of dental trauma in primary and permanent teeth?", "a": "11-30 percent and 5-29 percent (TPD p737); 6-29 percent permanent (TOP p499)."},
        {"q": "Hallet's four factors (1954)?", "a": "Energy of impact, resilience, shape and direction of the impacting object or force (TPD p737)."},
        {"q": "Ellis and Davey Class IV and IX?", "a": "IV: traumatized tooth that becomes nonvital; IX: traumatic injuries of primary teeth (TPD p740)."},
        {"q": "Four groups of Andreasen (1981)?", "a": "Hard dental tissues and pulp; periodontal tissues; supporting bone; gingiva and oral mucosa (TPD p744)."},
        {"q": "Most commonly injured tooth?", "a": "Upper central incisor, 37 percent (TPD p737)."}
    ],
    "surg_ch63_examination_diagnosis": [
        {"q": "Signs of cerebral involvement?", "a": "Amnesia, unconsciousness, drowsiness, vomiting or headache (TPD p746)."},
        {"q": "Metallic versus dull percussion sound?", "a": "Metallic: locked in bone; dull: subluxation or extrusive luxation (TPD p746)."},
        {"q": "Laser Doppler and pulse oximetry for pulp - who?", "a": "Gazelius et al 1986; Curt Goho 1999 (TOP p514)."},
        {"q": "IADT radiographic series?", "a": "Three parallel periapicals (midline, right lateral, left lateral), one maxillary occlusal, one lower incisor periapical (IADT 1, p2)."},
        {"q": "Review schedule after trauma (TOP)?", "a": "1 month, 3 months, then every 6 months for at least 2 years (TOP p529)."}
    ],
    "surg_ch63_crown_root_fractures": [
        {"q": "Pulp capping criterion after complicated crown fracture (TPD)?", "a": "Small exposure exposed not more than 4 to 5 minutes; beyond 5 minutes pulpotomy / RCT (TPD p748)."},
        {"q": "TOP criteria for pulp capping?", "a": "Exposure less than 1 mm, not over 24 hours, minimal hemorrhage (TOP p520)."},
        {"q": "Tubules per square mm of dentin?", "a": "20,000 to 45,000 (TOP p519)."},
        {"q": "Root fracture splinting?", "a": "TPD rigid 2-3 months; IADT flexible 4 weeks, cervical up to 4 months (TPD p751; IADT 1, Table 7)."},
        {"q": "Vertical root fracture other name and treatment?", "a": "Cracked tooth syndrome; extraction (single root) or hemisection (multi-rooted) (TPD p752)."}
    ],
    "surg_ch63_luxation_injuries": [
        {"q": "Define subluxation.", "a": "Injury to supporting structures with abnormal loosening but without clinically or radiographically demonstrable displacement (TPD p752)."},
        {"q": "Radiograph of intrusion versus lateral luxation?", "a": "Intrusion: apical PDL obliterated; lateral: PDL widened one side, lamina dura crushed other side (TPD p753, p756)."},
        {"q": "Minor intrusion (1-2 mm) management?", "a": "Wait up to 3 months for spontaneous eruption (TPD p753)."},
        {"q": "Splint periods: extrusion and lateral luxation (TPD)?", "a": "Extrusion 2-3 weeks; lateral 2 weeks, 6-8 weeks with marginal bone breakdown (TPD p754, p756)."},
        {"q": "IADT intrusion of mature tooth 3-7 mm?", "a": "Reposition surgically (preferably) or orthodontically; RCT at 2 weeks (IADT 1, Table 13)."}
    ],
    "surg_ch63_avulsion_reimplantation": [
        {"q": "Avulsion prognosis figures?", "a": "Survival 51-89%, PDL healing 9-50%, pulp healing 4-15% (TPD p757)."},
        {"q": "Root preparation when dry more than 60 minutes?", "a": "Citric acid 5 min, 2% stannous fluoride 5 min, doxycycline 5 min; extraoral RCT (TPD p759)."},
        {"q": "HBSS pH, osmolality, shelf life?", "a": "pH 7.2, 320 mOsm/kg, 2 years; Save-A-Tooth (TPD p761)."},
        {"q": "IADT storage order?", "a": "Milk, HBSS, saliva, saline; water better than drying (IADT 2, p2)."},
        {"q": "Four healing reactions?", "a": "Normal PDL, surface resorption, replacement resorption (ankylosis), inflammatory resorption (TPD p762-763)."}
    ],
    "surg_ch63_splinting": [
        {"q": "Define a splint.", "a": "A rigid or flexible device that maintains in position a displaced or movable part; also keeps in place and protects an injured part (TPD p764)."},
        {"q": "Etching for a composite splint?", "a": "Middle 1/3rd of the crown, 37% phosphoric acid, 30 seconds (TPD p765)."},
        {"q": "Classifications of splints?", "a": "Ross, Wiesgold and Wright (1968); Grant (1988) (TPD p764)."},
        {"q": "SVED splint?", "a": "Removable acrylic splint over the occlusal / incisal surface (TOP p528)."},
        {"q": "IADT flexible splint material?", "a": "Stainless steel wire up to 0.4 mm or nylon 0.13-0.25 mm (IADT 2, p5)."}
    ],
    "surg_ch63_primary_dentition_trauma": [
        {"q": "Primary intrusion threshold (TPD)?", "a": "Less than three-quarters of crown intruded: allow re-eruption in 2-4 months; more may need extraction (TPD p766)."},
        {"q": "Why not replant avulsed primary teeth?", "a": "Necrosis, infection, damage to the successor; above all aspiration risk (TPD p767; IADT 3, p13)."},
        {"q": "Effects on successor and frequencies?", "a": "Discoloration 23%, with circular hypoplasia 12%, root arrest 2%; dilaceration, odontoma-like, root duplication (TPD p765-766)."},
        {"q": "Black versus yellow traumatized primary incisor?", "a": "Black: nonvital - pulpectomy; yellow: calcific - observe (TOP p530)."},
        {"q": "Primary prevention of dental injuries?", "a": "General safety measures, early treatment of large overjet, mouthguards (Welbury and Murray 1990, TOP p532)."}
    ],
    "surg_ch65_maxillofacial_evaluation": [
        {"q": "Incidence of facial fractures in children?", "a": "1.3-4.9 percent under 11 years, 4.1-9.2 percent under 16 years (TPD p780); 4-6 percent of all facial fractures (TOP p497)."},
        {"q": "Commonest mandibular fracture site in children?", "a": "Condyle, bilateral in about 20 percent; male:female 8:1 (TPD p781)."},
        {"q": "Shock signs and fluid bolus in a child?", "a": "Tachycardia, cool extremities, systolic BP below 70 mm Hg; 20 mL/kg warm crystalloid (TPD p783)."},
        {"q": "Intraosseous infusion site?", "a": "Proximal tibia under 5 years, distal tibia over 5 years (TOP p510)."},
        {"q": "Radiograph of choice for mandible fractures?", "a": "OPG; CT for TMJ, midface and NOE (TPD p782)."}
    ],
    "surg_ch65_soft_tissue_injuries": [
        {"q": "Define abrasion (TOP).", "a": "Friction injury peeling off superficial skin layers, leaving a raw, exposed or bleeding surface (TOP p498)."},
        {"q": "Most injured soft tissue site in children?", "a": "Chin, then lip; laceration the commonest type (TOP p499)."},
        {"q": "Basic principles of soft tissue management?", "a": "Debridement, hemostasis, contamination control, primary closure, drains, post-operative care (TOP p516-517)."},
        {"q": "When is secondary closure needed?", "a": "Infected wounds or more than five days after injury (TOP p517)."},
        {"q": "ABA minor burn in a child under 6?", "a": "First and second degree burns covering less than 10 percent BSA (TOP p517)."}
    ],
    "surg_ch65_mandibular_fractures": [
        {"q": "Fixation in a child under 2 years?", "a": "Acrylic open cap splint with two circumferential wires for 2-3 weeks (TPD p784)."},
        {"q": "Fixation at 5-8 years?", "a": "Gunning-type splints with occlusal blocks; circumferential and prenasal wires (TPD p784)."},
        {"q": "Condylar fracture features?", "a": "Shortened ramus, chin deviated to the affected side, open bite on the unaffected side (TPD p787)."},
        {"q": "Condylar fracture treatment in children?", "a": "Closed treatment; MMF 6-9 days only for extracapsular; exercise 3 months (TPD p787)."},
        {"q": "Reduction of anterior dislocation?", "a": "Thumbs on mandibular molars, press down and back until the condyle passes the eminence (TPD p791)."}
    ],
    "surg_ch65_midface_fractures": [
        {"q": "Le Fort I other names?", "a": "Guerin fracture, floating palate (TPD p787)."},
        {"q": "Le Fort III features?", "a": "Dish face, epistaxis and CSF rhinorrhea, mobile midface, airway obstruction (TPD p788-789)."},
        {"q": "Zygomatic arch view?", "a": "Submental (jug handle) view (TPD p790)."},
        {"q": "Orbital blowout radiographic sign?", "a": "Hanging tear drop sign; open trap door appearance (TPD p790)."},
        {"q": "Characteristic pediatric nasal fracture?", "a": "Open book fracture; drain septal hematoma with a number 11 blade (TPD p790-791)."}
    ],
}
