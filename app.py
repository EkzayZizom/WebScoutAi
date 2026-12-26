import json, os
import streamlit as st

try:
    for k, v in st.secrets.items():
        os.environ[k] = str(v)
except Exception:
    pass  # yerelde secrets dosyası olmayabilir
import core

st.set_page_config(page_title="WebScout AI", page_icon="🔎", layout="wide")
password = os.getenv("APP_PASSWORD")
if password and st.text_input("Parola", type="password") != password:
    st.stop()
core.init()
st.title("🔎 WebScout AI")

with st.sidebar:
    saved = [c for c in core.get_setting("categories", ["Oyun", "Eğlence"]) if c in core.CATEGORIES]
    cats = st.multiselect("Takip edilen kategoriler", list(core.CATEGORIES), default=saved)
    interests = st.text_input("Özel ilgi alanların", core.get_setting("interests", ""),
                              placeholder="ör. hayatta kalma oyunları, pixel art")
    only_tr = st.toggle("Yalnızca Türkçe kaynak", core.get_setting("only_tr", False))
    def save():
        core.set_setting("categories", cats)
        core.set_setting("interests", interests)
        core.set_setting("only_tr", only_tr)
    if st.button("💾 Ayarları kaydet", use_container_width=True):
        save()
        st.success("Kaydedildi.")
    if st.button("🌐 Şimdi tara", use_container_width=True,
                 disabled=not (cats and os.getenv("AI_API_KEY"))):
        save()
        box = st.empty()
        core.scan(cats, max_ai=8, log=box.info)
    st.divider()
    cat = st.selectbox("Kategori", ["Tümü"] + list(core.CATEGORIES))
    kind = st.selectbox("Tür", ["Tümü", "Web sitesi", "YouTube", "Forum"])
    search = st.text_input("Arşivde ara").lower()
    fav_only = st.checkbox("Yalnızca favoriler")

rows = core.q("SELECT url,title,category,kind,language,score,analysis,found_at,favorite FROM items "
              "WHERE state='aktif' ORDER BY score DESC, found_at DESC")
rows = [r for r in rows
        if cat in ("Tümü", r[2]) and kind in ("Tümü", r[3])
        and search in f"{r[0]} {r[1]} {r[6]}".lower() and (r[8] or not fav_only)
        and (not only_tr or r[4] == "Türkçe")]

PER_PAGE = 20
pages = max(1, -(-len(rows) // PER_PAGE))
page = st.number_input(f"{len(rows)} kayıt · sayfa (toplam {pages})", 1, pages, 1)
icons = {"YouTube": "▶️", "Forum": "💬", "Web sitesi": "🌐"}
cols = st.columns(2)

for i, (url, title, category, k, lang, score, analysis, found, fav) in enumerate(
        rows[(page - 1) * PER_PAGE:page * PER_PAGE]):
    a = json.loads(analysis)
    with cols[i % 2].container(border=True):
        dot = "🟢" if score >= 80 else "🟡" if score >= 70 else "🟠"
        st.link_button(f"{icons.get(k, '🌐')} {title[:55]}", url, use_container_width=True)
        st.caption(f"{dot} {score}/100 · {category} · {lang}")
        summary = a.get("summary", "")
        st.text(summary[:90] + ("…" if len(summary) > 90 else ""))
        left, mid, right = st.columns([3, 1, 1])
        with left.popover("Detay"):
            st.text(summary)
            for f in a.get("features", []):
                st.text(f"• {f}")
            for w in a.get("warnings", []):
                st.warning(w)
            st.caption("Alaka {} · Fayda {} · Güven {} · Özgünlük {} · Güncellik {}".format(
                *(a.get(x, "?") for x in core.WEIGHTS)))
            st.caption(f"Bulunma: {found}")
        if mid.button("★" if fav else "☆", key="f" + url):
            core.q("UPDATE items SET favorite=? WHERE url=?", (0 if fav else 1, url))
            st.rerun()
        if right.button("🗑", key="d" + url, help="Sil"):
            core.q("UPDATE items SET state='silindi' WHERE url=?", (url,))
            st.rerun()import json, os
import streamlit as st

try:
    for k, v in st.secrets.items():
        os.environ[k] = str(v)
except Exception:
    pass  # yerelde secrets dosyası olmayabilir
import core

st.set_page_config(page_title="WebScout AI", page_icon="🔎", layout="wide")
password = os.getenv("APP_PASSWORD")
if password and st.text_input("Parola", type="password") != password:
    st.stop()
core.init()
st.title("🔎 WebScout AI")

with st.sidebar:
    saved = [c for c in core.get_categories() if c in core.CATEGORIES]
    cats = st.multiselect("Takip edilen kategoriler", core.CATEGORIES, default=saved)
    if st.button("Kategorileri kaydet (otomatik tarama için)"):
        core.set_categories(cats)
        st.success("Kaydedildi.")
    if st.button("🌐 Şimdi tara", disabled=not (cats and os.getenv("AI_API_KEY"))):
        box = st.empty()
        core.scan(cats, max_ai=6, log=box.info)
    if not os.getenv("AI_API_KEY"):
        st.warning("AI_API_KEY ayarlanmamış.")
    st.divider()
    cat = st.selectbox("Kategori", ["Tümü"] + core.CATEGORIES)
    kind = st.selectbox("Tür", ["Tümü", "Web sitesi", "YouTube", "Forum"])
    search = st.text_input("Arşivde ara").lower()
    fav_only = st.checkbox("Yalnızca favoriler")

rows = core.q("SELECT url,title,category,kind,language,score,analysis,found_at,favorite FROM items "
              "WHERE state='aktif' ORDER BY score DESC, found_at DESC")
rows = [r for r in rows
        if cat in ("Tümü", r[2]) and kind in ("Tümü", r[3])
        and search in f"{r[0]} {r[1]} {r[6]}".lower() and (r[8] or not fav_only)]
st.subheader(f"Arşiv ({len(rows)})")

for url, title, category, k, lang, score, analysis, found, fav in rows[:100]:
    a = json.loads(analysis)
    with st.container(border=True):
        left, right = st.columns([6, 1])
        left.markdown(f"**{score}/100** · {category} · {k} · {lang} · {found}")
        left.link_button(title[:90], url)
        left.text(a.get("summary", ""))
        for f in a.get("features", []):
            left.text(f"• {f}")
        for w in a.get("warnings", []):
            left.warning(w)
        left.caption("Alaka {} · Fayda {} · Güven {} · Özgünlük {} · Güncellik {}".format(
            *(a.get(x, "?") for x in core.WEIGHTS)))
        if right.button("★" if fav else "☆", key="f" + url):
            core.q("UPDATE items SET favorite=? WHERE url=?", (0 if fav else 1, url))
            st.rerun()
        if right.button("Sil", key="d" + url):
            core.q("UPDATE items SET state='silindi' WHERE url=?", (url,))
            st.rerun()
