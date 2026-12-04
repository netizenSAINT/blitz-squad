"""Build the 3 editions from the PLAYER artifact file.
   - web/index.html  : public site + Google Play app (no admin, no real-money offers, PWA)
   - admin.html / player.html : Claude-artifact editions (unchanged behaviour)"""
import sys,re
src=open(sys.argv[1] if len(sys.argv)>1 else 'player_latest.html').read()
assert src.count("/* player edition: no admin */")==1
base=src.replace("/* player edition: no admin */","if(u&&await u.isOwner()){ADMIN=true;$('#bAdmin').style.display='flex'}")
open('base.html','w').write(base)
PWA_HEAD=('<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#1b2a6b">'
          '<link rel="icon" href="icons/icon-192.png"><link rel="apple-touch-icon" href="icons/icon-192.png">'
          '<title>Blitz Squad</title>')
PLAY_PATCH="""<script>/* PLAY BUILD: no real-money purchases until Google Play Billing is integrated */
(function(){try{window.PLAY_BUILD=1;rmBtn=function(){return '<button class="btn" disabled>NOT AVAILABLE YET</button>'};
 const st=document.createElement('style');st.textContent='.rp,[data-rm],[data-sku]{display:none!important}';document.head.appendChild(st)}catch(e){}
 if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));})();</script>"""
web=src.replace("<head>","<head>"+PWA_HEAD,1).replace("</body>",PLAY_PATCH+"</body>",1)
web=re.sub(r"<title>[^<]*</title>(?=.*<title>)","",web,count=0,flags=re.S) if web.count('<title>')>1 else web
open('index.html','w').write(web)
print('ok', len(web))
