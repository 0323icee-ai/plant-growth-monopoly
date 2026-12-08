#!/usr/bin/env python3
"""Build-time PWA enhancements; deploy output only, original authored HTML is untouched."""
import json, os, pathlib, re
root=pathlib.Path(__file__).resolve().parents[1]
page=root/'index.html'
html=page.read_text(encoding='utf-8')
sha=os.environ.get('GITHUB_SHA','local-test')[:8]
version='2.10.2'
meta={'pwaVersion':version,'version':version,'build':sha,'releaseDate':'2026-12-09','gameContent':'八張無編號實體 QR 卡、每局六位數共用代碼重新洗牌、資源結算後自動進入全螢幕生長鏡頭','notes':['八張 QR 卡改成無 A～H、無編號、無植物名稱','老師產生六位數共用局碼，四位玩家輸入相同代碼，開新局即可重新洗牌','每次按資源結算，手機全螢幕切至植物生長畫面並自動追蹤','支援返回資源操作，模型測試與正式遊戲入口保持分離','QR 相機及生長畫面仍需 iPhone 與 Android 實機測試']}
(root/'version.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')

# Insert controls in the actual HTML, not as a separate noninteractive screenshot.
controls='''<section id="app-release" aria-label="遊戲更新" style="display:flex;align-items:center;flex-wrap:wrap;gap:8px;margin:8px 14px;padding:10px 12px;border-radius:12px;background:#eef5ee;color:#21513a;font-size:13px"><strong id="app-version">植物成長大富翁 V2.10.2</strong><button type="button" id="check-app-update" style="border:1px solid #6b9b81;color:#21513a;background:white;border-radius:9px;padding:9px 12px;font:inherit;min-height:42px">檢查更新</button><span id="app-update-status" role="status" aria-live="polite">有網路時自動檢查更新；離線仍可遊玩。</span></section>'''
html=html.replace('V1.3 · 手機生長試玩版','V2.10 · PWA 離線版',1)
html=html.replace('V2.8 離線雙模式開發版','V2.10 離線版',1)
html=html.replace('<main>',controls+'\n<main>',1)

# The previously shipped camera stops refitting forever after any drag/rotation.
# Respect gestures briefly, then resume smooth auto-tracking, including after resource settlement.
old="let cameraUserZoom=false;\n controls.addEventListener('start',()=>{cameraUserZoom=true;});"
new="let cameraUserZoom=false, cameraOverrideUntil=0;\n  controls.addEventListener('start',()=>{cameraUserZoom=true;cameraOverrideUntil=performance.now()+2800;});"
if old not in html: raise SystemExit('Camera gesture anchor missing: do not deploy an unpatched game')
html=html.replace(old,new,1)
old="function followGrowth(progress,dt){\n  const f=desiredFrame(progress),alpha=1-Math.exp(-Math.max(.001,dt)*6);"
new="function followGrowth(progress,dt){\n   if(cameraUserZoom && performance.now()>cameraOverrideUntil)cameraUserZoom=false;\n   const f=desiredFrame(progress),alpha=1-Math.exp(-Math.max(.001,dt)*6);"
if old not in html: raise SystemExit('Growth follow anchor missing')
html=html.replace(old,new,1)
# A bit more breathing room for very narrow mobile portraits; keep smooth lerp for plant growth.
old="const aspectFactor=camera.aspect<1?Math.min(1.7,Math.pow(1/camera.aspect,.35)):1;"
new="const aspectFactor=camera.aspect<1?Math.min(2.05,Math.pow(1/camera.aspect,.55)):1;"
if old not in html: raise SystemExit('Camera aspect anchor missing')
html=html.replace(old,new,1)
# Explicit build version and check, without forcing a reload mid-game.
ui_js='''<script>
(()=>{'use strict';
const CURRENT_BUILD=__BUILD__, CURRENT_VERSION=__VERSION__;
const display=document.getElementById('app-version'),status=document.getElementById('app-update-status'),button=document.getElementById('check-app-update');
display.textContent='植物成長大富翁 V'+CURRENT_VERSION+' · '+CURRENT_BUILD;
let latest=null,applying=false,checking=false;
const set=(s)=>{status.textContent=s};
async function check(manual=false){
 if(checking)return;checking=true;
 if(!navigator.onLine){set('目前離線，仍可使用已安裝版本。');checking=false;return}
 if(manual)set('正在檢查新版…');
 try{
  const r=await fetch('./version.json?check='+Date.now(),{cache:'no-store',headers:{'Cache-Control':'no-cache'}});
  if(!r.ok)throw Error('版本檔無法取得');
  latest=await r.json();
  if(latest.build && latest.build!==CURRENT_BUILD){
   set('發現新版 V'+latest.version+'，按「下載新版」更新；更新前請先結束本回合。');
   button.textContent='下載新版';button.dataset.ready='1';
  }else{set('目前已是最新版本。');button.textContent='檢查更新';button.dataset.ready='0';}
 }catch(e){set('暫時無法查詢更新，離線遊戲不受影響。')}
 finally{checking=false}
}
async function apply(){
 if(applying)return;
 if(!('serviceWorker' in navigator)){set('此瀏覽器不支援離線更新。');return}
 applying=true;button.disabled=true;set('正在下載新版本，請保持網路連線…');
 try{
  const reg=await navigator.serviceWorker.ready;
  const activate=()=>{if(reg.waiting)reg.waiting.postMessage({type:'SKIP_WAITING'})};
  if(reg.waiting)activate();
  reg.addEventListener('updatefound',()=>{const w=reg.installing;if(w)w.addEventListener('statechange',()=>{if(w.state==='installed')activate()})});
  navigator.serviceWorker.addEventListener('controllerchange',()=>{if(applying)location.reload()},{once:true});
  await reg.update();
  if(reg.waiting)activate();
  set('新版安裝中；若未自動重新開啟，請稍後關閉再開啟 APP。');
  button.disabled=false;
  setTimeout(()=>{applying=false},15000);
 }catch(e){button.disabled=false;applying=false;set('更新未完成，請確認網路後重新按一次。')}
}
button.addEventListener('click',async()=>{if(button.dataset.ready==='1'){await apply();return}await check(true);if(button.dataset.ready==='1')button.textContent='下載新版'});
window.addEventListener('online',()=>check(false));
window.addEventListener('load',()=>{setTimeout(()=>check(false),1500)});
})();
</script>'''.replace('__BUILD__',json.dumps(sha)).replace('__VERSION__',json.dumps(version))
html=html.replace('</body>',ui_js+'</body>',1)
html=html.replace('</head>','<style>body.zj-home-active #app-release{display:none!important}</style></head>',1)
# Only inject once in deploy build; refuse double-injection.
page.write_text(html,encoding='utf-8')

# Unique worker byte content on EVERY deploy ensures updated offline cache on both iOS/Android.
worker='''const CACHE='plant-monopoly-__BUILD__';
const FILES=['./','./index.html','./version.html','./version.json','./manifest.webmanifest','./offline.html','./vendor/jsQR.js','./icons/icon-192.png','./icons/icon-512.png','./icons/apple-touch-icon.png','./cards/index.html','./cards/card-01.svg','./cards/card-02.svg','./cards/card-03.svg','./cards/card-04.svg','./cards/card-05.svg','./cards/card-06.svg','./cards/card-07.svg','./cards/card-08.svg'];
self.addEventListener('install',event=>event.waitUntil((async()=>{const c=await caches.open(CACHE);await c.addAll(FILES);await self.skipWaiting()})()));
self.addEventListener('message',event=>{if(event.data?.type==='SKIP_WAITING')self.skipWaiting()});
self.addEventListener('activate',event=>event.waitUntil((async()=>{const keys=await caches.keys();await Promise.all(keys.filter(k=>k.startsWith('plant-monopoly-')&&k!==CACHE).map(k=>caches.delete(k)));await self.clients.claim()})()));
self.addEventListener('fetch',event=>{
 const req=event.request;if(req.method!=='GET')return;
 const url=new URL(req.url);if(url.origin!==self.location.origin)return;
 if(url.pathname.endsWith('/version.json')){event.respondWith(fetch(req).catch(()=>caches.match('./version.json')));return}
 if(req.mode==='navigate'){event.respondWith((async()=>{
  const cache=await caches.open(CACHE);
  try{const net=await fetch(req);if(net.ok)await cache.put(req,net.clone());return net}
  catch{const found=await cache.match(req);if(found)return found;
   if(url.pathname.endsWith('/')||url.pathname.endsWith('/index.html'))return(await cache.match('./index.html'))||(await cache.match('./offline.html'));
   return(await cache.match('./offline.html'))||Response.error()}
 })());return}
 event.respondWith((async()=>{const cache=await caches.open(CACHE);const hit=await cache.match(req);if(hit)return hit;
  try{const net=await fetch(req);if(net.ok)await cache.put(req,net.clone());return net}catch{return Response.error()}
 })())
});
'''.replace('__BUILD__',sha)
(root/'sw.js').write_text(worker,encoding='utf-8')
print('Prepared V'+version,sha,'size',page.stat().st_size)
