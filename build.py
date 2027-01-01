"""Build the static contact card and approved rate card for GitHub + Cloudflare Pages."""
from pathlib import Path
import base64, re, shutil
from urllib.parse import quote

root=Path(__file__).resolve().parent
exports=root/'exports'
public=root/'public'
assets=public/'assets'
for folder in [assets,public/'contact',public/'rates',exports]:
    folder.mkdir(parents=True,exist_ok=True)
for filename in ['coastmark-logo.svg','coastmark-icon.svg','coastmark-emblem.svg','TrajanPro-Regular.woff','DMSans-Regular.woff','DMSans-Medium.woff']:
    if not (assets/filename).is_file():
        raise FileNotFoundError('Missing supplied brand asset: '+filename)

def data_url(path,mime):
    return 'data:'+mime+';base64,'+base64.b64encode(path.read_bytes()).decode()

paths={
 'GLOBE':'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0ZM3 12h18M12 3c-4 5-4 13 0 18 4-5 4-13 0-18Z',
 'BOX':'M3 7 12 2l9 5v10l-9 5-9-5V7Zm0 0 9 5 9-5M12 12v10M7.5 4.5l9 5v5',
 'PHONE':'M5 3h4l2 5-3 2a14 14 0 0 0 6 6l2-3 5 2v4c0 1-1 2-2 2C9 21 3 15 3 5c0-1 1-2 2-2Z',
 'CHAT':'M21 11a9 9 0 0 1-9 9 10 10 0 0 1-4-.9L3 21l1.9-5A9 9 0 1 1 21 11Z',
 'MAIL':'M3 5h18v14H3V5Zm0 0 9 8 9-8',
 'PIN':'M19 10c0 5-7 12-7 12S5 15 5 10a7 7 0 1 1 14 0ZM15 10a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z',
 'INSTAGRAM':'M7 3h10a4 4 0 0 1 4 4v10a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4V7a4 4 0 0 1 4-4Zm9 9a4 4 0 1 1-8 0 4 4 0 0 1 8 0ZM17.5 6.5h.01',
 'SHARE':'M8 12 16 7M8 12l8 5M8 12a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0ZM21 5.5a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0Zm0 13a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0Z',
 'SAVE':'M12 3v11m-4-4 4 4 4-4M4 16v5h16v-5',
 'CHEVRON':'m9 5 7 7-7 7'
}
template=(root/'src/contact.html').read_text()
for name,path in paths.items():
    svg=f'<svg class="icon {"chevron" if name=="CHEVRON" else ""}" width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{path}"/></svg>'
    template=template.replace('__'+name+'__',svg)
template=template.replace('__JS__',(root/'src/contact.js').read_text())
css=(root/'src/contact.css').read_text()

vcard='\r\n'.join([
 'BEGIN:VCARD','VERSION:3.0','FN:Coastmark Packaging','N:Coastmark Packaging;;;;',
 'ORG:Chandana Enterprises','TITLE:Packaging enquiries',
 'TEL;TYPE=WORK,VOICE,PREF:+919603024242','TEL;TYPE=WORK,VOICE:+918897057155',
 'EMAIL;TYPE=INTERNET,WORK:roja@coastmark.in','URL:https://www.coastmark.in/',
 r'ADR;TYPE=WORK:;;Plot No. 13\, APIIC MSME Park\, Gurrampalem;Visakhapatnam;Andhra Pradesh;531173;India',
 r'NOTE:Coastmark Packaging is a brand of Chandana Enterprises.\nInstagram: https://www.instagram.com/coastmark.in/\nGoogle Maps: https://share.google/UruRHiLxT8yyGRaLc',
 'END:VCARD',''
])
# RFC-style folding keeps each physical vCard line at no more than 75 bytes.
folded=[]
for line in vcard.split('\r\n'):
    while len(line.encode())>75:
        cut=75
        while len(line[:cut].encode())>75:cut-=1
        folded.append(line[:cut]);line=' '+line[cut:]
    folded.append(line)
vcard='\r\n'.join(folded)
(public/'contact/coastmark.vcf').write_bytes(vcard.encode())

def build_contact(standalone):
    styles=css
    for marker,name in [('__TRAJAN__','TrajanPro-Regular'),('__DM__','DMSans-Regular'),('__DMM__','DMSans-Medium')]:
        src=data_url(assets/(name+'.woff'),'font/woff') if standalone else '../assets/'+name+'.woff'
        styles=styles.replace(marker,src)
    html=template.replace('__CSS__',styles)
    if standalone:
        svg=(assets/'coastmark-logo.svg').read_text();inner=svg[svg.index('>')+1:svg.rindex('</svg>')]
        symbol='<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute" aria-hidden="true"><defs><symbol id="contact-brand-logo" viewBox="0 0 564 135">'+inner+'</symbol></defs></svg>'
        logo='<svg class="brand-logo" viewBox="0 0 564 135" role="img" aria-label="Coastmark Packaging original icon and wordmark"><use href="#contact-brand-logo"/></svg>'
        emblem=(assets/'coastmark-emblem.svg').read_text();emblem_inner=emblem[emblem.index('>')+1:emblem.rindex('</svg>')]
        symbol+='<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute" aria-hidden="true"><defs><symbol id="contact-location-emblem" viewBox="0 0 346 346">'+emblem_inner+'</symbol></defs></svg>'
        html=html.replace('__EMBLEM__','<svg class="emblem-art" viewBox="0 0 346 346" role="img" aria-label="Coastmark Packaging circular emblem"><use href="#contact-location-emblem"/></svg>')
        html=html.replace('__SYMBOL__',symbol).replace('__LOGO__',logo).replace('href="coastmark.vcf"','href="data:text/vcard;charset=utf-8,'+quote(vcard,safe='')+'"')
        html=html.replace('href="../rates/"','href="Coastmark_Digital_Rate_Card.html"')
        html=re.sub(r'<link rel="icon"[^>]*>','',html)
    else:
        html=html.replace('__EMBLEM__','<img class="emblem-art" src="../assets/coastmark-emblem.svg" width="116" height="116" alt="Coastmark Packaging circular emblem">')
        html=html.replace('__SYMBOL__','').replace('__LOGO__','<img class="brand-logo" src="../assets/coastmark-logo.svg" width="300" height="72" alt="Coastmark Packaging original icon and wordmark">')
    assert not re.search(r'__[A-Z]+__',html)
    return html

(public/'contact/index.html').write_text(build_contact(False))
(exports/'Coastmark_Contact_Card.html').write_text(build_contact(True))

# Always keep the embedded initial list in sync with customer selling prices.
rates_json=(root/'data/coastmark-rates.json').read_text()
rates_html=(root/'src/rates.html').read_text()
rates_html,count=re.subn(r'(<script id="initial-rates" type="application/json">)[\s\S]*?(</script>)',lambda m:m.group(1)+rates_json+m.group(2),rates_html)
assert count==1,'Expected exactly one embedded initial price list'
(public/'rates/index.html').write_text(rates_html)
shutil.copyfile(root/'data/coastmark-rates.json',public/'rates/coastmark-rates.json')
(public/'index.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="0;url=contact/"><title>Coastmark Packaging</title><p><a href="contact/">Contact Coastmark</a> · <a href="rates/">View the rate card</a></p></html>')
(public/'404.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found · Coastmark</title><style>body{max-width:600px;margin:15vh auto;padding:24px;background:#fbf8f0;color:#302d28;font:18px/1.6 Arial,sans-serif}a{color:#92513b}</style><h1>Let’s get you to the right place.</h1><p><a href="/contact/">Contact Coastmark</a> · <a href="/rates/">View the rate card</a></p></html>')
(public/'_redirects').write_text('/ /contact/ 302\n/contact-card /contact/ 301\n/rate-card /rates/ 301\n')
(public/'_headers').write_text('/rates/coastmark-rates.json\n  Cache-Control: no-store\n\n/contact/coastmark.vcf\n  Content-Type: text/vcard; charset=utf-8\n  Content-Disposition: attachment; filename="Coastmark-Packaging.vcf"\n\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n')
print('Built /contact/ and /rates/, shared vector logos/fonts, vCard and standalone contact HTML.')
