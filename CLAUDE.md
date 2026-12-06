# PlanFit Kids site

Static site, no build toolchain. Source of truth: template.html + style.css + site.js. `python3 build.py` fills the gallery and writes index.html (never hand-edit index.html).
- img/m = 1200px webp (cards, lightbox), img/g = 520px thumbs. 90 illustrations from the 100-prompt pack (field-pattern tiles unused).
- Contact details (phones, email, Instagram, Ahmedabad) come from the client's mockups. The 12-program count in the mockup is not shown; only 8 named programs are listed.
- Deploy: GitHub Pages, branch main, root. Live: https://toprmrproducer.github.io/planfit-kids/
- Copy is draft: FAQ answers and "typical afternoon" steps are not client-approved. No testimonials, prices or safety claims on purpose.
- originals/: all 100 full-size illustrations (incl. 10 unused field-pattern tiles). prompts/: the 100 image prompts JSON and the client mockups.
