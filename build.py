import json,re,shutil,glob,os,html
SITE='https://pagewrightlit.com.ng'; APP='https://myplaywright.com.ng'; MAIL='pagewrightliterary@gmail.com'
WEB3_KEY='2ea7e12f-8f30-4fc5-aabe-f3e397b680c6'  # paste your free key from web3forms.com, or the contact form will not send
GA=''  # paste Google Analytics ID (G-XXXX) to switch analytics on
NAV=[('Home','/'),('About','/about/'),('Our Ecosystem','/ecosystem/'),('Ventures','/ventures/'),('Contact','/contact/')]
def btn(t,u): return f'<a class="btn o" href="{u}">{t}</a>'
def sec(body,c=''): return f'<section class="{c}">{body}</section>'
def rows(items): return '<div class="rows">'+''.join(f'<div id="{i[3] if len(i)>3 else ""}"><h3>{i[0]}<span class="status">{i[1]}</span></h3><div>{i[2]}</div></div>' for i in items)+'</div>'
def shot(): return '<figure><img src="/assets/mypagewright.webp" width="1400" height="623" loading="lazy" alt="MyPagewright reader section showing recent writing"><figcaption>MyPagewright, the reader view.</figcaption></figure>'
ring='<svg viewBox="0 0 400 400" aria-hidden="true">'+''.join(f'<circle cx="200" cy="110" r="88" fill="none" stroke="{"#E47C70" if i%2 else "#F0B6A8"}" opacity=".55" transform="rotate({i*360/7:.1f} 200 200)"/>' for i in range(7))+'</svg>'
mark=f'<div class="mark">{ring}<img src="/assets/logo-dark.svg" alt="Pagewright Literary logo"></div>'
urls=[]
def page(path,title,desc,body,ld=None):
    urls.append(path)
    nav=''.join(f'<a href="{u}"{" aria-current=page" if u==path else ""}>{n}</a>' for n,u in NAV)
    ld=ld or {"@context":"https://schema.org","@type":"Organization","name":"Pagewright Literary","url":SITE,"email":MAIL}
    ga=f'''<div id="cc" hidden><b>Cookies from Pagewright Literary.</b> We use Google Analytics cookies to count visits, only if you accept. You can change this on the Privacy Policy page. <button class="btn" data-c="yes">Accept</button><button class="btn" data-c="no">Reject</button></div><script>(()=>{{const box=document.getElementById("cc");let v;try{{v=localStorage.c}}catch(e){{}}const load=()=>{{const s=document.createElement("script");s.src="https://www.googletagmanager.com/gtag/js?id={GA}";document.head.append(s);window.dataLayer=[];window.gtag=function(){{dataLayer.push(arguments)}};gtag("js",new Date);gtag("config","{GA}")}};if(v=="yes")load();else if(!v)box.hidden=false;box.onclick=e=>{{const c=e.target.dataset.c;if(c){{try{{localStorage.c=c}}catch(x){{}}box.hidden=true;if(c=="yes")load()}}}}}})()</script>''' if GA else ''
    out=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}/assets/og.png"><meta property="og:type" content="website"><link rel="icon" href="/assets/logo-dark.svg">
<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:opsz@6..96&family=EB+Garamond:ital@0;1&family=Marcellus&display=swap" rel="stylesheet"><link rel="stylesheet" href="/assets/s.css"><script type="application/ld+json">{json.dumps(ld)}</script></head><body>
<header><a href="/"><img src="/assets/logo-light.svg" alt="Pagewright Literary"></a><nav aria-label="Main">{nav}<a class="prod" href="{APP}">MyPagewright</a></nav></header><main>{body}</main>
<footer><div class="split"><div><img src="/assets/logo-dark.svg" alt="Pagewright Literary"><p>Building an ecosystem for the literary and creative industry.</p></div>
<div><h3>Explore</h3>{''.join(f'<a href="{u}">{n}</a>' for n,u in NAV)}</div><div><h3>Ventures</h3>{''.join(f'<a href="/ventures/#{v[3]}">{v[0]}</a>' for v in V)}<a href="{APP}">MyPagewright</a></div>
<div><h3>Write to us</h3><a href="mailto:{MAIL}">{MAIL}</a><a href="/privacy-policy/">Privacy Policy</a><a href="/terms-of-use/">Terms of Use</a><p>© 2026 Pagewright Literary</p></div></div></footer>{ga}</body></html>'''
    d='dist'+path; os.makedirs(d,exist_ok=True); open(d+'index.html','w').write(out)

# Add a venture: add one line here
V=[('Creative Services','Operating','<p>Connects clients with independent creative professionals for editing, proofreading, ghostwriting, writing, cover design, formatting and audio production. We coordinate the talent and the delivery of each project.</p>'+btn('Discuss a project','/contact/'),'creative-services'),
('Independent Publishing','Operating','<p>Supports authors through manuscript development, publishing coordination, production, positioning and distribution, with an eye on the commercial potential of the work.</p>'+btn('Send a publishing enquiry','/contact/'),'publishing'),
('Media and Culture','In development','<p>A literary and cultural media operation: editorial publications, industry coverage, criticism, interviews, conversations and cultural programming.</p>'+btn('Media enquiries','/contact/'),'media'),
('Technology and Digital Products','MyPagewright is live','<p>Where we develop and run digital products. MyPagewright is our social reading and writing platform.</p>'+btn('Visit MyPagewright',APP)+shot(),'technology'),
('Intellectual Property and New Ventures','Long-term ambition','<p>Developing original intellectual property, which may include books, stories, characters, story worlds, audio productions and adaptations, exploring its commercial possibilities and building new ventures.</p>'+btn('Propose a partnership','/contact/'),'ip')]

N=[('People and talent','Writers, editors, designers and other creative professionals find work and one another.'),('Ideas and IP','Original work is developed, owned and carried into new forms.'),('Enterprise','Businesses give creative work a way to sustain itself.'),('Publishing','Manuscripts receive editorial care and become books.'),('Technology','Digital products connect work with readers.'),('Media and culture','Criticism, interviews and programming give work a public life.'),('Audiences','Readers and opportunities complete the circle and begin it again.')]
import math
pts=[(260+190*math.sin(i*2*math.pi/7),260-190*math.cos(i*2*math.pi/7)) for i in range(7)]
def two(s):
    w=s.split(); return s if len(w)<2 else f'{w[0]}<tspan x="X" dy="19">{" ".join(w[1:])}</tspan>'
svg='<svg viewBox="0 0 520 520" aria-label="Seven connected parts of the ecosystem">'+''.join(f'<path d="M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}" stroke="#E47C70" opacity=".3"/>' for i,a in enumerate(pts) for b in pts[i+1:])+''.join(f'<g class="n" tabindex="0" role="button" data-d="{d}"><circle cx="{x:.0f}" cy="{y:.0f}" r="64"/><text x="{x:.0f}" y="{y-4:.0f}">{two(n).replace("X",f"{x:.0f}")}</text></g>' for (n,d),(x,y) in zip(N,pts))+'</svg>'
eco=sec(f'<div class="eco"><div><h2>Each part feeds the others</h2><p>A writer may get editorial support, develop a manuscript, publish a book, reach readers digitally, appear in literary media and later take the story into wider commercial forms.</p><p id="eco" aria-live="polite"><em>Select a circle to see its part.</em></p></div>{svg}</div><script>document.querySelectorAll(".n").forEach(g=>{{const f=()=>{{document.querySelectorAll(".n").forEach(o=>o.classList.remove("on"));g.classList.add("on");eco.textContent=g.dataset.d}};g.onclick=f;g.onkeydown=e=>{{if(e.key=="Enter"||e.key==" "){{e.preventDefault();f()}}}}}})</script>','dk')

page('/','Pagewright Literary: an ecosystem for literature and creativity','Pagewright Literary builds ventures, products and opportunities for the literary and creative industry.',
 sec(f'<div><h1>Building an ecosystem for the literary and creative industry.</h1><p>We connect creative people, original ideas, publishing, media and technology so that each opens opportunities for the others. African in foundation, global in outlook.</p>{btn("About the company","/about/")}<a class="btn" href="/ventures/">See our ventures</a></div><img src="/assets/home.jpg" width="1600" height="1200" alt="A fountain pen resting on a handwritten notebook" style="display:block;width:100%;height:auto">','tl hero')
 +sec('<h2>A company built around creative work</h2><p>Pagewright Literary develops businesses, products, opportunities, technology and intellectual property around literature and creative expression. We see these as one connected environment.</p>')+eco
 +sec('<h2>Our ventures</h2>'+rows([(v[0],v[1],f'<a href="/ventures/#{v[3]}">About {v[0]}</a>') for v in V]))
 +sec(f'<div class="split"><div><h2>MyPagewright, a Pagewright Literary product</h2><p>A social reading and writing platform that brings readers and writers together to discover, publish, read and engage with literary work.</p>{btn("Visit MyPagewright",APP)}</div>{shot()}</div>','sf')
 +sec('<h2>What we believe</h2><p>Literature deserves strong infrastructure. Creators should be able to own their ideas, build sustainable work around them and find institutions willing to invest in the industry’s future. Technology should widen that opportunity.</p>')
 +sec(f'<h2>Work with us</h2><p>Authors, writers, creative professionals, organisations, institutions, businesses and partners are welcome to write to us.</p>{btn("Start a conversation","/contact/")}','dk')
+sec(f'{mark}<h2>One ambition, many ways in</h2>{btn("Explore Pagewright Literary","/about/")}<a class="btn" href="/ventures/">See our ventures</a>','dk close'))

page('/about/','About Pagewright Literary','Our story, vision, mission, philosophy and values.',
 sec('<h1>Who we are</h1><p>Pagewright Literary is a company building an ecosystem for the literary and creative industry.</p>','tl')
 +sec(rows([('Our story','','<p>Pagewright Literary began with literature and creative expression at its centre. Its ambition has grown beyond any single service or product, towards a connected set of ventures that can develop together.</p>'),('Our vision','','<p>To become a leading institution shaping the future of the literary and creative industry, originating from Africa and extending its influence globally.</p>'),('Our mission','','<p>To build a connected ecosystem that creates opportunities, develops creative enterprise, supports talent, and unlocks the cultural and commercial potential of ideas and intellectual property.</p>'),('Our philosophy','','<p>The industry needs stronger connections and infrastructure, more opportunities, sustainable business models and institutions willing to invest in its future. Talent alone should not have to carry all of that.</p>')]))
 +sec('<h2>Our values</h2>'+rows([(a,'',f'<p>{b}</p>') for a,b in [('Creativity with intention','We make things for a reason and attend to their craft.'),('Industry development','We want our work to strengthen the field around it.'),('Ownership and originality','Original ideas and the rights in them matter.'),('Opportunity','We look for ways to open doors for talent.'),('Excellence','We hold the work to a high standard.'),('Possibility','We build with room for what comes next.')]]),'sf'))

page('/ecosystem/','Our ecosystem | Pagewright Literary','How talent, publishing, media, technology and IP support one another.',sec('<h1>One connected environment</h1><p>We are building parts that pass work, people and opportunity to one another.</p>')+eco+sec(rows([(n,'',f'<p>{d}</p>') for n,d in N])))
page('/ventures/','Ventures: creative services, independent publishing and media','Pagewright Literary ventures and their current stage.',sec('<h1>Our ventures</h1><p>Some are working now; others are still being built. Each says which.</p>','tl')+''.join(f'<section class="band {c}" id="{v[3]}"><div class="split"><h2>{v[0]}</h2><div><span class="status">{v[1]}</span>{v[2]}</div></div></section>' for v,c in zip(V,['','sf','dk','tl','sf'])))

kinds=['General','Business','Partnerships','Creative professionals','Authors and publishing','Media','Technology and product']
page('/contact/','Contact Pagewright Literary','Send a business, publishing, media or partnership enquiry.',sec(f'<div class="split"><div><h1>Write to us</h1><p><a href="mailto:{MAIL}">{MAIL}</a></p></div><form method="POST" action="https://api.web3forms.com/submit"><input type="hidden" name="access_key" value="{WEB3_KEY}"><input type="hidden" name="subject" value="Website enquiry"><input type="hidden" name="redirect" value="{SITE}/contact/thanks/"><input type="checkbox" name="botcheck" class="hp" tabindex="-1" aria-hidden="true"><label>Name<input name="name" required></label><label>Email<input type="email" name="email" required></label><label>Enquiry type<select name="type">'+''.join(f'<option>{k}</option>' for k in kinds)+'</select></label><label>Message<textarea name="message" rows="6" required minlength="20"></textarea></label><button class="btn">Send message</button></form></div>'))
page('/contact/thanks/','Message sent','Your message has been sent.',sec(f'<h1>Message sent</h1><p>Thank you for writing to Pagewright Literary.</p>{btn("Return home","/")}'))
def legal(path,title,desc,parts): page(path,title,desc,sec(f'<h1>{title}</h1><p>Last updated 22 December 2026.</p>'+''.join(f'<h2>{h}</h2><p>{t}</p>' for h,t in parts)))
legal('/privacy-policy/','Privacy Policy','How Pagewright Literary handles personal data on this website.',[
('Who we are',f'Pagewright Literary is responsible for personal data collected through this website. Contact: {MAIL}. This policy follows the Nigeria Data Protection Act 2023 and the General Application and Implementation Directive 2025. MyPagewright is a separate platform with its own privacy terms.'),
('What we collect','Your name, email address, enquiry type and message when you use the contact form, and anything you email to us. Our hosting and font providers receive technical data such as your IP address and browser type when pages load. Please do not send sensitive personal data through the form.'),
('Why, and on what basis','We use enquiry data to reply and to follow up, based on your request and our legitimate interest in handling enquiries. We use technical data to deliver and protect the site. Analytics cookies are used only with your consent. We do not sell personal data.'),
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
open('dist/sitemap.xml','w').write('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}{u}</loc></url>' for u in urls if 'thanks' not in u)+'</urlset>')
open('dist/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
open('dist/404.html','w').write('<!doctype html><meta charset=utf-8><title>Page not found</title><p>Page not found. <a href="/">Go to the homepage</a>.')
print(len(urls),'pages')
