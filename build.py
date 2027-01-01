# Change MAIL, then run: python3 build.py
import json
D="https://onewordsearch.github.io/"; MAIL="hello@YOURDOMAIN.com"
def h2(t,*p): return f"<h2>{t}</h2>"+"".join(x if x.startswith("<") else f"<p>{x}</p>" for x in p)
def ul(*i,t="ul"): return f"<{t}>"+"".join(f"<li>{x}</li>" for x in i)+f"</{t}>"
def a(u,t): return f"<a href='{u}'>{t}</a>"
HOW=ul("<b>Scan the grid:</b> every puzzle hides one target word, 5 letters long in the daily challenge.","<b>Check every direction:</b> horizontal, vertical or diagonal, forwards or backwards.","<b>Select the word:</b> drag or swipe from the first letter to the last, or tap both ends.","<b>Use a hint if stuck:</b> reveal the first letter, the direction or the starting row before peeking at the solution.",t="ol")
TIPS=ul("<b>Look for rare letters first</b> such as Q, Z, X, J and V, then check around them.","<b>Scan for common pairs</b> such as TH, CH, SH, ST, ER, IN and AR, forwards and backwards.","<b>Don’t ignore reverse diagonals.</b> They are easy to miss on a first pass.","<b>Sweep in order:</b> rows, then columns, then diagonals.")
FAQ=[("What is One Word Search?","It is a word search that hides a single word and gives you no word list. You find it by reading the grid."),
("Is One Word Search free to play online?","Yes. It is free in your browser on desktop, tablet or mobile, with no account or app."),
("How many words are hidden in each puzzle?","One target word per grid. In the daily game it is a 5-letter word."),
("Can the hidden word be backwards or diagonal?","Yes. Check all eight directions."),
("Can I play One Word Search unlimited times?","Yes. Use "+a("unlimited.html","Unlimited Mode")+" for new grids, or the "+a("archive.html","archive")+" for past daily puzzles."),
("What if I’m stuck on today’s puzzle?","Use the Hint button, or see "+a("one-word-search-hint.html","today’s hint and solution")+"."),
("Is it a good word game for adults?","It suits anyone who wants a short break: a round has one goal and a timer, and Hard mode adds a bigger grid."),
("Are there Numbers and harder grids?","Yes. Try "+a("levels.html","Medium and Hard")+" or "+a("numbers.html","One Word Search Numbers")+".")]
HOME=("<p>Find the one hidden word in today’s grid. One Word Search is a fast, minimalist daily word puzzle in your browser, with no downloads, sign-ups or word lists. One 5-letter word is tucked inside the grid, running horizontally, vertically, diagonally or backwards.</p><p>Spot it, highlight the letters and come back tomorrow to keep your streak alive, or play as many grids as you like.</p>"
+h2("Choose how to play",ul("<b>Daily One Word Search:</b> a fresh puzzle every day. Race the clock, protect your streak and share your time without spoilers.",a("unlimited.html","Unlimited Mode")+": keep playing whenever you want a quick brain teaser.",a("archive.html","Puzzle Archive")+": catch up on past daily grids and beat your best times.",a("levels.html","Difficulty modes")+" and "+a("numbers.html","Numbers")+": bigger grids, longer words or digits."))
+h2("How to play One Word Search",HOW)+h2("Quick tips to spot the hidden word faster",TIPS,"More in the "+a("how-to-play.html","how to play guide")+".")
+h2("Frequently asked questions",*[f"<h3>{q}</h3><p>{x}</p>" for q,x in FAQ]))
def game(m):
    top={"archive":"<select id='day' aria-label='Puzzle date'></select>","levels":"<select id='level' aria-label='Difficulty'><option value='easy'>Easy (5×5)</option><option value='medium' selected>Medium (7×7, 6 letters)</option><option value='hard'>Hard (9×9, 7 letters)</option></select>"}.get(m,"")
    return f"""<section class="game" data-mode="{m}">{top}<p class="stat"><span id="meta"></span><span id="time">0:00</span></p><p id="goal"></p><div id="grid"></div><p id="msg" role="status"></p>
<div class="bar"><button id="hint">Hint</button><button id="share" hidden>Share time</button><button id="next">New grid</button></div><details><summary>Show solution (spoiler)</summary><button id="solve">Reveal answer on grid</button></details></section>"""
P=[("index.html","Daily","One Word Search – Free Daily Word Search Game","Play One Word Search free online. Find the one hidden 5-letter word in today’s grid, across, down, diagonal or backwards. No download or sign-up.","Play One Word Search Online Free","daily",HOME),
("unlimited.html","Unlimited","One Word Search Unlimited – Play Free Online","Play unlimited One Word Search grids online. A new hidden 5-letter word every time, free in your browser.","One Word Search Unlimited Online","unlimited",h2("No daily limit","Press New grid for another puzzle. When you want a shared challenge, go back to the "+a("index.html","daily puzzle")+".")),
("archive.html","Archive","One Word Search Archive – Past Daily Puzzles","Browse the One Word Search archive and replay earlier daily grids. Beat your best times.","One Word Search Archive","archive",h2("Replay past days","Choose a date above. The archive starts on 1 January 2027 and grows every day. Today’s grid is also on the "+a("index.html","home page")+".")),
("levels.html","Levels","One Word Search Hard, Medium and Easy Grids","Choose Easy, Medium or Hard One Word Search grids with longer hidden words and bigger boards.","Easy, Medium and Hard Grids","levels",h2("Choose your level","Easy hides 5 letters in a 5×5 grid, Medium 6 letters in 7×7 and Hard 7 letters in 9×9. Read the "+a("how-to-play.html","tips")+" before trying Hard.")),
("numbers.html","Numbers","One Word Search Numbers – Find the Number","Find the one hidden 5-digit number in the grid, forwards, backwards or diagonally. Free online.","One Word Search Numbers","numbers",h2("How Numbers works","The number to find is shown above the grid. It appears exactly once. Prefer letters? Play the "+a("index.html","daily word")+".")),
("one-word-search-hint.html","Today’s hint","One Word Search Hint Today and Solution","Get a spoiler-free One Word Search hint for today’s puzzle, or reveal the solution on the grid.","One Word Search Hint Today","daily",h2("Hint first, answer second","Press Hint up to three times: first letter, direction, then starting row. Open the solution toggle only if you want the answer. A solve after revealing it does not count toward your streak.","Learn to need fewer hints with "+a("how-to-play.html","these tips")+".")),
("how-to-play.html","How to play","How to Play One Word Search – Rules and Tips","Learn how to search one word: scan every direction, look for rare letters and common pairs, and select the word.","How to Play One Word Search","",HOW+h2("Tips",TIPS)+h2("Start playing","Try "+a("index.html","today’s puzzle")+" or "+a("unlimited.html","unlimited mode")+".")),
("about.html","About","About Us – One Word Search","About our free One Word Search puzzle site.","About Us","","<p>We offer a free single-word search: a "+a("index.html","daily puzzle")+", "+a("unlimited.html","unlimited grids")+", "+a("levels.html","difficulty levels")+" and "+a("numbers.html","numbers")+". Feedback is welcome on the "+a("contact.html","contact page")+".</p>"),
("contact.html","Contact","Contact Us – One Word Search","Send questions, bug reports or feedback about One Word Search.","Contact Us","",f"<p>Email <a href='mailto:{MAIL}?subject=One%20Word%20Search%20feedback'>{MAIL}</a>.</p>"),
("privacy-policy.html","Privacy","Privacy Policy – One Word Search","How One Word Search handles browser storage, hosting logs and email.","Privacy Policy","","<p>Last updated: 1 January 2027.</p>"+h2("What we collect","No accounts, advertising or analytics, and the site’s code sets no cookies.")+h2("Browser storage","Streaks and best times stay on your device. Clearing browser data removes them.")+h2("Hosting","GitHub Pages hosts the site and may log technical data such as IP addresses.")+h2("Email","If you email us, we use your address and message to reply.")),
("terms.html","Terms","Terms of Use – One Word Search","Terms for using the free One Word Search game.","Terms of Use","","<p>The game is free for personal use. Do not misuse the site. It is provided as is, may change or be unavailable, and to the extent the law allows we accept no liability for its use. Questions: "+a("contact.html","contact us")+".</p>")]
def links(f,items): return "".join(f"<a href='{p[0]}'{' aria-current=page' if p[0]==f else ''}>{p[1]}</a>" for p in items)
for f,name,title,desc,h1,m,body in P+[("404.html","Not found","Page Not Found – One Word Search","Page not found.","Page not found","","<p>"+a("index.html","Play One Word Search")+"</p>")]:
    url=D+("" if f=="index.html" else f)
    if f=="404.html": head=f'<meta name="robots" content="noindex"><base href="{D}">'
    else:
        ld={"@context":"https://schema.org","@type":"WebSite","name":"One Word Search","url":D} if f=="index.html" else {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":D},{"@type":"ListItem","position":2,"name":name,"item":url}]}
        head=f'<link rel="canonical" href="{url}"><script type="application/ld+json">{json.dumps(ld)}</script>'
    crumb="" if f=="index.html" else f"<p class='crumb'>{a('index.html','Home')} / {name}</p>"
    main=f"<h1>{h1}</h1>{game(m)}<article>{body}</article>" if m else f"<article><h1>{h1}</h1>{body}</article>"
    js="<script src='words.js'></script><script src='game.js'></script>" if m else ""
    open(f,"w",encoding="utf-8").write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">{head}
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<link rel="icon" href="favicon.svg"><link rel="stylesheet" href="style.css"></head><body>
<header><a class="logo" href="index.html">One Word Search</a><nav aria-label="Main">{links(f,P[:7])}</nav></header>
<main>{crumb}{main}</main><footer>{links(f,P)}<p>© 2027 One Word Search</p></footer>{js}</body></html>
""")
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{D+('' if p[0]=='index.html' else p[0])}</loc></url>" for p in P)+"</urlset>")
open("robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {D}sitemap.xml\n")
