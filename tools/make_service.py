# design/prototype.html 을 바탕으로 실제 모바일 웹 서비스 형태(service/index.html)를 만든다.
# 프로토타입을 고친 뒤 다시 실행하면 서비스 파일도 같이 맞춰진다:  python3 tools/make_service.py
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "design/prototype.html").read_text(encoding="utf8")
s = src


def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit(f"바꿀 곳을 찾지 못했어요 ({c}곳): {a[:80]}")
    s = s.replace(a, b)


# 1. 머리말: 모바일 웹 앱 설정
rep('<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>수덕자리 프로토타입</title>',
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
    '<title>수덕자리</title>\n'
    '<meta name="description" content="수덕전 2층 점심 좌석 현황과 짧은 예약">\n'
    '<meta name="theme-color" content="#1f3a8a">\n'
    '<meta name="format-detection" content="telephone=no">\n'
    '<meta name="mobile-web-app-capable" content="yes">\n'
    '<meta name="apple-mobile-web-app-capable" content="yes">\n'
    '<meta name="apple-mobile-web-app-title" content="수덕자리">\n'
    '<meta name="apple-mobile-web-app-status-bar-style" content="default">\n'
    '<link rel="manifest" href="manifest.webmanifest">\n'
    '<link rel="icon" href="icon.svg" type="image/svg+xml">\n'
    '<link rel="apple-touch-icon" href="icon-192.png">')

# 2. 화면 틀: 휴대폰 모양 틀을 없애고 화면 전체를 쓴다
rep('.device{width:390px;max-width:100%;min-height:780px;margin:24px auto;background:var(--bg);border-radius:28px;box-shadow:0 8px 30px rgba(0,0,0,.12);overflow:hidden;position:relative}',
    'html{-webkit-text-size-adjust:100%;background:var(--bg)}\n'
    'body{background:var(--bg);overscroll-behavior-y:none}\n'
    'a,button,input{-webkit-tap-highlight-color:transparent;touch-action:manipulation}\n'
    '.device{width:100%;max-width:480px;min-height:100vh;min-height:100dvh;margin:0 auto;background:var(--bg);position:relative}\n'
    '@media (min-width:520px){html,body{background:#eceef1}.device{box-shadow:0 0 0 1px var(--line),0 8px 30px rgba(0,0,0,.08)}}')
rep('.screen{display:none;min-height:780px}', '.screen{display:none;min-height:100vh;min-height:100dvh}')
rep('#toast{position:fixed;left:50%;top:64px;', '#toast{position:fixed;left:50%;top:calc(64px + env(safe-area-inset-top));')
rep('.topbar{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:56px;padding:0 20px;',
    '.topbar{position:sticky;top:0;z-index:10;display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:calc(56px + env(safe-area-inset-top));padding:env(safe-area-inset-top) 20px 0;')
rep('.bottom{position:sticky;bottom:0;padding:12px 20px 20px;', '.bottom{position:sticky;bottom:0;z-index:5;padding:12px 20px calc(20px + env(safe-area-inset-bottom));')
rep('.dim{position:absolute;inset:0;', '.dim{position:fixed;inset:0;z-index:40;')
rep('.pop{width:100%;', '.pop{width:100%;max-width:420px;max-height:calc(100dvh - 48px);overflow:auto;')
rep('<div style="position:relative;height:560px;overflow:hidden;background:#111">',
    '<div style="position:relative;height:calc(100dvh - 56px - 84px - env(safe-area-inset-top) - env(safe-area-inset-bottom));min-height:380px;overflow:hidden;background:#111">')

# 3. 화면 목록 버튼(프로토타입용)을 없앤다
rep('<button id="idx">화면 목록</button><div id="list"></div>\n', '')
rep('<!-- 화면은 여기에 하나씩 추가: <section class="screen" id="1.0" data-name="홈"> ... </section> -->\n', '')
rep('const S=[...document.querySelectorAll(".screen")],L=document.getElementById("list"),T=document.getElementById("toast");\n'
    'L.innerHTML=S.map(s=>`<a href="#${s.id}">${s.id} ${s.dataset.name||""}</a>`).join("");\n'
    'document.getElementById("idx").onclick=()=>L.classList.toggle("on");\n',
    'const S=[...document.querySelectorAll(".screen")],T=document.getElementById("toast");\n')
rep('function show(){const id=decodeURIComponent(location.hash.slice(1));const t=S.find(s=>s.id===id)||S[0];if(id&&!S.some(s=>s.id===id))toast("아직 만들지 않은 화면이에요");S.forEach(s=>s.classList.toggle("on",s===t));L.classList.remove("on");window.scrollTo(0,0)}',
    'function show(){const id=decodeURIComponent(location.hash.slice(1));const t=S.find(s=>s.id===id)||S[0];S.forEach(s=>s.classList.toggle("on",s===t));document.title=(t===S[0]?"":t.dataset.name+" | ")+"수덕자리";window.scrollTo(0,0)}')

# 4. 로그인: 미리 채운 값과 로고 자리를 실제 모습으로
rep('placeholder="학번 8자리" autocomplete="username" class="num" value="20231234">',
    'placeholder="학번 8자리" autocomplete="username" class="num" enterkeyhint="next">')
rep('<span class="check on" id="sidCheck" role="img" aria-label="올바른 학번">', '<span class="check" id="sidCheck" role="img" aria-label="학번 확인 전">')
rep('<span class="help ok" id="sidHelp">올바른 학번 형식이에요</span>', '<span class="help" id="sidHelp">학번 8자리를 입력하세요</span>')
rep('autocomplete="current-password" value="password">', 'autocomplete="current-password" enterkeyhint="go">')
rep('<div style="width:72px;height:72px;border-radius:20px;background:var(--bg2);border:1px solid var(--line);display:flex;align-items:center;justify-content:center;font-size:12px;color:var(--sub)">로고 자리</div>',
    '<img src="icon.svg" alt="" width="72" height="72" style="border-radius:20px">')

# 5. 지금 시각 기준으로 동작
rep('<span class="small num">12:10 기준</span>', '<span class="small num" data-now>기준 시각</span>', 2)
rep('const clock=m=>{const t=12*60+10+m;', 'const clock=m=>{const d=new Date(),t=d.getHours()*60+d.getMinutes()+m;')
rep('if(!t0)t0=Date.now();', 't0=(window.BK&&window.BK.at)||t0||Date.now();')
rep('<span class="small num">체크인 12:15</span>', '<span class="small num" data-bk="ciTime">체크인</span>', 2)
rep('<p class="big num" style="font-size:48px">09:40</p><div class="bar"><i style="width:84%"></i></div><p class="small num" style="margin:0">마감 13:15, 최대 60분</p>',
    '<p class="big num" style="font-size:48px" id="useLeft">--:--</p><div class="bar"><i id="useBar" style="width:100%"></i></div><p class="small num" style="margin:0" id="useEnd"></p>')
rep('<div class="alert" style="display:flex;flex-direction:column;gap:6px"><p style="margin:0;font-weight:700;color:var(--accent-t)">이용 마감 10분 전이에요</p><p style="margin:0;font-size:15px">13:15에 이용이 끝나요. 정리를 시작해 주세요.</p>',
    '<div class="alert" id="useAlert" hidden style="display:flex;flex-direction:column;gap:6px"><p style="margin:0;font-weight:700;color:var(--accent-t)">이용 마감 10분 전이에요</p><p style="margin:0;font-size:15px" id="useAlertText">곧 이용이 끝나요. 정리를 시작해 주세요.</p>')
rep('<div class="kv"><span>예약 시각</span><b class="num">12:05</b></div><div class="kv"><span>취소 시각</span><b class="num">12:15</b></div>',
    '<div class="kv"><span>예약 시각</span><b class="num" data-bk="atTime"></b></div><div class="kv"><span>취소 시각</span><b class="num" data-bk="cancelTime"></b></div>')

# 6. 서비스 동작: 학번 기억, 예약 저장(새로고침해도 유지), 체크인과 이용 시간
service = r'''<script>
/* 서비스 동작: 예약은 이 휴대폰에만 저장된다 (서버 연결 전) */
(function(){
  const KEY="sudeokjari.booking",SID="sudeokjari.sid";
  const get=k=>{try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}};
  const put=(k,v)=>{try{v==null?localStorage.removeItem(k):localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
  const hm=t=>{const d=new Date(t);return d.getHours()+":"+String(d.getMinutes()).padStart(2,"0")};
  const set=(k,v)=>document.querySelectorAll('[data-bk="'+k+'"]').forEach(e=>e.textContent=v);
  document.querySelectorAll("[data-now]").forEach(e=>e.textContent=hm(Date.now())+" 기준");

  // 학번 기억 ('비밀번호 저장'을 켜면 학번을 기억하고, 비밀번호는 브라우저 저장 기능에 맡긴다)
  const sid=document.getElementById("sid"),save=document.getElementById("save");
  const saved=get(SID);if(saved){sid.value=saved;sid.dispatchEvent(new Event("input"))}
  document.getElementById("login").addEventListener("submit",()=>{if(/^\d{8}$/.test(sid.value)&&document.getElementById("pw").value)put(SID,save.getAttribute("aria-pressed")==="true"?sid.value:null)});

  // 예약 저장
  const orig=window.setBooking;
  window.setBooking=function(ids,name,people,min,at,ci){orig(ids,name,people,min);Object.assign(window.BK,{min:min||60,at:at||Date.now(),ci:ci||null});store()};
  function store(){const b=window.BK;put(KEY,b&&b.at?b:null);paint()}
  function clear(){window.BK=null;put(KEY,null)}
  function paint(){const b=window.BK;if(!b||!b.at)return;set("atTime",hm(b.at));set("cancelTime",hm(b.at+600000));if(b.ci)set("ciTime","체크인 "+hm(b.ci))}

  // 이용 시간
  let iv=null;
  function tick(){const b=window.BK;if(!b||!b.ci)return;const total=b.min*60000,left=Math.max(0,b.ci+total-Date.now()),s=Math.ceil(left/1000);
    document.getElementById("useLeft").textContent=String(Math.floor(s/60)).padStart(2,"0")+":"+String(s%60).padStart(2,"0");
    document.getElementById("useBar").style.width=(left/total*100)+"%";
    document.getElementById("useEnd").textContent="마감 "+hm(b.ci+total)+", 최대 "+b.min+"분";
    document.getElementById("useAlertText").textContent=hm(b.ci+total)+"에 이용이 끝나요. 정리를 시작해 주세요.";
    const al=document.getElementById("useAlert");if(left<=600000&&!b.alOk)al.hidden=false;
    if(left===0){clearInterval(iv);toast("이용 시간이 끝났어요. 정리하고 퇴실해 주세요")}}
  document.getElementById("alOk").addEventListener("click",()=>{if(window.BK){window.BK.alOk=true;store()}document.getElementById("useAlert").hidden=true});

  function route(){const h=location.hash,b=window.BK;
    if(h==="#4.0"){if(b&&!b.ci){b.ci=Date.now();store()}clearInterval(iv);tick();iv=setInterval(tick,1000)}else clearInterval(iv);
    if(h==="#4.2"||h==="#3.2")clear();
    if(h==="#3.1"&&b&&!b.ci&&Date.now()-b.at>=600000)location.replace("#3.2");}
  document.getElementById("cancelBtn").addEventListener("click",clear);
  addEventListener("hashchange",route);

  // 다시 열었을 때 진행 중인 예약으로
  const b=get(KEY);
  if(b&&b.at&&(b.ci?Date.now()<b.ci+b.min*60000:Date.now()-b.at<600000)){
    window.setBooking(b.ids,b.name,b.people,b.min,b.at,b.ci);window.BK.alOk=b.alOk;
    const want=b.ci?"#4.0":"#3.1";if(location.hash!==want&&location.hash!=="#3.3"&&location.hash!=="#4.1")location.replace(want);else dispatchEvent(new HashChangeEvent("hashchange"));
  }else if(b&&b.at&&!b.ci&&Date.now()-b.at<3600000){
    window.setBooking(b.ids,b.name,b.people,b.min,b.at,null);location.replace("#3.2");
  }else{put(KEY,null);if(["#3.1","#3.3","#4.0","#4.1","#4.2","#3.2"].includes(location.hash))location.replace("#1.0")}
  route();
})();
</script>
'''
rep('<div id="toast"></div>\n', '<div id="toast" role="status" aria-live="polite"></div>\n')
rep('</script></body></html>', '</script>\n' + service + '</body></html>')

out = ROOT / "service/index.html"
out.parent.mkdir(exist_ok=True)
out.write_text(s, encoding="utf8")
print("만듦:", out.relative_to(ROOT), len(s), "글자")
