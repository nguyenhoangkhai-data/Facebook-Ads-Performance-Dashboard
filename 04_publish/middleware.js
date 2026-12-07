// Kiem tra ma PIN phia may chu truoc khi tra dashboard.
// PIN khong nam trong code: lay tu bien moi truong PIN_CODE (loai Sensitive) tren Vercel.
// Doi PIN = doi PIN_CODE roi deploy lai; moi ve cu tu het hieu luc.
export const config = { matcher: '/:path*', runtime: 'nodejs' };

const COOKIE = 'fbd_auth';
const MAX_AGE = 7 * 24 * 3600; // 7 ngay
const enc = new TextEncoder();
const NO_STORE = { 'cache-control': 'no-store, private' };

// Giong next() cua @vercel/functions: cho request di tiep toi file tinh
function next(headers) {
  const h = new Headers(headers || {});
  h.set('x-middleware-next', '1');
  return new Response(null, { headers: h });
}

async function hmac(key, msg) {
  const k = await crypto.subtle.importKey('raw', enc.encode(key), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const s = await crypto.subtle.sign('HMAC', k, enc.encode(msg));
  return [...new Uint8Array(s)].map(b => b.toString(16).padStart(2, '0')).join('');
}

function same(a, b) {
  if (typeof a !== 'string' || typeof b !== 'string' || a.length !== b.length) return false;
  let r = 0;
  for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return r === 0;
}

function readCookie(req, name) {
  const all = req.headers.get('cookie') || '';
  for (const part of all.split(';')) {
    const i = part.indexOf('=');
    if (i > 0 && part.slice(0, i).trim() === name) return part.slice(i + 1).trim();
  }
  return null;
}

async function hasTicket(req, secret, ver) {
  const v = readCookie(req, COOKIE);
  if (!v) return false;
  const [cv, exp, sig] = v.split('.');
  if (cv !== ver || !exp || !sig) return false;
  if (!(Number(exp) > Date.now() / 1000)) return false;
  return same(sig, await hmac(secret, 'auth|' + cv + '|' + exp));
}

// Dem lan sai theo IP (trong bo nho cua may chu). Lop chan chinh nen la luat Rate Limit cua Vercel Firewall.
const FAILS = new Map();
const LIMIT = 5, WINDOW = 10 * 60 * 1000;
function ipOf(req) {
  return (req.headers.get('x-real-ip') || (req.headers.get('x-forwarded-for') || '').split(',')[0] || 'unknown').trim();
}
function isLocked(ip) {
  const f = FAILS.get(ip);
  if (!f) return false;
  if (Date.now() - f.start > WINDOW) { FAILS.delete(ip); return false; }
  return f.n >= LIMIT;
}
function addFail(ip) {
  const now = Date.now();
  let f = FAILS.get(ip);
  if (!f || now - f.start > WINDOW) f = { start: now, n: 0 };
  f.n++;
  FAILS.set(ip, f);
  if (FAILS.size > 5000) FAILS.clear();
  return LIMIT - f.n;
}
const wait = ms => new Promise(r => setTimeout(r, ms));

const cookieAttrs = 'Path=/; HttpOnly; Secure; SameSite=Lax';

export default async function middleware(req) {
  const url = new URL(req.url);
  const code = process.env.PIN_CODE;
  const ver = String(process.env.PIN_VERSION || '1');
  const secret = 'ticket|' + code + '|' + (process.env.PIN_SECRET || '');
  if (!code || !/^\d{6}$/.test(code)) return new Response('Dashboard chua cau hinh PIN.', { status: 503, headers: NO_STORE });

  // Gui PIN
  if (url.pathname === '/__pin') {
    if (req.method !== 'POST') return new Response('Method Not Allowed', { status: 405, headers: NO_STORE });
    const ip = ipOf(req);
    if (isLocked(ip)) return new Response(JSON.stringify({ ok: false, locked: true }), { status: 429, headers: { ...NO_STORE, 'content-type': 'application/json' } });
    let pin = '';
    try { pin = String((await req.json()).pin || ''); } catch (e) { pin = ''; }
    const key = 'pin-check|' + (process.env.PIN_SECRET || '');
    const ok = /^\d{6}$/.test(pin) && same(await hmac(key, pin), await hmac(key, code));
    if (!ok) {
      const left = addFail(ip);
      await wait(800);
      return new Response(JSON.stringify({ ok: false, left: Math.max(left, 0) }), { status: left <= 0 ? 429 : 401, headers: { ...NO_STORE, 'content-type': 'application/json' } });
    }
    FAILS.delete(ip);
    const exp = Math.floor(Date.now() / 1000) + MAX_AGE;
    const sig = await hmac(secret, 'auth|' + ver + '|' + exp);
    return new Response(JSON.stringify({ ok: true }), {
      status: 200,
      headers: { ...NO_STORE, 'content-type': 'application/json', 'set-cookie': `${COOKIE}=${ver}.${exp}.${sig}; Max-Age=${MAX_AGE}; ${cookieAttrs}` },
    });
  }

  // Khoa lai: xoa ve
  if (url.pathname === '/__lock') {
    return new Response(null, { status: 303, headers: { ...NO_STORE, location: '/', 'set-cookie': `${COOKIE}=; Max-Age=0; ${cookieAttrs}` } });
  }

  if (await hasTicket(req, secret, ver)) return next(NO_STORE);

  if (url.pathname === '/' || url.pathname === '/index.html') {
    return new Response(PIN_PAGE, { status: 401, headers: { ...NO_STORE, 'content-type': 'text/html; charset=utf-8' } });
  }
  return new Response('Can nhap ma PIN.', { status: 401, headers: NO_STORE });
}

const PIN_PAGE = `<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Dashboard Facebook Ads</title>
<style>
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;background:#f5f6f8;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#1f2933}
.card{background:#fff;border-radius:16px;box-shadow:0 2px 12px rgba(0,0,0,.08);padding:32px 28px;width:min(360px,92vw);text-align:center}
h1{font-size:20px;margin:0 0 6px}p{margin:0;color:#5f6b7a;font-size:14px}
.wrap{position:relative;margin:24px auto 12px;width:max-content}
.boxes{display:flex;gap:8px}.box{width:40px;height:48px;border:1.5px solid #c9d0d8;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:22px}
.box.on{border-color:#2f6fde}.box.fill::after{content:"";width:12px;height:12px;border-radius:50%;background:#1f2933}
#pin{position:absolute;inset:0;opacity:0;width:100%;height:100%;font-size:16px;border:0}
#msg{min-height:20px;font-size:14px;color:#c0392b;margin-top:8px}
.shake{animation:sh .35s}@keyframes sh{0%,100%{transform:none}25%{transform:translateX(-8px)}75%{transform:translateX(8px)}}
</style></head><body>
<div class="card"><h1>Dashboard Facebook Ads</h1><p id="sub">Nhập mã PIN 6 số để xem</p>
<div class="wrap" id="wrap"><div class="boxes" id="boxes"></div>
<input id="pin" type="password" inputmode="numeric" autocomplete="one-time-code" maxlength="6" aria-label="Mã PIN 6 số" autofocus></div>
<div id="msg" role="alert"></div></div>
<script>
(function(){
var inp=document.getElementById('pin'),boxes=document.getElementById('boxes'),msg=document.getElementById('msg'),wrap=document.getElementById('wrap'),sub=document.getElementById('sub');
var MAX=5,WIN=10*60*1000,KEY='fbd_tries',busy=false;
for(var i=0;i<6;i++){var d=document.createElement('div');d.className='box';boxes.appendChild(d);}
function draw(){var v=inp.value;for(var i=0;i<6;i++){boxes.children[i].className='box'+(i<v.length?' fill':'')+(i===v.length&&document.activeElement===inp?' on':'');}}
function tries(){try{var t=JSON.parse(localStorage.getItem(KEY)||'null');if(!t||Date.now()-t.s>WIN)return{s:Date.now(),n:0};return t;}catch(e){return{s:Date.now(),n:0};}}
function save(t){try{localStorage.setItem(KEY,JSON.stringify(t));}catch(e){}}
function locked(){wrap.style.display='none';sub.textContent='Tạm khoá';msg.textContent='Bạn đã nhập sai quá 5 lần. Thử lại sau ít phút (tối đa 10 phút).';}
function bad(text){wrap.classList.remove('shake');void wrap.offsetWidth;wrap.classList.add('shake');inp.value='';draw();msg.textContent=text;}
inp.addEventListener('input',function(){inp.value=inp.value.replace(/\\D/g,'').slice(0,6);draw();if(inp.value.length===6)send();});
inp.addEventListener('focus',draw);inp.addEventListener('blur',draw);
document.addEventListener('click',function(){inp.focus();});
function send(){if(busy)return;busy=true;var pin=inp.value;
fetch('/__pin',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({pin:pin}),credentials:'same-origin'})
.then(function(r){busy=false;
 if(r.status===200){try{localStorage.removeItem(KEY);}catch(e){}msg.style.color='#1e7e34';msg.textContent='Đúng mã, đang mở dashboard...';location.replace('/');return;}
 if(r.status===429||r.status===403){locked();return;}
 r.json().then(function(j){var t=tries();t.n++;save(t);var left=(j&&typeof j.left==='number')?j.left:MAX-t.n;
 if(left<=0){locked();return;}
 bad('Mã PIN chưa đúng. Còn '+left+' lần thử.');}).catch(function(){bad('Mã PIN chưa đúng.');});})
.catch(function(){busy=false;bad('Không kết nối được. Kiểm tra mạng rồi thử lại.');});}
draw();
})();
</script></body></html>`;
