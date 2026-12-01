# Remodelers Guide

A field reference for builders and remodelers. Live at https://jertyr.github.io/rem-guide/

It is written for people who already know the work and want the reminders that get a job from 90% right to 99%: what to tell the client before a trade shows up, what to hand the sub so they can price and order without a site visit, and the details that get forgotten when you have not touched a trade in a while.

## How it is built

- Plain HTML, one shared `styles.css`, no build step. GitHub Pages serves the `main` branch.
- Every page carries its own copy of the sidebar. To add, remove or reorder a nav item, edit the list in `tools/nav.py` and run `python3 tools/nav.py .`
- Trade pages follow one shape: Quick Reference, Client Heads Up, What the (trade) Needs From You, then Prerequisites, Process, Best Practices, Inspections, Client Communication, Resources.
- Printable checklists and order sheets are standalone pages linked from their trade page and from `resources.html`. They are not in the sidebar.
- Do not print cure, re-entry or lead times. Tell the reader to ask their installer.

`CLAUDE.md` is the working history and the conventions. `ROADMAP.md` is the backlog.

## Contact

Jerry Tyrrell, geraldatyrrell@gmail.com
