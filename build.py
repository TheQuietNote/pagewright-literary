import json,re,shutil,glob,os,html
SITE='https://pagewrightlit.com.ng'; APP='https://myplaywright.com.ng'; MAIL='pagewrightliterary@gmail.com'
WEB3_KEY='2ea7e12f-8f30-4fc5-aabe-f3e397b680c6'  # paste your free key from web3forms.com, or the contact form will not send
GA=''  # paste Google Analytics ID (G-XXXX) to switch analytics on
NAV=[('Home','/'),('About','/about/'),('Community','/community/'),('Studio','/studio/'),('Technology','/technology/'),('Contact','/contact/')]
def btn(t,u): return f'<a class="btn o" href="{u}">{t}</a>'
def sec(body,c=''): return f'<section class="{c}">{body}</section>'
def rows(items): return '<div class="rows">'+''.join(f'<div id="{i[3] if len(i)>3 else ""}"><h3>{i[0]}<span class="status">{i[1]}</span></h3><div>{i[2]}</div></div>' for i in items)+'</div>'
def shot(): return '<figure><img src="/assets/mypagewright.webp" width="1400" height="623" loading="lazy" alt="MyPagewright reader section showing recent writing"><figcaption>MyPagewright, the reader view.</figcaption></figure>'
ring='<svg viewBox="0 0 400 400" aria-hidden="true">'+''.join(f'<circle cx="200" cy="110" r="88" fill="none" stroke="{"#E47C70" if i%2 else "#F0B6A8"}" opacity=".55" transform="rotate({i*360/7:.1f} 200 200)"/>' for i in range(7))+'</svg>'
mark=f'<div class="mark">{ring}<img src="/assets/logo-dark.svg" alt="Pagewright Literary logo"></div>'
urls=[]
SEO={'/':('Pagewright Literary | Literary and Creative Enterprise, Nigeria','Publishing support for independent authors, creative services, a community for readers and writers, and MyPagewright. Based in Nigeria.'),
'/about/':('About Pagewright Literary | Nigerian Literary Enterprise','What Pagewright Literary is, why it exists, and its vision for literature and creative enterprise in Africa and beyond.'),
'/community/':('Writing and Reading Community | Pagewright Literary','Join readers, writers and creatives for literary challenges, competitions, workshops, events and discussions.'),
'/studio/':('Self-Publishing Support in Nigeria | Pagewright Studio','Editing, book design, formatting, marketing and launch support for independent authors, plus creative services for brands.'),
'/technology/':('MyPagewright: Read, Write and Earn | Pagewright Literary','MyPagewright is a social reading and writing platform to publish, discover, read, connect and earn from literary content.'),
'/contact/':('Contact Pagewright Literary | Book a Call','Ask about book publishing support, creative services, partnerships or the talent network, or book a 30-minute call.')}
def page(path,title,desc,body,ld=None):
    title,desc=SEO.get(path,(title,desc))
    urls.append(path)
    nav=''.join(f'<a href="{u}"{" aria-current=page" if u==path else ""}>{n}</a>' for n,u in NAV)
    ld=ld or {"@context":"https://schema.org","@type":"Organization","name":"Pagewright Literary","alternateName":"PWL","url":SITE+"/","email":MAIL,"logo":SITE+"/assets/og.png","description":SEO["/"][1],"areaServed":"Africa"}
    crumbs={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":SITE+"/"},{"@type":"ListItem","position":2,"name":title.split(" | ")[0],"item":SITE+path}]}
    extra='' if path=='/' else f'<script type="application/ld+json">{json.dumps(crumbs)}</script>'
    if 'thanks' in path: extra+='<meta name="robots" content="noindex">' 
    ga=f'''<div id="cc" hidden><b>Cookies from Pagewright Literary.</b> We use Google Analytics cookies to count visits, only if you accept. You can change this on the Privacy Policy page. <button class="btn" data-c="yes">Accept</button><button class="btn" data-c="no">Reject</button></div><script>(()=>{{const box=document.getElementById("cc");let v;try{{v=localStorage.c}}catch(e){{}}const load=()=>{{const s=document.createElement("script");s.src="https://www.googletagmanager.com/gtag/js?id={GA}";document.head.append(s);window.dataLayer=[];window.gtag=function(){{dataLayer.push(arguments)}};gtag("js",new Date);gtag("config","{GA}")}};if(v=="yes")load();else if(!v)box.hidden=false;box.onclick=e=>{{const c=e.target.dataset.c;if(c){{try{{localStorage.c=c}}catch(x){{}}box.hidden=true;if(c=="yes")load()}}}}}})()</script>''' if GA else ''
    out=f'''<!doctype html><html lang="en-NG"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}/assets/og.png"><meta property="og:type" content="website"><meta property="og:site_name" content="Pagewright Literary"><meta property="og:locale" content="en_NG"><meta name="twitter:card" content="summary_large_image">{extra}<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="icon" href="/assets/logo-light.svg" type="image/svg+xml">
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,600&family=Manrope:wght@400;600;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="/assets/s.css"><script type="application/ld+json">{json.dumps(ld)}</script></head><body>
<header><a href="/"><img src="/assets/logo-light.svg" alt="Pagewright Literary"></a><nav aria-label="Main">{nav}<a class="prod" href="/#involved">Get involved</a></nav></header><main>{body}</main>
<footer><div class="split"><div><img src="/assets/logo-dark.svg" alt="Pagewright Literary"><p>A literary and creative enterprise. Literature, people, creativity and opportunity.</p></div>
<div><h3>Explore</h3>{''.join(f'<a href="{u}">{n}</a>' for n,u in NAV)}</div><div><h3>Business areas</h3>{''.join(f'<a href="/{v[3]}/">{v[0]}</a>' for v in V)}<a href="{APP}">MyPagewright</a></div>
<div><h3>Write to us</h3><a href="mailto:{MAIL}">{MAIL}</a><a href="/privacy-policy/">Privacy Policy</a><a href="/terms-of-use/">Terms of Use</a><p>© 2026 Pagewright Literary</p></div></div></footer>{ga}</body></html>'''
    d='dist'+path; os.makedirs(d,exist_ok=True); open(d+'index.html','w').write(out)

# Add a venture: add one line here
TALENT='https://docs.google.com/forms/d/e/1FAIpQLSevvind6H_OeZYliVCweTX5bDgiyUAy_-aUmdcliDDx17GW5g/viewform?usp=header'
JOIN='https://docs.google.com/forms/d/e/1FAIpQLScuhZRDIYlzqtBOu0EqQEhl2i9DCBFo04j59ZBvQ5XJ4E8YAA/viewform?usp=dialog'
CALL=btn('Book a call','https://calendly.com/pagewrightliterary/30min')
APPBTN=btn('Explore MyPagewright',APP)
V=[('Community','','','community'),('Studio','','','studio'),('Technology','','','technology')]
photo='<img class="photo" src="/assets/home.jpg" width="1600" height="1200" alt="A fountain pen resting on a handwritten notebook">'
def li(items,tag='ul',c=''): return f'<{tag} class="{c}">'+''.join(f'<li>{x}</li>' for x in items)+f'</{tag}>'
def split(a,b,c='',i=''): return f'<section class="{c}" id="{i}"><div class="split"><div>{a}</div><div>{b}</div></div></section>'
JOINBTN=btn('Join the community',JOIN); TALENTBTN=btn('Apply to join the talent network',TALENT)
BOOK=btn('Discuss your book','/contact/#publishing')+CALL; PROJECT=btn('Discuss a project','/contact/#services')+CALL
stats='<div class="stats">'+''.join(f'<div><b>{n}</b><span>{t}</span></div>' for n,t in [('200+','community members across Nigeria, Kenya, Rwanda and Zimbabwe'),('50,000+','organic brand reach'),('43','active paying MyPagewright users'),('15','creative professionals in the talent network')])+'</div>'
honours=rows([('AYEH Business Competition','Second runner-up','<p>₦1 million prize.</p>'),('LEAP Africa','Grant winner','<p>$1,000 for personal development, travel and training.</p>'),('SIP 2026','Fellow','<p>Representing the venture in the Creative Economy, EdTech, and Media and Publishing sectors.</p>')])
paths=rows([('Independent authors','','<p>Bring us a manuscript, or the start of one.</p>'+BOOK),('Brands and organisations','','<p>Tell us what you need made.</p>'+btn('Request creative services','/contact/#services')),('Creative professionals','','<p>Experienced or just starting out.</p>'+TALENTBTN),('Readers, writers and creatives','','<p>Come and take part.</p>'+JOINBTN),('Partners','','<p>Programmes, events and collaborations.</p>'+btn('Contact us','/contact/#partnership')+CALL),('Readers and writers online','','<p>Publish, discover and read.</p>'+APPBTN)])

home=(sec(f'<div><h1>Where literature, creativity and opportunity come together.</h1><p>Pagewright Literary is building an ecosystem for literature and creative enterprise, connecting people, talent, ideas and opportunities through community, creative support and technology.</p><a class="btn" href="/about/">Explore Pagewright Literary</a><a class="btn o" href="#involved">Get involved</a>{CALL}</div>{photo}','tl hero')
 +split('<h2>Talent is only the beginning.</h2>','<p>A good manuscript still needs an editor. A gifted designer still needs the brief. A reader with something to say needs a room to say it in. Pagewright Literary is a Nigerian enterprise building those rooms, support systems and openings, so literature and creative work can grow.</p>')
 +sec('<h2>Three parts, one purpose</h2>'+rows([('Community','People','<p>Where readers, writers and creatives meet and take part.</p>'+btn('Visit Community','/community/')),('Studio','Support','<p>Publishing support for independent authors, and creative services through a coordinated talent network.</p>'+btn('Visit Studio','/studio/')),('Technology','Tools','<p>Digital products for literary and creative needs, starting with MyPagewright.</p>'+btn('Visit Technology','/technology/'))]),'sf')
 +split('<h2>The people at the heart of it</h2>',f'<p>Reading and writing activities, creative challenges, competitions, workshops, events, discussions and chances to show your work. You do not have to be a writer to belong.</p>{JOINBTN}','dk')
 +split('<h2>For your book</h2><p>Support from manuscript to launch, and for three months after publication. You work with us as an independent author.</p>'+BOOK,'<h2>For your brand</h2><p>Writing, design, visual identity, photography, video and marketing, delivered by matched professionals and coordinated by us.</p>'+PROJECT)
 +split(f'<h2>MyPagewright</h2><p>Our first technology product: a social reading and writing platform where people publish, discover, read, connect and earn from literary content.</p>{APPBTN}',shot(),'sf')
 +split('<h2>Our approach</h2>','<p>Literature and creativity need more than talent. They need community, support, professional opportunity and technology that makes each easier to reach.</p>')
 +f'<section class="tl" id="involved"><h2>Find your way in</h2>{paths}</section>')
page('/','Pagewright Literary: literature, creativity and opportunity','A Nigerian literary and creative enterprise: community, independent publishing support, creative services and MyPagewright.',home)

page('/about/','About Pagewright Literary','What Pagewright Literary is, why it exists, its vision, mission and approach.',
 sec('<h1>A literary and creative enterprise, made in Nigeria.</h1>','tl')
 +sec(rows([('What we are','','<p>An organisation working where literature, creativity, community and technology meet.</p>'),('Why we exist','','<p>Creative work often stalls for want of people, support and opportunity. We want to close those gaps.</p>'),('Vision','','<p>To become a leading institution shaping the future of the literary and creative industry, originating from Africa and extending its influence globally.</p>'),('Mission','','<p>To create opportunities, develop creative talent, support literary and creative enterprise, and unlock the cultural and commercial potential of ideas and creative work.</p>'),('Philosophy','','<p>Each part should help the others: community surfaces talent and interest, Studio turns skill into finished work, and technology carries it further.</p>'),('Today','','<p>We operate through Community and Studio, supported by a distinct technology capability.</p>'),('Ahead','','<p>We hope to explore a training academy, our own publications and anthologies, poetry and literary collections, creative events, and adaptations into film and other formats. These are future opportunities and are not yet offered.</p>')]))
 +sec('<h2>Where we are</h2>'+stats,'dk')+sec('<h2>Recognition</h2>'+honours))

page('/community/','Community for readers, writers and creatives | Pagewright Literary','Challenges, competitions, workshops, events, discussions and membership.',
 split('<h1>A community for readers, writers and creatives</h1>',f'<p>For people who want to read, make, talk about and be around literature and creativity.</p>{JOINBTN}','tl')
 +sec('<h2>Who it is for</h2>'+rows([('Readers','','<p>Find books, conversation and people who read closely.</p>'),('Writers','','<p>Practise, share work and meet readers.</p>'),('Creatives','','<p>Connect, collaborate and discover opportunities.</p>')]))
 +sec('<h2>What happens here</h2>'+rows([('Read and write','','<p>Reading and writing activities, discussions and community programmes.</p>'),('Challenges and competitions','','<p>Creative and literary prompts that get work made.</p>'),('Workshops and events','','<p>Time to learn and meet.</p>'),('Showcase','','<p>Opportunities for members to present their work.</p>')]),'sf')
 +split('<h2>Membership</h2>',f'<p>Membership plans open exclusive experiences. Ask us what is currently available.</p>{btn("Ask about membership","/contact/")}{JOINBTN}','dk'))

journey=li([f'<b>{a}</b><br>{b}' for a,b in [('Conversation and assessment','We learn about you, your manuscript and your goals.'),('Development and editorial','Manuscript development, editing and proofreading.'),('Production and design','Book design and formatting.'),('Positioning and marketing','Author branding, publishing guidance and a marketing plan.'),('Publication and launch','Launch coordination and book marketing.'),('Three months after','Post-publication support, with the option to retain us for longer.')]],'ol','journey')
faq=[('Is Pagewright Literary a traditional publisher?','No. We support independent authors. We do not pay advances or recover them before you earn royalties.'),('How much does publishing support cost?','It depends on your project. You engage us for an agreed service fee or an agreed profit or revenue share.'),('Can you edit and design my book?','Yes. Support can include manuscript development, editing, proofreading, book design and formatting.'),('Do you help with book marketing?','Yes, including author branding, marketing and launch coordination, with three months of support after publication.'),('Do I need experience to join the talent network?','No. Emerging creatives are welcome. Joining does not guarantee project assignments.')]
faqld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
faqhtml=sec('<h2>Questions authors and creatives ask</h2>'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq))+f'<script type="application/ld+json">{json.dumps(faqld)}</script>'
page('/studio/','Studio: independent publishing support and creative services','Publishing support for independent authors, coordinated creative services and a talent network.',
 sec('<h1>Book publishing support and creative services in Nigeria</h1><p>Pagewright Studio gives books and creative projects the people they need.</p>','tl')
 +split(f'<h2>Publishing support for independent authors</h2><p>This is not traditional publishing. We do not pay advances or recover them before you earn royalties. You engage us for an agreed service fee, or an agreed profit or revenue share.</p>{BOOK}',journey,'','publishing')
 +split(f'<h2>Creative services</h2><p>For authors, brands and organisations. We match each project with suitable professionals and coordinate delivery.</p>{PROJECT}',rows([('Words','','<p>Copywriting, content, editing and proofreading.</p>'),('Identity and design','','<p>Graphic design, branding, visual identity and illustration.</p>'),('Image and film','','<p>Photography and videography.</p>'),('Audience','','<p>Social media, marketing and communications.</p>')]),'sf','services')
 +split(f'<h2>Join the talent network</h2><p>Emerging creatives are welcome, including those with little or no professional experience.</p>{TALENTBTN}','<p>You progress through demonstrated ability, practical assessments, mock projects, performance and reliability. Experienced professionals may be prioritised for complex work, while newer talent has a path to grow.</p><p><b>Joining does not guarantee assignments.</b> Matching depends on suitability, skills, assessments and performance.</p>','dk','talent')+faqhtml)

page('/technology/','Technology and MyPagewright | Pagewright Literary','MyPagewright, a social reading and writing platform by Pagewright Literary.',
 split('<h1>Technology that serves the work.</h1>','<p>We develop digital products that support our mission and meet needs in the literary and creative industries.</p>','tl')
 +split(f'<h2>MyPagewright</h2><p>Our first technology product is a social reading and writing platform for readers, writers and creators.</p>{APPBTN}',shot(),'sf')
 +sec(rows([('Readers','','<p>Discover and read literary work, join discussions and connect.</p>'),('Writers and creators','','<p>Publish, build a readership, earn from eligible content and sell digital literary products.</p>'),('The wider picture','','<p>It gives literary work a place to be found, read and paid for.</p>')])))

def moved(old,to):
    os.makedirs('dist'+old,exist_ok=True); open('dist'+old+'index.html','w').write(f'<!doctype html><meta charset="utf-8"><title>Page moved</title><link rel="canonical" href="{SITE}{to}"><meta http-equiv="refresh" content="0;url={to}"><a href="{to}">This page has moved.</a>')
moved('/ecosystem/','/about/'); moved('/ventures/','/studio/')

kinds=['General enquiry','Publishing support','Creative services','Partnership','Talent application']
page('/contact/','Contact Pagewright Literary','Send a business, publishing, media or partnership enquiry.',sec(f'<div class="split"><div><h1>Write to us</h1><p><a href="mailto:{MAIL}">{MAIL}</a></p><p>Prefer to talk? Book a 30-minute call.</p>{CALL}{btn("Join the community",JOIN)}{btn("Apply to the talent network",TALENT)}</div><form method="POST" action="https://api.web3forms.com/submit"><input type="hidden" name="access_key" value="{WEB3_KEY}"><input type="hidden" name="subject" value="Website enquiry"><input type="hidden" name="redirect" value="{SITE}/contact/thanks/"><input type="checkbox" name="botcheck" class="hp" tabindex="-1" aria-hidden="true"><label>Name<input name="name" required></label><label>Email<input type="email" name="email" required></label><label>Enquiry type<select name="type">'+''.join(f'<option>{k}</option>' for k in kinds)+'</select></label><label>Message<textarea name="message" rows="6" required minlength="20"></textarea></label><button class="btn">Send message</button></form></div><script>{const i=["publishing","services","partnership"].indexOf(location.hash.slice(1));if(i>-1)document.querySelector("select[name=type]").selectedIndex=i+1}</script>'))
page('/contact/thanks/','Message sent','Your message has been sent.',sec(f'<h1>Message sent</h1><p>Thank you for writing to Pagewright Literary.</p>{btn("Return home","/")}'))
def legal(path,title,desc,parts): page(path,title,desc,sec(f'<h1>{title}</h1><p>Last updated 22 December 2026.</p>'+''.join(f'<h2>{h}</h2><p>{t}</p>' for h,t in parts)))
legal('/privacy-policy/','Privacy Policy','How Pagewright Literary handles personal data on this website.',[
('Who we are',f'Pagewright Literary is responsible for personal data collected through this website. Contact: {MAIL}. This policy follows the Nigeria Data Protection Act 2023 and the General Application and Implementation Directive 2025. MyPagewright is a separate platform with its own privacy terms.'),
('What we collect','Your name, email address, enquiry type and message when you use the contact form, and anything you email to us. Our hosting and font providers receive technical data such as your IP address and browser type when pages load. Please do not send sensitive personal data through the form.'),
('Why, and on what basis','We use enquiry data to reply and to follow up, based on your request and our legitimate interest in handling enquiries. We use technical data to deliver and protect the site. Analytics cookies are used only with your consent. We do not sell personal data.'),
('Community and talent applications','These are collected through Google Forms, so what you enter there is processed by Google and used to handle your application.'),
('Booking a call','Calls are booked through Calendly, which processes the details you enter there to schedule the meeting.'),
('Who processes it','GitHub (hosting), Web3Forms (form delivery and storage of submissions), Google (fonts, email, and analytics if you accept it). These providers may process data outside Nigeria, and such transfers must meet the conditions in the Act.'),
('How long we keep it','Enquiries are kept for up to 24 months after our last contact, unless a continuing relationship or legal duty requires longer.'),
('Your rights','You may ask to access, correct, delete or receive a copy of your data, object to or restrict its use, and withdraw consent at any time. Email us. You may also complain to the Nigeria Data Protection Commission.'),
('Cookies','We set no analytics cookies unless you accept them. <a href="#" onclick="try{localStorage.removeItem(\'c\')}catch(e){}location.reload();return false">Change your cookie choice</a>.'),
('Children and security','This site is not directed at children under 18. We limit access to enquiry data and use encrypted connections, though no system is completely secure.'),
('Changes','We will post changes here with a new date.')])
legal('/terms-of-use/','Terms of Use','Terms for using the Pagewright Literary website.',[
('Acceptance','By using this website you agree to these terms. If you do not agree, please do not use it.'),
('Our content','Text, design, the name and the logo belong to Pagewright Literary or its licensors. You may share links and quote briefly with credit. Other reuse needs written permission.'),
('Information only','Content is general information and may change. A description of a venture, especially one in development or a long-term ambition, is not an offer or a promise.'),
('Enquiries and submissions','Sending an enquiry creates no contract or partnership. Services are agreed separately in writing. Do not send manuscripts or confidential material unless we ask for them; sending work does not transfer your rights in it.'),
('Acceptable use','Do not misuse the site, attempt unauthorised access, send spam or unlawful material, or disrupt its operation.'),
('Links and other platforms','Linked sites, including MyPagewright, have their own terms.'),
('Liability','The site is provided as available. To the extent the law allows, we are not liable for indirect loss from using it. Nothing here limits rights that cannot lawfully be limited.'),
('Law and contact',f'The laws of the Federal Republic of Nigeria apply. Questions: {MAIL}.')])
shutil.copytree('assets','dist/assets',dirs_exist_ok=True)
open('dist/sitemap.xml','w').write('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}{u}</loc><lastmod>2026-12-28</lastmod></url>' for u in urls if 'thanks' not in u)+'</urlset>')
open('dist/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
open('dist/404.html','w').write('<!doctype html><meta charset=utf-8><title>Page not found</title><p>Page not found. <a href="/">Go to the homepage</a>.')
print(len(urls),'pages')
