# Remodelers Guide - Project Memory

## Workflow Preferences
- **PRs**: Provide the PR link — the user will click it and handle the merge themselves
- **Pushes**: Same — just push and give the link, don't spend tokens retrying or automating merges
- **Memory**: Update this file each session with what was done so future sessions have context

## Working Style and Relationship
- **Iterative review**: User reviews output and gives feedback; Claude applies it in follow-up PRs. Expect multiple rounds per page — this is normal, not a failure
- **Red-flag pattern**: When Claude adds content that wasn't in the user's notes (researched specs, code citations, product details), wrap it in `<span style="color:red">` so the user can spot and approve it before it goes live. Remove flags once approved
- **Field guide workflow**: User provides raw notes or bullet points; Claude builds the full page to match site format. Claude fills gaps with research but flags everything added
- **No em-dashes**: User dislikes em-dashes. Use periods, semicolons, or conjunctions instead. This is a standing rule for all content
- **Small PRs preferred**: One logical change per PR. Don't bundle unrelated fixes
- **Always a new PR**: Every round of changes gets a fresh branch and PR, even when responding to feedback on a just-merged PR. Never push to an existing open PR after the user has reviewed it
- **No unsolicited cleanup**: Don't refactor, reorganize, or "improve" things the user didn't ask about. Stay in scope
- **Trust the user's field knowledge**: User is a working contractor. Don't hedge or over-explain trade basics. Flag code/spec details for review, not common practice
- **Concise responses**: Short answers. Don't recap what you just did at length — the PR diff speaks for itself

## Project Overview
- Static HTML site hosted on GitHub Pages at `jertyr.github.io/rem-guide`
- Construction/remodeling reference guide with ~48 HTML pages
- Single shared `styles.css` for all styling
- No build system or framework — plain HTML, CSS, and vanilla JS
- Migrated from AWS to GitHub Pages in PRs #1–6

## Architecture
- **Layout**: Fixed header + fixed sidebar nav + scrollable main content
- **Sidebar**: 280px wide, lists all pages as nav links. Each HTML file has its own copy of the full nav (no templating)
- **Mobile**: Sidebar hidden by default, slides in from left via hamburger button (`.mobile-nav-toggle`). Toggled with `.active` class. Backdrop overlay via large `box-shadow` spread on `.sidebar.active`
- **Breakpoint**: 768px for mobile layout
- **Active page**: `.active` class on the `<a>` + `.active-section` on parent `<li>` (only `.active` is styled)
- **JS**: Each HTML file has identical inline `<script>` for mobile nav toggle (no shared JS file)
- **Adding nav links**: Must update every HTML file; use a script to insert after a known nav item

## Key Files
- `styles.css` — All site styling including responsive/mobile rules
- `about.html` — Home page
- `index.html` — Entry point (redirects or mirrors home)
- `update-page.md` — Skill document for standardizing page rewrites

## CSS Variables (from `:root`)
- `--primary-color: #2C3E50` (deep slate blue)
- `--secondary-color: #E67E22` (burnt orange, used for CTAs/highlights)
- `--sidebar-bg: #F8F6F3` (warm off-white, desktop only — mobile overridden to #FFFFFF)
- `--active-bg: #E8F4F8` (light blue for active nav item)
- `--header-height: 58px`
- `--sidebar-width: 280px`

## Page Format (Standard Structure)
Pages follow a flexible but consistent format (see `update-page.md` for full skill):

1. **H1 Title** + 1–2 sentence intro paragraph (scope and context)
2. **Quick Reference** — bulleted key reminders for jobsite scanning
2a. **Client Heads Up** — what to tell the client before the trade shows up: disruptions, what to move, when they cannot be home, decisions that are due
2b. **What the (trade) Needs From You** — everything to hand the sub or supplier so they can price, order and show up ready without a site visit
3. **Prerequisites** — what needs to be done/on-site before this phase (used on some pages)
4. **Materials and Tools** — bulleted, nested by category (used on some pages)
5. **Process** — nested bullet lists, 2–3 levels deep, organized by phase
6. **Best Practices** — positive framing, preventing common mistakes
7. **Inspections** — code citations, what inspectors check
8. **Client Communication** — expectations, warranties, timing
9. **Resources** — links to checklists, order forms, external guides. Always the last section before the footer
10. **Footer** — Share/Print buttons + `Last revised: MM/DD/YYYY`

Not every page needs every section — content drives structure.

## Content Conventions
- **Audience**: Builders and remodelers across the US who already know the work (the 90% mark) and want the reminders that get them to 99%. Not a Dexter Builders document. General first, Michigan-specific only where it has to be
- **Purpose of every trade page**: let the builder be proactive and look like the expert to the client even when the sub does not. Reminders with a short why, not instruction
- **Writing style**: Bullet points over paragraphs, active voice, no filler
- **Evergreen rule (2026-11-25)**: do not print cure, re-entry, stay-off or lead times. They depend on the product and the installer and go stale. Say what matters (nobody home during spray foam, there is a clearance time before coming back) and tell the reader to ask their installer for the number
- **Checklist items**: Concise — just the device/item name, not verbose descriptions with specs
- **Code citations**: In parentheses — `(R905.1.2)`, `(IRC Table R602.3(1))`
- **Product names**: Use real names (James Hardie, LP SmartSide, Azek, Trex, etc.)
- **Checkbox format** (used on Pre-Trade Checklist): `☐` character + `list-style-type: none`
- **Images**: `<figure><img /></figure>` tags
- **Print styles**: Identical template in every page `<style>` tag (hides nav, sidebar, buttons, footer)
- **Share button**: Uses Web Share API; hidden if unavailable
- **Standalone checklists/references**: Not in sidebar nav — linked from parent page (e.g., `demolition-checklist.html`, `electrical-device-checklist.html`)

## Lessons Learned
- **`transform` breaks `position: fixed` children**: The sidebar uses `transform: translateX()` for slide-in. This makes the sidebar a containing block for `position: fixed` descendants (like `::before`), positioning them relative to the sidebar instead of the viewport. Fix: use `box-shadow: 0 0 0 9999px rgba(0,0,0,0.5)` instead of a `::before` pseudo-element for backdrop.
- **Process section structure**: Evolved through multiple iterations on the Windows page (narrative → ordered list → nested unordered lists). Settled on 2–3 level nested `<ul>` as the standard.
- **Complex pages need iterative refinement**: Siding & Trim took 7 PRs (#34–40) to finalize — initial rewrite, then fastener specs, resource links, and section reorganization in follow-ups. Budget for this.
- **Nav changes touch every file**: Adding a new nav link requires updating all 42+ HTML files. Use a script (Python or sed) to insert after a known anchor line. Always verify indentation matches each file.
- **Decks page had 9+ PRs**: Product tables, navigation, and share button fixes cascaded across sessions. Lesson: test new pages end-to-end before moving on.

## Project History (PR Summary)
- **PRs #1–6**: Migrated from AWS to GitHub Pages; streamlined nav, added breadcrumbs/checkboxes to resource files, redesigned stylesheet, added share/print buttons
- **PRs #7–8**: Framing page rewrite and checklist updates (blocking list, materials, terminology)
- **PRs #9–17**: Created Decks page with Trex product tables; multiple rounds of table refinement
- **PRs #18**: Framing checklist update (blockers→blocks, raised floors)
- **PRs #19–25**: Fixed navigation across all pages after Decks addition; fixed share button; mobile layout fixes (overlay sidebar, fixed button, full-width content)
- **PR #26**: Windows page rewrite per update-page skill
- **PRs #27–29**: Windows page iteration (process section structure evolution)
- **PR #30**: Exterior Doors page redesign to match Windows format
- **PRs #31–33**: Roofing page redesign; added update-page skill document; insurance notification tip
- **PRs #34–40**: Siding & Trim page (7 PRs: initial rewrite, tools/fasteners integration, external links, spec approvals); Gutters page rewrite; Pre-Trade converted to checkbox format
- **PR #41**: HVAC page rewrite per update-page skill
- **PRs #42–43**: HVAC combustion air section (IRC G2407), gas pipe sizing table corrections
- **PR #44**: Plumbing Rough Install page update
- **PRs #45–50**: Electrical Rough Install page + device checklist; mobile nav fix (white sidebar, box-shadow backdrop); nav update across all files
- **PRs #51–54**: Drywall, Insulation, Flooring, and Countertops pages created from field guide notes; nav links added across all files
- **PRs #55–63**: Insulation page — iterative approval of red-flagged researched content; timing clarification (rough building inspection, not all trade inspections); attic exception; zone 5/6 table updates; fiberglass R-value corrections; em-dashes removed
- **PRs #64–66**: Drywall page refinements — intro/quick reference/materials/prerequisites streamlined; coordination and stocking merged into process; em-dashes removed; flooring page tightened; countertops feedback applied
- **PR #67**: Insulation timing final pass
- **PRs #68–69**: Deck maintenance section added (composite + IPE/tropical hardwood); drywall process reordered (cleanup before prime); drywall order sheet added and linked from drywall page
- **PRs #70–75**: Exterior Door Order Form created (`exterior-door-order-form.html`); iterated on layout (2×2 bottom grid for Storm Door alignment), print whitespace fixes (notes-box, button paragraph, hr dividers), copyright credit line, casing/extension/shoe fields, label bold removed. Insulation attic ventilation section (R806) added.

## Work Log

### Session: 2026-02-09 — Fix mobile nav styling
- **Issue 1**: Mobile sidebar had gray (`#F8F6F3`) background — user wanted white
- **Issue 2**: `::before` backdrop overlay rendered incorrectly due to `transform` on sidebar creating a containing block — caused dark gray overlay on top portion of nav items
- **Fix**: Set `background: #FFFFFF` on mobile `.sidebar`; replaced `::before` backdrop with `box-shadow: 0 0 0 9999px rgba(0,0,0,0.5)` on `.sidebar.active`
- **Branch**: `claude/fix-mobile-nav-styling-gR5zk`

### Session: 2026-02-09 — Add Electrical Rough Install page
- **New page**: `electrical-rough-install.html` — matches format of HVAC and Plumbing pages
- **Content**: Quick reference, prerequisites, process (includes temp power/lighting step), room-by-room "What Needs Power?" checklist (concise item names only), inspections, best practices, client communication
- **Standalone reference**: `electrical-device-checklist.html` — printable device list by room, linked from the electrical rough page (not in nav, same pattern as other checklist pages)
- **Nav**: Added "Electrical" link to all 41 HTML files, positioned between Plumbing and Stairs
- **Style note**: User prefers concise checklist items (just the device/item name), not verbose descriptions with specs
- **Branch**: `claude/fix-mobile-nav-styling-gR5zk`

### Session: 2026-02-09 — Clean up Electrical Rough Install page
- **Removed**: Quick Reference section (redundant with Prerequisites)
- **Prerequisites cleanup**: Removed framing inspection note (doesn't happen before electrical), removed HVAC/plumbing coordination note, removed USB/dimmer selection notes
- **Process reorganization**: Moved temporary power/lighting to end of Process section (last step in typical workflow); removed spider box reference
- **Dedicated circuits**: Separated into code-required (with NEC citations) vs recommended; fixed items that don't actually require dedicated circuits
- **Inspections**: Removed "schedule early" reminder
- **Branch**: `claude/cleanup-electrical-rough-l3eCO`

### Session: 2026-02-10 — Add Drywall, Insulation, and Flooring pages
- **New pages created from user's field guide notes**: `drywall.html`, `insulation.html`, `flooring.html`, `countertops.html`
- **Pattern**: User provides extracted notes; Claude creates page matching site format and flags researched/added content in `<span style="color:red">` for user review
- **Drywall**: Coordination, stocking/delivery logistics, hanging (glue + screw per MRC 702.3.5), finishing (3-coat), screw inspection, finish levels 0–5, sequencing into paint
- **Insulation**: Material options (fiberglass, mineral wool, cellulose, spray foam, foam board), Michigan code requirements zones 5 & 6, fire code clearances (R302.13), ASTM E84 exposure limits, spray foam certificate requirement
- **Flooring**: Wood floor best practices (moisture, vapor retarder, joist direction), engineered + solid fastening specs by plank width, LVP (floating vs glue-down), tile process + shower coordination + flood test inspection
- **Countertops**: Quartz-focused page — template/fabrication workflow, build-to-print option, other stone pieces (niches, thresholds, curbs, benches), Goo Gone vs Goof Off distinction, quartz vs quartzite, cleaning/care guide. Heavier research needed — user notes were thin; researched cleaning products, heat damage thresholds, templating process
- **Nav order**: ...Electrical → Insulation → Drywall → Flooring → Countertops → Stairs
- **Nav updates**: Used Python script to insert after known anchor line in all HTML files (same pattern as previous nav additions)
- **Branch**: `claude/create-drywall-page-8VgCU`

### Session: 2026-02-15 — Update Insulation Timing
- **Changed**: Insulation timing clarification from "after all rough trade inspections pass" to "after the rough building inspection"
- **Added**: Exception for attic insulation, which can be installed after drywall as long as it's accessible for inspection
- **Updated sections**: Intro paragraph, Quick Reference (clarified wall/ceiling vs attic timing, added note about depth markers for loose fill), Process (Pre-Insulation Check), and Inspections
- **Scope clarification**: Changed intro from Michigan-specific focus to broader applicability; notes content applies across US and IRC-based jurisdictions while maintaining Michigan zones 5 & 6 as primary examples
- **Key clarification**: Wall/ceiling insulation must be inspected before drywall; attic insulation can go in after drywall lid is up as long as it remains accessible for inspection (loose fill installers use depth markers/measuring sticks for easy verification)
- **Code Requirements table**: Added paragraph explaining Michigan climate zone 5/6 split (south vs north of I-96/Lansing area) with link to DOE Building America climate zone map; added code citations linking to 2015 MRC Chapter 11 and 2015 IECC Table R402.1.2
- **Fiberglass Materials**: Removed R-15 and R-21 fiberglass options; not locally available; builders use R-13 for 2×4 walls and R-19 for 2×6 walls, and switch to Rockwool for higher R-values
- **Em-dashes removed**: Replaced all em-dashes throughout page with periods, semicolons, or conjunctions as appropriate for clearer readability
- **Reasoning**: More accurately reflects typical construction sequencing where insulation happens after rough building inspection rather than waiting for all individual trade inspections
- **Branch**: `claude/update-insulation-timing-B1z2k`

### Sessions: 2026-02-15 to 2026-02-21 — Insulation + Drywall iterations, Deck maintenance
- **Insulation (PRs #55–63, #67)**: Multiple passes approving red-flagged researched content; attic exception added; zone split paragraph added; R-15/R-21 removed; em-dashes replaced; final timing pass
- **Drywall (PRs #64–66)**: Streamlined intro, quick reference, materials, prerequisites; merged coordination/stocking into process; em-dashes removed; process reordered (cleanup before prime in PRs #68–69)
- **Flooring (PR #65)**: Tightened copy, removed em-dashes, restructured
- **Countertops (PR #66)**: Applied user feedback
- **Drywall order sheet (PR #69)**: Created standalone order sheet, linked from drywall page
- **Deck maintenance (PRs #68–69)**: Added maintenance section to decks page covering composite (Trex) and IPE/tropical hardwood care
- **Branch**: `claude/add-deck-maintenance-OVKWe`

### Session: 2026-02-25 — Exterior Door Order Form created and iterated
- **New file**: `exterior-door-order-form.html` — printable one-page order form linked from exterior-doors.html (not in sidebar nav)
- **Layout**: Two-column top grid (Configuration + Draw box left / Sizing + Wall & Installation right); 2×2 bottom grid (Glass & Lites / Screens top row, Hardware & Color / Storm Door bottom row — forced into same grid row so headings align vertically)
- **Fields**: Job header (Location, Brand, Line); Configuration (Type, Hand, Swing); Draw box; Sizing (RO, Frame, Brickmold); Wall & Installation (Wall depth, Install type, Casing, Extension, Shoe — each on own line); Glass & Lites; Hardware & Color; Screens; Storm Door; Notes / Special Instructions
- **Print behavior**: Single-page letter portrait; sidebar/header/footer/buttons all hidden; draw-box forced to 2.4in; notes-box hidden in print (heading acts as end-of-form, blank page space is writing area); copyright credit line visible only in print
- **Copyright**: `© 2026 Remodelers Guide — jertyr.github.io/rem-guide` — print-only, centered, below notes heading
- **Styling**: h3 headings bold, all label/row text not bold (removed `<strong>` from option-row labels); no hr dividers between sections
- **Print bugs fixed**: Three hr dividers removed; notes-box screen CSS `height: 1.5in` explicitly hidden in print (was bleeding through); button `<p>` wrapped in `.form-actions` and hidden in print; print-credit margin-top trimmed from 1.5rem to 0.5rem
- **Branch**: `claude/add-ventilation-section-O0wc0`

### Session: 2026-02-25 — Insulation page: attic ventilation section
- **Added**: New "Attic Ventilation (R806)" section covering the 1:150 standard rule with a worked example, the 1:300 exception conditions, and installation requirements (baffles, 1" clear channel, pest screening)
- **Added**: NFA reference table for the most common products contractors use: OC VentSure strip ridge vent (20 sq. in./LF), fully lanced aluminum soffit vent 8×16 (50–65 sq. in./vent), James Hardie vented soffit (5 sq. in./LF), vented vinyl soffit (6–9 sq. in./LF). Table is red-flagged pending user approval
- **Added**: Ventilation baffle bullet to Best Practices — install baffles in every rafter/truss bay before blowing
- **Condensed**: Two fire code clearance bullets (combustible insulation + kraft facing) merged into one
- **Removed**: Remodeling Watch Points section, Unvented (Hot Roof) Assemblies section, Quick Ventilation Math section (user wanted to keep only the practical field reference content)
- **Site philosophy note**: Goal is practical cheat-sheet for builders directing crews — give them the numbers and code basis to be the expert on site, not background theory
- **Branch**: `claude/add-ventilation-section-O0wc0`
- **PR**: #75 (pending merge)

### Session: 2026-04-29 — Checklist reformats (job-start and jobsite-protection)
- **Checklist style standard established**: Reformatted `job-start-materials-checklist.html` and `jobsite-protection-checklist.html` to match Westbury order sheet style
- **Changes**: `h1.form-title` with "Remodelers Guide: [Title]" prefix; job-header with Job Name / Date fill lines; `h3.form-section` section headings with border-bottom; 2-column grid layout on screen and in print; print-credit line; `.form-actions` wrapper; `@page` print rule
- **Job Start layout**: General + Misc in left column, Lead Demolition in right
- **Jobsite Protection layout**: Process in left column, Materials / Tools in right
- **Jobsite Protection item splits**: "Blue and white painters tape" → two lines; painters plastic split by mil weight into four lines; "Floor protection (Albert Floorotex, reinforced builders paper)" → two lines
- **Branch**: `claude/print-friendly-checklist-qZF1L`

### Session: 2026-06-04 — New Safety page + printables (post OSHA inspection)
- **Context**: Had an OSHA inspector on site; building a no-nonsense, citation-backed safety reference that is implementation-agnostic (not tied to one company's strategy). Future: van copies live in each carpenter's van
- **New page** `safety.html` (nav: after Jobsite Protection): Required PPE & Equipment checklist with OSHA 29 CFR 1926 citations per item; "When Is a Hard Hat Required?" exposure-based section (1926.100, ANSI Z89.1 types/classes); Written Safety Plan & Emergency Contacts; Site Safety Walks (1926.20(b)(2) competent person); Training & Certifications (first aid/CPR, respirator fit test, silica 1926.1153, ladder 1926.1060, safety coordinator/competent person 1926.32(f))
- **Key citations researched**: eye 1926.102 (Z87/Z87.1); head 1926.100 (Z89.1); hearing 1926.101/1926.52 (90 dBA TWA, 85 make-available); respirators 1910.134 (1926.103 defers to it; fit test annual per (f)(2); medical eval NOT fixed-annual); first aid 1926.50, supplies (d), posted emergency #s (f); fire ext 1926.150(c) (2A/3000sqft/100ft, 10B within 50ft of >5gal flammable); GFCI 1926.404(b)(1) (temp 120V 15/20A receptacles, or AEGCP); HazCom/SDS 1910.1200 (adopted by 1926.59); EAP 1926.35; foot 1926.96; gloves/general PPE 1926.95; hi-vis 1926.201/MUTCD; ladders 1926.1053 (4:1 ratio, extend 3ft above landing) + training 1926.1060; silica 1926.1153 (Table 1, written exposure control plan (g), training (i)); accident prevention program 1926.20(b), competent person def 1926.32(f)
- **New printables (not in nav, linked from safety.html + resources.html)**: `safety-equipment-checklist.html` (van PPE/equipment list, order-sheet style, citations), `safety-inspection-form.html` (competent-person site safety walk short form with corrective-actions box + signature, per 1926.20(b)(2))
- **Red flags**: Per workflow, all researched OSHA citations + items added beyond user's notes (gloves, foot protection, hi-vis) wrapped in `<span style="color:red">` for approval
- **Future requests noted**: common safety-reminders resource (ladder setup 4:1 / 3ft above roofline, etc.); signage resource (pull/create site signage)
- **Branch**: `claude/remodelers-guide-safety-2aKIG` (PR #187)
- **Follow-up (same branch/PR #187)**: Added two more resources requested next:
  - `safety-reminders.html`: ONE-page at-a-glance card (dead-simple memorable phrases, defensible to an OSHA official), van copy. Ladder phrased "4 in 1 and 3 ft above the roofline" (ladder line was just user's example, not the only item). Includes stepladder top-step rule (1926.1053(b)(13): top/top step not used), fall protection at 6 ft (1926.501(b)(1)), cover/mark holes (501(b)(4)), 3 points of contact, belt buckle between rails. Citations kept small/muted (red-flagged) since carpenters don't need them but they make lines defensible
  - `safety-signage.html`: which signs to post + ANSI Z535 signal-word/color system (1926.200), and a fillable Emergency Information posting template (1926.50(f) required posting). Links to OSHA + suppliers (pull or create signs)
  - Both linked from safety.html Resources and resources.html Safety section
  - User's intent for reminders card: pithy, easy-to-remember, fits one page, carried with safety gear

### Session: 2026-06-12 — Full-site review pass (5 PRs)
- **PR #198** (`claude/remodelers-guide-review-3nsleq`): mechanical cleanup. Typos (undistrurbed, dop not, Lets), unclosed `</li>` x2, prose em-dashes removed from 16 pages (form-table label dashes and print-credit em-dash left as designed), renamed `siding-and-trim-order-sheat.html` -> `-sheet.html` with redirect stub, fixed stale navs (products, example-concrete), indexed 10 missing order sheets/checklists on resources.html
- **PR #199** (`claude/checklist-retrofits-3nsleq`, base #198): retrofitted the 4 old flat checklists (start framing, complete framing, site set up, window/door install) to the standard form template; window/door checklist gained an Install Verification section sourced from the windows/exterior-doors pages
- **PR #200** (`claude/stairs-page-3nsleq`, base #198): stairs.html restructured to standard format (was h2-only WordPress export); new `stair-parts-order-sheet.html` linked from stairs + resources
- **PR #201** (`claude/pre-construction-3nsleq`, base #198): Site Set Up page rewritten from paragraphs to bullets with Quick Reference; all content kept
- **PR #202** (`claude/citation-pass-3nsleq`, base #198): web-verified citations. Approved/unflagged: all OSHA cites on safety pages, products respirator note, excavation notes, VentSure 20 sq in/LF + Hardie 5 sq in/LF NFA rows, verified Simpson SKUs. Corrected (re-flagged): LUS212Z->HUS212, LSCA28->LSSR28Z, CBE44/66->ABU44Z/66Z, LSCA212->HUS212, HHUSS212->LSCZ, angle bracket size labels, MISS DIG 3-working-day legal minimum (MCL 460.725). Added flagged MRC plumbing citations (P3005.3, P2503.5.1 5-ft head, P2503.7, Table P3105.1) + plumbing Resources section. Drywall cite fixed to Table R702.3.5
- **User decisions this session**: feedback email `jefferson.claw.11@gmail.com` is correct (a bot that closes the improvement loop); orphan pages (construction-dashboard, building-diagnostics, diagnostic-tools, cte-presentation, newsletter_prompt) are NOT to be deleted — user wants them migrated to his personal website repo, which is not accessible from these sessions yet
- **Still flagged pending verification**: insulation aluminum/vinyl soffit NFA rows (aluminum likely understated; manufacturer full-vent panels run 14-19.6 sq in/ft), deck order sheet fastener quantity notes (pcs/lb, clips/bag)
- **Known remaining gaps (not yet requested)**: flatwork order form, fireblocking checklist, gutter price sheet is static July 2022 data, roofing-order-sheet-2.html ugly filename, neighbor letter has no fill-in blanks, rough-trade pages don't cross-link each other, tile-order-sheet.html orphan superseded by prep/finish split

### Session: 2026-06-24 — Order form improvement pass (PR #206)
- **Context**: User wants all order forms moved toward the Westbury model: present real, orderable options and limit clients to common choices, rather than open write-in lines for things that come in fixed sizes/SKUs. Standing quality bar going forward: keep each form to a single print page if possible (don't lose fidelity over it), dense and useful
- **Branch/PR**: `claude/order-forms-improvements-8g0ei9` (PR #206) — single working branch for the whole pass
- **Review findings (per-form state)**: window/door/tile-prep/tile-finish already on the Westbury model; roofing good content but ugly `-2` filename; siding/countertop had open fill-ins to constrain; deck had wrong/red-flagged Simpson SKUs; wood-lvp and tile-order use `<strong>` bold labels (against form convention); tile-order is an orphan superseded by prep/finish; gutter + concrete price sheets still old WordPress format
- **Done this session**:
  - **Siding**: Reveal -> pick list (4"/5"/7"/8" + Other). User decisions: leave F/J/UT rows and Brand/Style/Color open; window/door casing stay write-in; roof color stays open and metal-accessory brand doesn't matter (only shingle brand)
  - **Deck**: applied the PR #202 SKU corrections that had never actually been written to the file (LSCA28->LSSR28Z, CBE44/66->ABU44Z/66Z, HHUSS212->LSCZ); fixed angle-bracket leg labels (A34 = 2½", A35 = 4½"; old 3"/4"/5" wrong, web-verified). GRK RSS = 100/box (ships by count not by lb, verified). HeadLok = 50/pack (user-confirmed). Clip/joist-tape counts -> generic order reminders (user uses different clip kinds; supplier scales). All deck red flags cleared
  - **GALVANIZATION CORRECTION (important)**: the PR #202 note "LUS212Z->HUS212" and "LSCA212->HUS212" was WRONG for a deck. **HUS212 only comes in G90 standard galvanizing, NOT ZMAX**, so it is under-spec'd for pressure-treated/exterior. Reverted both the 2×12 joist hanger and the stringer-to-header to **LUS212Z (ZMAX)**, which is the part actually used on PT deck joists. Rule of thumb confirmed with user: **decks need galvanized (ZMAX/HDG/Z suffix), interior framing generally does not** (G90 standard is fine indoors)
  - **Framing sheet audit**: correct as-is. Interior connectors are standard finish without Z (LUS26, H2.5A, LSTA18, BC46, HUC28-2, LSC); the one galvanized item, post base ABA44Z, is right because it sits on concrete. Anchor bolts/sill are PT-contact so galvanized by default
  - **Open flag for user**: deck HDU5-SDS2.5 hold-down is not a ZMAX part; on a typical deck the lateral load is handled by DTT2Z (already listed). Asked user whether to drop HDU5 or keep it
  - **Lumber**: added stocked-length reminder line (dimensional 8–16'; precut studs 92⅝"/104⅝"). Supplier scales quantities
  - **Countertop**: constrained Material / Thickness / Sheen / Edge profile to pick lists (Color + dimensions left open). NOTE: this form's `.opts` class is `white-space:nowrap`, so long lists (Material, Profile) need inline `white-space:normal` to wrap
- **Hardware follow-up (same PR)**: user asked whether framing vs deck hardware still make sense (decks need galvanized, framing generally not). Audited both. Dropped deck HDU5-SDS2.5 hold-down (not ZMAX; DTT2Z carries the lateral tie) and the rarely-used A23Z angle, both per user
- **Mechanical cleanup done (same PR)**: renamed `roofing-order-sheet-2.html` -> `roofing-order-sheet.html` with redirect stub at the old name (updated inbound links on roofing.html + resources.html); removed `<strong>` bold labels from wood-lvp-order-sheet job header / field rows (left the table Total bold); converted orphaned `tile-order-sheet.html` to a redirect stub (refresh to flooring.html, body links both prep + finish sheets)
- **USER DECISION**: gutter + concrete price sheets stay as-is, "fossils for education only" — do NOT reformat or update. Removed from the queue

### Sessions: 2026-07-02 to 2026-07-08 — Safety training presentation, printable signs, streamlining pass
- **Safety Training Presentation** (`safety-training-presentation.html`, PRs #210/#211/#215/#216): scrollable in-house training page (NOT a slide deck; user rejected deck format). Six modules: Ladder (Inspect / Set up / Climbing), Silica (Hazard incl. drywall dust / Dust control / On Site), Fall Protection, Hazard Communication, PPE Basics. Fire extinguisher module removed per user. Style: quiet page, plain title hero, tight bullet cards, NO clutter (no agenda, module numbers, intro lines, memory-hook callouts, presenter/date lines; user stripped all of these in review). ALL citations removed per user decision: "all or nothing" — training page carries zero citations; safety.html is the citation reference
- **Printable signs** (`safety-signs.html`, PRs #212/#213/#218): replaced the old about-signage page (`safety-signage.html` -> redirect stub) with actual printable signs, one per landscape page, ANSI Z535 colors, no imagery. Screen-only gray meta notes under each sign (post location + OSHA cite) do not print. Single general-purpose `construction-site-sign.html` (Caution / Construction Site / Appropriate PPE / fillable emergency block) created because user finds the individual signs mostly unnecessary on residential remodels ("we don't always wear the full getup")
- **GitHub Pages outage (~24h, 07-02 to 07-04)**: every deploy failed at syncing_files ("Deployment failed, try again later"); one run stuck in `queued` held the deploy lock. Self-cleared eventually. Playbook: check run list via API, re-run failed jobs, Settings->Pages source reset, delete github-pages environment, empty-commit PR to force rebuild; if all fails it's GitHub-side, wait or contact support. Site serves last SUCCESSFUL deploy, so "merged but page not updating" usually = failed/missing deploy, not content
- **PHILOSOPHY DECISION (2026-07-08)**: the Remodelers Guide is a national reference; generic unfilled forms only. Company/location-specific resources (pre-filled hospital signs, Buildertrend mentions) get printed to PDF for the user (delivered via chat) and then removed from the site. Sushi-menu principle: one artifact, multiple functions (menu + order form + kitchen ticket), prefer consolidating redundant printables
- **Streamlining pass (5 PRs, 2026-07-08)**: #219 remove Dexter hospital/clinic signs (Chelsea/UM/Concentra, PDFs delivered first); #220 (base #219) fold construction-site-sign into safety-signs as page one, portrait via named @page rule (`@page gpage { size: letter portrait }` inside @media print works in Chromium; verified 1 portrait + 15 landscape), stub at old URL; #221 (base #220) safety.html Resources split into Printables / OSHA References; #222 PPE checklist gains Van/Checked-by/Date header + "one sheet, three uses" line (master list + van check + restock order), safety.html PPE section collapsed to one when-required rules list keeping all citations; #223 genericize Buildertrend SDS line in training presentation. Merge order: #219 -> #220 -> #221; #222 and #223 independent
- **Redundancy map (safety printables)**: equipment checklist = THE inventory artifact; safety.html = rules + citations; reminders card = behavior rules van card; inspection form = walk record; confined-space permit = distinct. No further overlap worth killing

### Session: 2026-07-10 — Fold Safety Reminders card into the PPE checklist (PRs #224-227)
- **Context**: further redundancy cleanup after the streamlining pass; the standalone `safety-reminders.html` card and the PPE/equipment checklist covered overlapping ground
- **PR #225**: merged the Safety Reminders card content into `safety-equipment-checklist.html` rather than keeping it as a separate page
- **PR #226**: folded each reminder's behavioral context into its corresponding checklist line (rather than a separate callout block), so the checklist reads as one list with the "why" attached per item
- **PR #227**: dropped `safety-reminders.html` entirely once its content lived fully inside the checklist; removed its links from `safety.html` and `resources.html`
- **Result**: `safety-equipment-checklist.html` is now single-purpose "one sheet, three uses" (master list + van check + restock order) carrying the citations and the behavioral reminders together; no separate reminders card remains on the site
- **Branch**: `claude/land-fold-and-split` (PR #224 bundled the Resources split, see PR #221 note above)

### Session: 2026-07-31 — Split Tile out of Flooring; tile order sheets to one page
- **New page** `tile.html`: the Tile section was pulled out of `flooring.html` and built into a standalone page in the standard format (intro, Quick Reference, Prerequisites, Process, Best Practices, Inspections, Client Communication, Resources). All existing tile copy carried over verbatim; the Process sub-lists were reordered to job sequence (Planning, Shower Coordination, Substrate Prep, Flood Test, Install)
- **Red-flagged additions** (new content beyond what was already on the site, pending approval): two Best Practices bullets (dry-lay complex patterns; keep tile from one lot in one room) and one Client Communication bullet (flood test holds the shower for a day or more)
- **Flooring page**: now wood + LVP only; intro points to Tile, tile flood-test bullet in Quick Reference replaced with a transitions bullet, Resources point to the Tile page and keep the Wood/LVP sheet
- **Nav**: "Tile" added after "Flooring" in all 63 files that carry the sidebar. Both tile order sheets now show Tile as the active section and breadcrumb to `tile.html` instead of `flooring.html`
- **Order sheets, one page each**: both `tile-prep-order-sheet.html` and `tile-finish-order-sheet.html` printed to 2 pages; both now fit one letter portrait page with room to spare (prep ~9.6in of 10in printable, finish ~9.5in)
- **Print fixes applied to both** (matching the Westbury / window / exterior-door forms, which are the one-page reference standard): `.main-wrapper { display:block }`, `main { margin-left:0; min-height:0 }`, `article { box-shadow:none }`, `body { display:block; min-height:0 }`, `@page margin 0.5in`, tighter font sizes / line-heights / section margins
- **Prep sheet content fixes**: removed the duplicate Kerdi-band line (it was listed under both Floor Substrate and Shower Waterproofing), Shower Tray and Shower Niches promoted from bold paragraphs to real `h3.form-section` headings, job header labels un-bolded per form convention, size notes given a muted `.size-note` class, `.option-row`/`.opts` styles defined (they were being used but never declared), Stone Pieces trimmed 5 rows to 4
- **Finish sheet**: added the print-only copyright credit line it was missing, and an `.area-title` class so each Room / Location block reads as a section divider
- **Print-measurement technique (reusable)**: headless Chromium `--print-to-pdf` plus a page count, then binary-search `@page { size: 8.5in Xin }` to find the exact content height. Tells you how much slack a form has instead of just pass/fail
- **Branch**: `claude/tile-page-order-sheet-6rzeck`

### Session: 2026-08-07 — Foundations page: sump crock / radon mitigation inspection issue (PR #234)
- **Field lesson from an active job**: addition on a crawl space foundation in a high-radon area. Installed a sump crock connected to interior drain tile with no pump; intended purely as a future radon mitigation connection point and as a place to pump groundwater if it ever became an issue. Compaction inspection failed because the inspector said the sump pit needed plumbing inspector review; the alternative offered was removing the pit and installing a standard passive radon system instead
- **foundations.html changes**: added a Process prerequisite bullet (confirm with the building department whether a no-pump radon-prep sump crock needs plumbing sign-off before scheduling compaction inspection) and a Common Issues bullet documenting the failure mode and fallback
- **Scope note**: `flatwork-concrete.html` also covers compaction inspection and drain tile/sump/radon prep in more detail (its own Process and Inspection sections) but was left untouched; user asked specifically for the foundation page
- **No red flags used**: content is the user's own field account, not researched/added material
- **Branch**: `claude/sump-crock-radon-mitigation-mf3vjc`

### Session: 2026-08-08 — Painting page and worksheet (PR #236)
- **New page** `painting.html`: built from user's field guide notes. Covers scope definition (surface by surface, room by room), the two-phase prime/finish sequence relative to flooring and fixtures, stain grade trim workflow, doors sent off site, protection responsibilities, color sign-off, and touch-up timing
- **Red-flagged additions** (pending approval, 10 spans): researched PCA P1/P4 and GA-214 finish-level references, primer/temperature requirements, and other specs beyond the user's original notes
- **New standalone form** `painting-worksheet.html`: Room / Element / Color / Sheen / Brand grid, blank rows, one print page; linked from Resources
- **Nav**: "Painting" added after "Countertops" in all files carrying the sidebar; cross-linked from Drywall, Flooring, Tile, Countertops, and Exterior Doors
- **Branch**: `claude/painting-remodelers-guide-krx6pt`

### Session: 2026-08-13 — Demolition page: downspout drainage note (PR #239)
- **Field lesson**: demo removed a downspout extension; an excavation dug afterward for an addition ended up with the downspout draining straight into it
- **Changes**: added "Extend downspouts away from the house" to `demolition-checklist.html`'s "Before You Leave" section; added a matching bullet to `demolition.html`'s end-of-day process list, noting it especially matters near open excavation
- **No red flags used**: user's own field account
- **Branch**: `claude/demolition-downspout-drainage`

### Session: 2026-08-14 — Interior Trim page + Interior Door Order Form (PRs #241, #243, #244)
- **Context**: user wanted an interior door order form and noticed there was no Interior Trim page at all. Built the page first, then the form, then linked it as a resource
- **New page** `interior-trim.html`: standard format (intro, Quick Reference, Prerequisites, Materials and Components, Process, Best Practices, Inspections, Client Communication, Resources). Covers prehung/slab/bifold/bypass/pocket/barn doors, casing, base, window stool and apron, paint grade vs stain grade. Cross-links Drywall, Flooring, Tile, Painting, Stairs
- **Nav placement**: "Interior Trim" inserted after "Painting", before "Stairs", in all 66 sidebar-carrying files. Groups the finish carpentry (Interior Trim + Stairs) and sits next to Painting, its main coordination partner. Orphans, redirect stubs, and standalone printables correctly skipped (14 files)
- **New printable** `interior-door-order-form.html`: linked from the Interior Trim page Resources and indexed on resources.html under Interior Finishes
- **DESIGN ITERATION (important)**: first built as a job-wide spec block over a 14-row door schedule, on the reasoning that a house shares one door spec across many openings. **User rejected the schedule**: wants one sheet per door for clarity, matching the exterior door form. Rebuilt in PR #243 as one sheet per opening
- **User's field corrections in PR #243**: Panel pick list replaced with a **draw box** (same pattern as the window and exterior door forms); Style added as Swing / Pocket / French / Bifold / Sliding; Hand added; jamb widths forced onto one line; Jamb Material changed from a pick list to a write-in; Bore changed to None / Single / Double; hinge size/count line removed (only Hinge Finish kept); Date swapped for Location in the job header since Location identifies the opening
- **LESSON**: for door and window forms on this site, the user's model is **one sheet per opening with a draw box**, not a schedule. Do not propose schedule-style layouts for doors again
- **Red flags cleared (PR #244)**: user approved the form's researched specs (heights, thickness, jamb widths, backset, hand convention). `interior-trim.html` still carries 13 unreviewed spans (door sizes, RO rule of thumb, hinge fastening, bore/backset, 3/16" casing reveal, nail gauges, acclimation, garage-to-house door code items)
- **Garage door citation, handled carefully**: door construction requirement (1 3/8" solid wood, solid or honeycomb core steel, or 20 minute rated) is consistent across IRC editions and verified. The **self-closing / self-latching language has moved between code cycles**, so it was written as "confirm against the edition your jurisdiction has adopted" rather than stated flatly for the 2015 MRC. Could not verify the 2015 text directly; codes.iccsafe.org returns 403 to WebFetch and UpCodes only served the 2021 edition
- **PRINT-MEASUREMENT GOTCHA (important, extends the technique note above)**: the probe copy must be written **into the repo directory**, not the scratchpad. A probe in /tmp cannot resolve `styles.css`, so it renders unstyled and every page count is wrong (measured 2 pages for a form that actually fits on 1). Write `zz-probe.html` next to styles.css, measure, then delete it
- **Branches**: `claude/interior-trim-page-and-door-form`, `claude/interior-door-form-revisions`, `claude/interior-door-form-approve-flags`

### Session: 2026-08-27 — Foundation Order Sheet, replaces the foundation checklist (PR #250)
- **Purpose the user stated**: a design document that carries a foundation across three audiences. Sales designs the foundation without missing critical details, the estimator prices from it, and once approved it goes to production as the build spec
- **New file** `foundation-order-sheet.html`, two letter pages. Page 1 is the spec in two balanced columns (Foundation Type & Structure, Slab & Under-Slab, Drainage & Radon, Damproofing & Insulation, Openings & Access, Layout & Coordination). Page 2 is Special Reinforcement notes, Permit Inspections (footing / compaction / backfill / brick), a 4.2in sketch box, and four sign-off lines (designed by sales, priced by estimator, approved by client, released to production)
- **`foundation-checklist.html` is now a redirect stub** pointing at the new sheet; links updated on `foundations.html` and `resources.html`. The old checklist's reminders were converted into design-time fields rather than dropped: brick ledge, sump discharge, downspouts, penetrations, top-of-wall elevation and what it matches, anchor bolt coordination, backfill inspection
- **R-value research the user asked for (red-flagged, pending approval)**: SE Michigan is climate zone 5. Basement wall and crawl space wall both R-15 continuous exterior or R-19 cavity interior; slab edge R-10 down 2 ft (2015 MRC / IECC Table R402.1.2, verified via PNNL Building America). Type IX EPS is the below-grade board at about R-4.2 per inch (2"=R-8.4, 3"=R-12.6, 4"=R-16.8), so **4" EPS on walls, 3" at the slab edge**
- **Added beyond the ask, flagged to the user**: the sketch box and the sign-off lines. A foundation design is hard to convey without a footprint sketch, and the sign-off makes the three-audience handoff explicit on the artifact itself
- **CRITICAL CSS BUG FOUND, affects every form on this site**: the `@media print` block is conventionally placed FIRST in each form's `<style>`, before the unmediated "screen" rules. Unmediated rules apply to **all** media, so at equal specificity the later ones **override the print block** and the print tuning is silently inert. This sheet printed at screen sizing and ran 3 pages until the print block was moved to the END of the `<style>`. Fix in this file: print block last, with a comment saying why. **The other forms still have the original ordering**; they have not visibly broken because they are short enough to fit anyway, but their print tuning is equally inert and any future one-page work on them should move the block last first
- **Print-measurement technique, corrected and extended** (supersedes the earlier note): to measure real print heights, copy the file, convert its `@media print {` to `@media screen {`, and **append that converted block at the END of the `<style>`** so it actually wins; then inject a small script that writes `getBoundingClientRect().height` values into a `<div id="M">` and read them with headless Chromium `--dump-dom | grep 'id="M"'`. This gives exact per-element inches instead of pass/fail page counts. Verify the PDF page count with `len(re.findall(rb'/Type\s*/Page[^s]', pdf))`, not the first `/Count`
- **Final measurements**: page 1 is 8.10in and page 2 is 8.78in of the 10in printable area, so both have real headroom. Balancing the six spec blocks into two explicit column divs (rather than letting a grid auto-place them in rows) recovered about 2in of wasted whitespace, since each grid row had been as tall as its tallest column
- **Open red flags after this session**: `remediation.html` 8 (oldest, safety), `interior-trim.html` 13, `painting.html` 10, `tile.html` 3, `foundation-order-sheet.html` 2, `insulation.html` 1, `excavation.html` 2, `products.html` 1. The orphaned `construction-dashboard.html` carries 37 pricing flags and is parked for migration
- **Branch**: `claude/foundation-order-sheet`

### Session: 2026-08-27 (cont.) — Foundation Order Sheet review pass (PRs #252, #254), backfilled 2026-08-31
- **Backfill note**: this content landed on `main` via PRs #252/#254 but the memory PR documenting it (#253) never got merged; recorded here so future sessions have it
- **User's field corrections applied**: footing size gained a linear feet field; brick ledge drop/width row dropped; downspout extensions gained Qty and LF; "Header required" moved to its own line; anchor bolts/hold-downs, window wells, underground drain design and site constraints removed from Layout & Coordination; intro paragraph and inspection explanation line removed; new checkboxes (Tight Site Conditions, Pump Truck Needed, Slinger Truck Needed) added to Layout & Coordination; sign-off section removed (sketch box kept)
- **Radon prep correction**: on this sheet, "Radon Prep Only" is a 3" PVC tee stub under the slab, no crock, no pump — this does not contradict the PR #234 field lesson on `foundations.html` (a specific job where a crock was installed and failed inspection); the job account stays, the standard spec is the tee stub
- **R-value clarification**: 2015 IECC/MRC Table R402.1.2 lists zone 5 basement wall and crawl space wall identically at 15/19; the crawl figure applies to an unvented crawl (wall is the insulated plane). EPS thickness math removed from the reference box per user; it now carries only the code requirement and "Type IX EPS ~R-4.2/in"
- **Red flags cleared** in PR #254 (approved by user)
- **Branch**: `claude/foundation-sheet-revisions` then `claude/foundation-sheet-approve-flags`

### Session: 2026-08-31 — Automated full-site review pass (ROADMAP.md entry, mechanical fixes)
- **Context**: recurring scheduled review task. Found this designated branch (`claude/inspiring-feynman-jfunf9`) had accumulated a tangle of local merges from other branches with no corresponding PR; restarted it fresh from `main` before doing the review
- **Process finding**: three prior review/memory PRs (#248 "2026-08-17 review", #249 "2026-08-24 review", #253 foundation-sheet memory) were left open and unmerged, some two-plus weeks old; #248 and #249 both branched from the same stale commit rather than each other, so they duplicate findings without building on one another. Recommended the user close #248/#249 (superseded by the 2026-08-31 ROADMAP entry) and merge or close #253 on its own merits
- **Mechanical fixes**: stale `Last revised` footers on `demolition.html`, `demolition-checklist.html`, `foundations.html` (updated to match their actual last content edit); colon-only fixes on `flatwork-concrete.html` and `neighbor-letter.html`; `foundation-order-sheet.html`'s date updated from its 08/14 creation date to 08/27 (its actual last revision)
- **Full findings**: see the ROADMAP.md Review Log entry dated 2026-08-31 for the complete review (red-flag ages, nav/link verification, backlog checkbox updates)
- **Branch**: `claude/inspiring-feynman-jfunf9`

### Session: 2026-09-02 — Print table rendering fixed on two sheets (PRs #256, #257)
- **User reports**: the painting worksheet's table did not span the full page width in print and did not fill the page vertically; the wood/LVP order sheet's blank table rows were "not tall enough"
- **ROOT CAUSE, affects every printed table on this site**: printing letter portrait at 0.5in margins gives a layout viewport of 7.5in, which is exactly **720 CSS px**. That is under the **768px mobile breakpoint** in `styles.css`, so the mobile rules apply *while printing*:
  ```css
  table { font-size: 0.85rem; display: block; overflow-x: auto; max-width: 100%; }
  table th, table td { padding: 0.5rem 0.4rem; font-size: 0.85rem; white-space: nowrap; }
  ```
  A `display: block` table does not stretch to its container, so it collapses to content width. With empty cells that means both narrow columns and short rows. This explains both complaints at once
- **Fix pattern for any printed table** (apply in the page's own print block):
  ```css
  .my-table { display: table !important; width: 100% !important; max-width: none !important;
              overflow-x: visible !important; table-layout: fixed !important; }
  .my-table th, .my-table td { white-space: normal !important; }
  .my-table tbody td { height: 0.3in; }   /* real writing height for blank rows */
  article { max-width: none !important; }
  ```
- **0.3in is the row height that reads as a writable line** in print; without an explicit height, empty cells collapse to near nothing
- **Painting worksheet**: rows 18 → 24, which fills the page (26 spills to a second page). Also its print-only copyright line had never printed, because `.print-credit { display: block }` in the print block was beaten by the later `display: none` (the ordering bug below)
- **Print block ordering bug fixed on both files** (see the 2026-08-27 entry): moved `@media print` after the unmediated rules so its tuning is not overridden. **Most other forms on the site still have the print block first and their print tuning is still inert**
- **Measurement technique that found this**: render the print layout at the true page width by converting `@media print {` to `@media screen {` (block already last, so it wins) and screenshotting at **720x1010**. That reproduces exactly what prints, including the mobile-breakpoint problem, which a wider probe window hides
- **Also this session**: delivered a Word (.docx) version of the Foundation Order Sheet to the user via chat, built with docx-js. Not committed; the site is HTML and a binary is not the pattern there. **LibreOffice is broken in this sandbox** (`soffice` fails to load even a plain .txt), so a .docx cannot be render-verified here; verify structurally instead by parsing `word/document.xml` for expected strings
- **Branches**: `claude/painting-worksheet-print`, `claude/lvp-sheet-print`

### Session: 2026-09-02 (cont.) — EPA link rot, neighbor letter parent, job start consolidation (PRs #259, #260, #261)
- **PR #259, dead EPA links on `hazardous-materials.html`**: EPA moved files off `/sites/default/files/documents/`. The pre-renovation form and sample checklist both returned **403 with an S3 AccessDenied body**; the Renovate Right brochure on the identical path still resolved, which is how the rot was distinguished from bot-blocking. New locations are under `/system/files/documents/2026-08/` with **expiry dates in the filename** (`exp-4-30-2029`), so EPA re-versions them and these will rot again. Added `epa.gov/lead/renovation-repair-and-painting-program-resources` as the durable index to recover from, and switched the brochure to its landing page `epa.gov/lead/renovate-right`
- **Link-checking note**: prior review passes only validated internal `*.html` links. External links were never checked, which is why this sat broken. A full external sweep found 144 distinct external URLs site-wide; these three were the only EPA document links
- **PR #260, `neighbor-letter.html` parent was wrong**: nav highlighted Demolition and both breadcrumbs pointed there, but the letter is a general "we are working in your neighborhood" introduction handed out at job start, and it was already linked from `pre-construction.html`. Repointed to **Site Setup**. Audited all 32 standalone printables comparing active nav item against breadcrumb parent; this was the only mismatch. `resources.html` still indexes it under the Demolition heading, left alone deliberately
- **PR #261, three checklists into two**: user's framing was keep the protection sheet separate, combine the other two, split by responsibility. New **`job-start-checklist.html`**: Project Manager column (ordered, issued, delivered) and Field/Lead column (loaded and set up on site)
- **The overlap that justified it**: floor protection, plastic and tape were on **all three** sheets; permit box, jobsite sign / yard sign, and lockbox were on two; zip poles, magnet doors, 3/6-mil poly and blue/white tape were on two. The site setup sheet also listed **"Appliance specs" and "Appliance specifications" as separate lines** and carried "Job Start Materials sheet" as a checklist item pointing at the other sheet
- **Key move**: protection materials are deliberately **not** on the job start sheet. A callout points at the Jobsite Protection Checklist, which owns them plus the order protection goes in. That is what breaks the three-way duplication, so every item now lives exactly one place
- **Verification technique worth reusing for any merge**: scripted diff of the union of the old sheets' `<li>` items against the new sheet, with an explicit allowlist of items intentionally relocated. 54 lines became 36 with nothing dropped; the ten not appearing verbatim were all renames or merges
- **`site-set-up-checklist.html` and `job-start-materials-checklist.html` are now redirect stubs**; links collapsed from two entries to one on `pre-construction.html`, `jobsite-protection.html`, and `resources.html`
- **Branches**: `claude/fix-epa-resource-links`, `claude/neighbor-letter-nav`, `claude/consolidate-job-start-checklists`

### Session: 2026-11-02 - Framing & Lumber Order Sheet replaced; new Job Start & Demo Order Sheet
- **`framing-lumber-order-sheet.html` replaced** (commit 27d56af) with a dense one-page sheet built from the user's voice notes, modeled on Zack Dettmore's sheet: framing lumber grid (92⅝, 104⅝, 8' to 24'), treated grid, sheet goods (4x8/4x9/4x10, unavailable sizes grayed), LVL and LSL, trim boards (Windsor, Boral, Azek, Cedar), hangers grid (LUS26/28/210 single/double/triple, concealed box), hardware and flashing, fasteners and adhesive. Every product on its own line, no write-in blanks
- **New standalone printable `job-start-and-demo-order-sheet.html`** (not in nav, parent Site Setup). Header is Job Name / Address / Date / Pre-1978 box; site services table (dumpster sizes, portable toilet, drop date, where on site, vendor-agnostic); then Signs and Paperwork, Site Safety (items from `safety-equipment-checklist.html`, made site-specific), Access Equipment, Floor Protection, Dust Control, Cleanup and Debris, Demo Tools (specialty items only, carpenters bring their own hand tools), Cap and Cover, Lead Demolition Kit (RRP jobs), Exterior, Notes. Item names follow the Job Start and Jobsite Protection checklists
- **Linked from**: `pre-construction.html` and `demolition.html` Resources, `resources.html` (Site Setup & Protection and Demolition), and the protection xref on `job-start-checklist.html` (still prints on one page)
- **Sheet format for these order sheets**: the sheet is a fixed 816x1056 px div (40 px padding, so the last element must end at or above 1016 px) inside `<div class="los-scroll"><div id="los">`. All sheet CSS is scoped under `#los` to beat the global `styles.css` table, h1 and print background rules (`#los, #los * {box-sizing: content-box}`, `#los table {display: table}`). Print uses `@page {size: letter portrait; margin: 0}` and hides the site chrome; gray cells need `print-color-adjust: exact`. Verified each as one printed page by rendering print to PDF with Roboto Condensed loaded
- **No red flags**: the user reviewed and approved every line. Open items he raised: confirm 3 mil walls / 6 mil floors plastic in his lead class (EPA's RRP rule sets no thickness, HUD guidelines reference 6 mil), and the "Gel packets for toilets" wording
- **Workflow**: both committed directly to `main` through GitHub's web upload at the user's request, not through a PR
- **Next sheets in this style (requested, not started)**: trim order sheet

### Session: 2026-11-02 (cont.) - JSA printable; drawings on the safety training presentation
- **New standalone printable `job-safety-analysis.html`** (not in nav, parent Safety): the same one-page check-the-box JSA that is now Appendix A of the company Health and Safety Plan, built with the `#los` sheet format above, header reads Remodelers Guide. On Site row, then 20 tasks each with an arrow to its controls (obvious controls first, less common last), an Other task line, notes and crew names. Linked from `safety.html` Resources and the Safety list on `resources.html`
- **`safety-training-presentation.html` drawings**: inline SVG figures added to the Ladder and Silica cards, styled after the lead-safe containment drawing in the FO-06A packet (flat fills, black outlines, leader-line callouts in bold Arial, green #1f4a2c / red #a8352b / mint #c5e3d6). Inspect: extension ladder inspection points and a DO NOT USE tag. Set up: 4:1 side view (16 ft up, 4 ft out, 3 ft above the landing, tie-off top, footing, 4:1 table box, arm-out quick check inset). Climbing: 3 points of contact front view, belt buckle between rails, hoisting tools, stepladder with top cap and top step marked not a step. Silica Hazard: to-scale sand grain, hair and respirable silica plus a lung diagram. Dust control: saw with water feed and grinder with shroud and HEPA vac, plus a Table 1 task table taken from the company silica plan. On Site: cleanup do and don't, N95 vs P100
- SVG text is styled by page CSS (`.fig .t`, `.fig .ts`, `.fig .th`, etc.), so the figures only look right inside this page. The SVGs were generated by a script outside the repo; edit them in place
- **Added beyond the user's notes, for his review** (not red-flagged because the text is inside SVG): the arm-out quick check for 4:1, the particle sizes (sand about 0.5 mm, hair about 0.07 mm, respirable silica under 0.01 mm), and P100 filters being magenta
- He presents only the ladder and silica modules; fall protection, HazCom and PPE were left text-only

### Session: 2026-11-03 - Safety presentation OSHA images; products added
- **`safety-training-presentation.html`**: the inline SVG drawings on the Ladder and Silica cards were replaced with OSHA images, each captioned with its source: `osha-extension-ladder-parts.png` (OSHA 3660 fact sheet), `osha-ladder-4to1.png` and `osha-ladder-3-point-contact.png` (Portable Ladder Safety QuickCard), `osha-wet-cut-saw.jpg` (silica fact sheet, handheld power saws). Images live at the repo root next to the page. Committed directly to `main` through GitHub's web upload at the user's request
- **`products.html`** (PR): added 7 Amazon items the user sent as share links, written as `amazon.com/dp/ASIN` like the rest of the page. Electrical & Lighting: ceiling fan box with bracket mount kit, compact in-drawer outlet. Doors & Hardware > Pocket Door Frames: Johnson pocket door frame clip set. New **Tools & Accessories** section above Diagnostic Tools: EZARC carbide oscillating blades for hardened metal, DEWALT ToughSystem organizer DWST08205, Goldblatt panel carrier. Safety & PPE: 3M 8233 N100 disposable respirator. Names only, no added descriptions, so no red flags

### Session: 2026-11-25 - Full pass: land stranded work, Client Heads Up / sub handoff sections, new pages
- **Context**: user asked for a full pass on the site: finish incomplete pages, fill gaps with new pages (placeholders fine), fix disjointed resources (safety especially), keep it general for US builders, in his voice. Low-hanging fruit approved without review; big changes get asked first
- **KEY FINDING**: a lot of finished work never reached `main`. PRs #199-#202 (June) had been merged into the `claude/remodelers-guide-review-3nsleq` branch, not `main`. Later PRs (#263, #265-#267, #271/#272) were never merged. Landed in this pass by content, not by merge: Stairs restructure + `stair-parts-order-sheet.html`; Site Setup bullet rewrite; framing / complete framing / window and door checklist retrofits; print-table fixes on drywall, siding and tile prep order sheets; remediation moisture number corrected to 20%; Job Start Checklist tweaks; June citation corrections (drywall Table R702.3.5, MISS DIG 3 working days, plumbing slope and test cites); `cabinets.html` and `closeout.html` (the field-focused versions; the Selections and Change Orders page was dropped on purpose as business operations and stays out)
- **New standard sections on every trade page** (see Page Format 2a, 2b): `Client Heads Up` and `What the (trade) Needs From You`, both h2, right after Quick Reference. Added to 28 pages. Pages that had no Quick Reference got one built from their own content (jobsite protection, excavation, footings, foundations, flatwork, demolition, hazardous materials, decks, fireblocking). Electrical did not get a Quick Reference back (user removed it in February as redundant)
- **New pages**: `trade-finishes.html` (rebuilt from the March draft on `claude/style-window-order-form-3yXsX`), `shower-glass.html` (placeholder, marked "More to come")
- **Nav**: 39 items. New order near the end: ... Tile, Cabinets, Countertops, Painting, Interior Trim, Stairs, Trade Finishes, Shower Glass, Closeout, Resources ... **`tools/nav.py` is now in the repo**: edit the NAV list, run `python3 tools/nav.py .`, and every sidebar is rebuilt with the right active item. Do not hand-edit navs again
- **Safety page**: new Quick Reference at the top that maps each printable to the moment it gets used (before the job: JSA; day one: site sign; every van: PPE checklist; regular schedule: inspection form; attic or crawl: confined space permit; new hire: training). Resources regrouped as For Every Job / During the Job / Training / Related Pages / OSHA References. Nothing removed
- **Also**: excavation section headings brought to the standard names; rough trade pages cross-link each other, Pre-Trade, Trade Inspection, Fireblocking and Trade Finishes; neighbor letter has fill-in blanks; README rewritten for GitHub Pages; typos fixed on jobsite protection and footings
- **Red flags added this pass** (researched numbers only, per convention): spray foam 24 hour re-entry (EPA/CPSC), RRP pamphlet 60 days (40 CFR 745.84), deck ledger on veneer (IRC R507.9.1.1), concrete stay-off times and first-winter salt, site-finished floor furniture and rug times, tile cure times, countertop plumbing wait, paint cure, shower glass lead time / door swing P2708.1 / silicone cure / R308 tempered mark. Coordination reminders were not flagged (common practice)
- **Open questions put to the user**: clear the red-flag backlog (about 68 spans) by source verification instead of line by line approval; group the sidebar into sections now that it is 39 items; which placeholder pages to add next (masonry, backfill and final grade, appliances, permits and inspections)
- **Not done, still on the list**: fireblocking checklist, flatwork order form, trim order sheet, image diet (images/ is 222 MB), the two presentation pages decision (`claude-workflow.html`, `miosha-visit.html`), orphan page migration
- **Publishing**: this session could clone but not push (GitHub not linked). Work is on local branch `claude/full-pass-2026-11-25`, delivered to the user as a zip
- **Follow-up, same day**: user approved clearing the red text. All 55 remaining red spans were checked and turned black (code cites re-read against the IRC/MRC sections, standard dimensions, PCA/GA-214 descriptions, RRP 60 days, MISS DIG 3 working days). Timing lines were rewritten per the Evergreen rule instead of approved as numbers: spray foam re-entry, concrete stay-off, floor finish, tile and grout, countertop plumbing, paint cure, shower glass lead time and silicone. Soffit NFA rows on the insulation page now give a range and say to check the data sheet (brands run about 6 to 13 sq in per foot for full-vent aluminum). Only `construction-dashboard.html` (parked) still carries red. `color: red` in `safety-signs.html` and `safety-training-presentation.html` is sign styling, not a flag
- **Red-flag convention going forward**: still flag researched code and spec items, but the user has said he does not have time for line by line review; verify against the source and clear in the same pass where you can, and bring him only real judgment calls

### Session: 2026-12-04 - Three placeholder pages; nav decision
- **Published 12/1**: the 11/25 full pass went to `main` by GitHub web upload through the user's signed-in Chrome (77 files, then `tools/nav.py`). That is the working publish route until the GitHub connector is linked
- **Nav stays one flat list** (user decision 12/1). Do not propose grouping it again
- **New pages** (user approved; he declined a Permits and Inspections page): `backfill-and-final-grade.html` (nav: Backfill & Grade, after Foundations), `masonry.html` (after Roofing), `appliances.html` (after Stairs). Standard format, each marked "This page is a starting point. More to come." Nav is now 42 items
- Written to the Evergreen rule: no cure, lead or stay-off times. The one code number is IRC R401.3 grade fall (6 inches in 10 feet) on the backfill page, plus the Michigan soil erosion permit trigger (one acre, or within 500 feet of a lake or stream)
- Cross-links added from Foundations, Cabinets, Trade Finishes and Siding & Trim
