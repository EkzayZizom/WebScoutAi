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
