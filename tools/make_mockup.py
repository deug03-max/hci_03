# design/prototype.html 에서 작업용 표시를 뺀 최종 목업(design/mockup.html)을 만든다.
# prototype.html 은 건드리지 않는다. 프로토타입을 고친 뒤 다시 실행:  python3 tools/make_mockup.py
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
s = (ROOT / "design/prototype.html").read_text(encoding="utf8")


def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit(f"바꿀 곳을 찾지 못했어요 ({c}곳): {a[:80]}")
    s = s.replace(a, b)


LOGO = ('<svg width="72" height="72" viewBox="0 0 512 512" role="img" aria-label="수덕자리 로고" style="border-radius:20px">'
        '<rect width="512" height="512" rx="112" fill="#1f3a8a"/><rect x="136" y="200" width="240" height="44" rx="14" fill="#fff"/>'
        '<rect x="164" y="244" width="28" height="132" rx="10" fill="#fff"/><rect x="320" y="244" width="28" height="132" rx="10" fill="#fff"/>'
        '<circle cx="256" cy="136" r="38" fill="#e8553f"/></svg>')

# 머리말
rep('<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>수덕자리 프로토타입</title>',
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n<title>수덕자리</title>\n'
    '<meta name="theme-color" content="#1f3a8a">')

# 휴대폰 화면 하나만 꽉 차게: 화면마다 안에서 스크롤하고, 팝업은 휴대폰 화면 안에만 덮인다
rep('.device{width:390px;max-width:100%;min-height:780px;margin:24px auto;background:var(--bg);border-radius:28px;box-shadow:0 8px 30px rgba(0,0,0,.12);overflow:hidden;position:relative}',
    'html,body{height:100%;overflow:hidden;overscroll-behavior:none}\n'
    'a,button,input,label{-webkit-tap-highlight-color:transparent;touch-action:manipulation}\n'
    '.device{position:relative;transform:translateZ(0);width:min(100vw,calc(100dvh * 390 / 844));height:100vh;height:100dvh;margin:0 auto;background:var(--bg);overflow:hidden}\n'
    '@media (max-width:520px){html,body{background:var(--bg)}.device{width:100vw}}')
rep('.screen{display:none;min-height:780px}', '.screen{display:none;height:100%;overflow-y:auto;-webkit-overflow-scrolling:touch}.screen:focus{outline:none}')
rep('.topbar{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:56px;padding:0 20px;',
    '.topbar{position:sticky;top:0;z-index:10;display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:calc(56px + env(safe-area-inset-top));padding:env(safe-area-inset-top) 20px 0;')
rep('.bottom{position:sticky;bottom:0;padding:12px 20px 20px;', '.bottom{position:sticky;bottom:0;z-index:5;padding:12px 20px calc(20px + env(safe-area-inset-bottom));')
rep('.dim{position:absolute;inset:0;', '.dim{position:fixed;inset:0;z-index:40;')
rep('.pop{width:100%;', '.pop{width:100%;max-height:calc(100% - 48px);overflow:auto;')
rep('#toast{position:fixed;left:50%;top:64px;', '#toast{position:fixed;z-index:50;left:50%;top:calc(64px + env(safe-area-inset-top));')
rep('<div style="position:relative;height:560px;overflow:hidden;background:#111">',
    '<div style="position:relative;height:calc(100% - 56px - 84px);min-height:360px;overflow:hidden;background:#111">')
rep('<section class="screen" id="3.3" data-name="테이블 QR 스캔" style="background:#000;color:#fff;position:relative">',
    '<section class="screen" id="3.3" data-name="테이블 QR 스캔" style="background:#000;color:#fff;position:relative;overflow:hidden">')

# 작업용 표시 빼기: 화면 목록, 주석
rep('<button id="idx">화면 목록</button><div id="list"></div>\n', '')
s = re.sub(r'<!--.*?-->\n?', '', s, flags=re.S)
rep(' // 시연: 2인석은 점심시간에 모두 찬 상태', '')
rep('const S=[...document.querySelectorAll(".screen")],L=document.getElementById("list"),T=document.getElementById("toast");\n'
    'L.innerHTML=S.map(s=>`<a href="#${s.id}">${s.id} ${s.dataset.name||""}</a>`).join("");\n'
    'document.getElementById("idx").onclick=()=>L.classList.toggle("on");\n',
    'const S=[...document.querySelectorAll(".screen")],T=document.getElementById("toast");\n')
rep('function show(){const id=decodeURIComponent(location.hash.slice(1));const t=S.find(s=>s.id===id)||S[0];if(id&&!S.some(s=>s.id===id))toast("아직 만들지 않은 화면이에요");S.forEach(s=>s.classList.toggle("on",s===t));L.classList.remove("on");window.scrollTo(0,0)}',
    'function show(){const id=decodeURIComponent(location.hash.slice(1));const t=S.find(s=>s.id===id)||S[0];S.forEach(s=>s.classList.toggle("on",s===t));document.title=(t===S[0]?"":t.dataset.name+" | ")+"수덕자리";t.scrollTop=0;if(window.paintUnder)paintUnder(t.id)}')

# 1.0 로그인: 로고 자리
rep('<div style="width:72px;height:72px;border-radius:20px;background:var(--bg2);border:1px solid var(--line);display:flex;align-items:center;justify-content:center;font-size:12px;color:var(--sub)">로고 자리</div>', LOGO)

# 4.1 불편 신고: 위치 자리와 메모 글
rep('<div class="ph" style="height:52px">내 자리(C3) 기준 또는 지도에서 선택</div>',
    '<div class="card" style="display:flex;align-items:center;gap:12px;padding:12px 14px">'
    '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="var(--main)" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
    '<span style="flex:1"><b style="font-size:16px"><span data-bk="ids">C3, C5</span> 테이블 주변</b><br><span class="small">지금 이용 중인 내 자리 기준이에요</span></span></div>')
rep('<p class="small" style="margin:0">신고는 관리자에게 전달돼요. 처리 방식은 아직 정하지 않았어요.</p>',
    '<p class="small" style="margin:0">신고는 수덕전 관리 담당자에게 바로 전달돼요. 사진을 함께 올리면 더 빨리 확인할 수 있어요.</p>')

# 4.2, 2.1 팝업 뒤 회색 빈 상자: 실제로 그 뒤에 있는 화면(4.0, 3.0)을 그대로 보여 준다
rep('<div class="fake"><i style="height:150px"></i><i style="height:110px"></i><i style="height:48px"></i></div>',
    '<div data-under="4.0" aria-hidden="true" inert></div>')
rep('<div class="fake"><i style="height:20px;width:40%"></i><i style="height:44px"></i><i style="height:20px;width:50%"></i><i style="height:44px"></i><i style="height:20px;width:35%"></i><i style="height:240px"></i></div>',
    '<div data-under="3.0" aria-hidden="true" inert></div>')
under = r'''<script>
function paintUnder(id){const sec=document.getElementById(id);if(!sec)return;sec.querySelectorAll("[data-under]").forEach(box=>{
  const src=document.getElementById(box.dataset.under);box.innerHTML="";
  [...src.children].filter(c=>!c.classList.contains("topbar")&&c.tagName!=="SCRIPT"&&!c.classList.contains("dim")).forEach(c=>{const k=c.cloneNode(true);
    k.removeAttribute("id");k.querySelectorAll("[id]").forEach(e=>e.removeAttribute("id"));box.appendChild(k)})})}
</script>
'''
rep('<div id="toast"></div>\n', '<div id="toast" role="status" aria-live="polite"></div>\n' + under)

out = ROOT / "design/mockup.html"
out.write_text(s, encoding="utf8")
print("만듦:", out.relative_to(ROOT), len(s), "글자")
