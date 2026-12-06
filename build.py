import json,html
gal=json.load(open('/tmp/pf/gal.json'))
GAL=[g for g in gal if g[2] not in('field-pattern',)]
gal_html='\n'.join(f'<button class="gi{" more" if i>=24 else ""}" data-full="img/m/{g[0]}.webp" data-cap="{html.escape(g[1])}"><img src="img/g/{g[0]}.webp" alt="{html.escape(g[1])}, illustration" loading="lazy" width="520" height="{390 if g[2] not in("mascot",) else 520}"></button>' for i,g in enumerate(GAL))
WA='https://wa.me/919998596947?text=Hi%20PlanFit%20Kids%2C%20I%27d%20like%20to%20book%20a%20free%20trial.'
page=open('template.html').read().replace('{{GALLERY}}',gal_html).replace('{{WA}}',WA)
open('index.html','w').write(page)
