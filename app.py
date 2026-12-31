"""Chinese Vocabulary Vault — 649 Chinese-English entries, offline study data.

Run: python -m streamlit run app.py
Deploy to Streamlit Community Cloud using app.py as the entry point.
"""
from __future__ import annotations

import csv
import html
import io
import random
import unicodedata
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "vocabulary.csv"
st.set_page_config(page_title="Chinese Vocabulary Vault", page_icon="学", layout="wide",
                   initial_sidebar_state="expanded")

@st.cache_data
def load_words():
    with DATA.open(encoding="utf-8-sig", newline="") as f:
        records = list(csv.DictReader(f))
    for row in records:
        row["id"] = int(row["id"])
        row["lesson"] = int(row["lesson"])
    return records

WORDS = load_words()
BY_ID = {w["id"]: w for w in WORDS}
LESSONS = sorted({w["lesson"] for w in WORDS})
CATEGORIES = sorted({w["category"] for w in WORDS})
S = st.session_state

CSS = """
<style>
:root{color-scheme:dark}
[data-testid="stAppViewContainer"]{
 background: radial-gradient(ellipse at 65% 0%,#132c36 0%,#0b111b 42%,#0b111b 100%);
}
[data-testid="stSidebar"]{background:#101925;border-right:1px solid #263343}
.block-container{max-width:1120px;padding-top:2.5rem;padding-bottom:3rem}
h1,h2,h3{letter-spacing:-.035em}
[data-testid="stHeader"]{background:rgba(11,17,27,.8)}
[data-testid="stSidebar"] .block-container{padding-top:1.5rem}
.brand{display:flex;align-items:center;gap:12px;margin-bottom:14px}
.brand-mark{font:700 25px/1.1 "Noto Sans CJK SC","Microsoft YaHei",sans-serif;background:#143f3c;color:#8bf2cf;
 border:1px solid #2a6f60;border-radius:14px;padding:10px 14px}
.brand-title{font-size:1.03rem;font-weight:750;color:#f4f8ff}
.brand-sub{font-size:.75rem;color:#9aadc4}
.hero{display:flex;justify-content:space-between;align-items:end;gap:16px;margin:0 0 22px}
.hero h1{font-size:clamp(1.85rem,4vw,3rem);margin:0;padding:0;color:#f6f8fc;line-height:1.13}
.hero p{margin:9px 0 0;color:#a8b9cb;font-size:.98rem}
.hero-title{max-width:780px}
.statline{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-bottom:24px}
.stat{background:#131e2b;border:1px solid #263547;border-radius:16px;padding:15px 19px}
.stat small{font-size:.78rem;color:#9aafc6}
.stat strong{display:block;font-size:1.72rem;line-height:1.25;margin-top:5px;color:#eff6ff}
.stat .mint{color:#83edc9}
.studycard{background:linear-gradient(155deg,#1c2d3b,#151f2e 70%);
 border:1px solid #33485c;border-radius:24px;min-height:316px;padding:24px 30px 26px;
 box-shadow:0 20px 50px rgba(0,0,0,.22);margin:6px 0 15px}
.card-head{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
.chip{display:inline-block;background:#243545;color:#b9cadb;border:1px solid #394c5c;border-radius:999px;
 padding:5px 12px;font-size:.75rem;line-height:1.2}
.chip.mint{border-color:#376b5e;color:#86e6cb;background:#183b38}
.card-center{display:flex;flex-direction:column;align-items:center;justify-content:center;
 text-align:center;min-height:240px;gap:13px}
.hanzi{font-family:"Noto Sans CJK SC","Microsoft YaHei","PingFang SC","Hiragino Sans GB",sans-serif;
 font-size:clamp(3rem,8vw,5rem);font-weight:650;line-height:1.24;overflow-wrap:anywhere;color:#f5fbff}
.english-front{font-size:clamp(1.6rem,4vw,2.7rem);font-weight:650;line-height:1.3;max-width:90%}
.pinyin{font-size:1.3rem;color:#84e5cb;letter-spacing:.025em}
.card-hint{font-size:.86rem;color:#9eafc4}
.meaning{font-size:clamp(1.25rem,3vw,1.85rem);font-weight:650;color:#f5f7f9}
.example{background:#101a27;border:1px solid #2b3b4b;
 border-radius:14px;padding:17px 19px;margin-top:7px;line-height:1.55}
.example small{color:#7ccbb5;font-size:.74rem;font-weight:700;text-transform:uppercase;letter-spacing:.07em}
.example .zh{font-family:"Noto Sans CJK SC","Microsoft YaHei","PingFang SC",sans-serif;
 color:#f3f7fc;font-size:1.22rem;margin:6px 0}
.example .en{color:#a9b9cd;font-size:.94rem}
[data-testid="stButton"] button,[data-testid="stDownloadButton"] button{border-radius:11px;min-height:44px;font-weight:600}
[data-testid="stButton"] button[kind="primary"]{background:#81e9c8;color:#0c2523;border-color:#81e9c8}
[data-testid="stButton"] button[kind="secondary"]{border-color:#34475a;background:#152331}
[data-testid="stButton"] button[kind="secondary"]:hover{border-color:#80e4c3;color:#b5f6e0}
[data-testid="stProgress"] > div > div > div{background:#7bdfc2}
[data-testid="stMetricValue"]{color:#b2fae1}
.studyline{display:flex;justify-content:space-between;gap:10px;font-size:.87rem;color:#9db0c5;margin:6px 0}
.dict-row{font-size:1.2rem}
@media (max-width:650px){
.block-container{padding-top:1.5rem;padding-left:.9rem;padding-right:.9rem}
.stat{padding:12px 10px}.stat strong{font-size:1.35rem}
.stat small{font-size:.68rem}.statline{gap:6px}
.studycard{padding:19px 15px;min-height:280px}
.card-center{min-height:205px}.hero{margin-bottom:15px}
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

def esc(value):
    return html.escape(str(value), quote=True)

def normalized(value):
    # Allows pinyin searches without tone marks ("xue" matches xué).
    return "".join(ch for ch in unicodedata.normalize("NFD", str(value).casefold())
                   if not unicodedata.combining(ch))

def csv_bytes(records):
    output = io.StringIO()
    fields = ["id", "lesson", "category", "hanzi", "pinyin", "english", "example_zh", "example_en"]
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(records)
    return output.getvalue().encode("utf-8-sig")

def filter_words(lessons, categories, keyword, status_filter, progress):
    q = normalized(keyword.strip())
    return [w for w in WORDS
            if (not lessons or w["lesson"] in lessons)
            and (not categories or w["category"] in categories)
            and (not q or q in normalized(" ".join(w[k] for k in
                  ("hanzi", "pinyin", "english", "example_zh", "example_en"))))
            and (status_filter == "All cards" or progress.get(w["id"], "New") == status_filter)]

def clear_card():
    S.card_open = False

def move(step):
    if S.deck:
        S.card_index = (S.card_index + step) % len(S.deck)
    clear_card()

def mark(status):
    if S.deck:
        S.progress[S.deck[S.card_index]] = status
    move(1)

def shuffle_deck():
    random.shuffle(S.deck)
    S.card_index = 0
    clear_card()

def reset_session():
    S.progress = {}
    S.quiz_attempted = 0
    S.quiz_correct = 0
    S.quiz = None
    S.deck_signature = None
    clear_card()

defaults = dict(progress={}, deck=[], deck_signature=None, card_index=0, card_open=False,
                quiz=None, quiz_attempted=0, quiz_correct=0, quiz_token=0)
for key, value in defaults.items():
    if key not in S:
        S[key] = value

with st.sidebar:
    st.markdown("""<div class="brand"><div class="brand-mark">学</div><div>
        <div class="brand-title">Vocabulary Vault</div><div class="brand-sub">Chinese → English</div></div></div>""",
        unsafe_allow_html=True)
    mode = st.radio("Study mode", ["Flashcards", "Word library", "Quick quiz"], label_visibility="collapsed")
    st.divider()
    st.subheader("Study filters")
    lessons = st.multiselect("Lessons", LESSONS, format_func=lambda l: f"Lesson {l:02d}", placeholder="All 23 lessons")
    categories = st.multiselect("Categories", CATEGORIES, placeholder="All categories")
    query = st.text_input("Search", placeholder="Hanzi, pinyin or English")
    status_filter = st.selectbox("Review status", ["All cards", "New", "Review again", "Mastered"])
    if mode == "Flashcards":
        direction = st.radio("Card direction", ["Chinese → English", "English → Chinese"], on_change=clear_card)
        show_pinyin = st.toggle("Pinyin on Chinese front", value=True)
    else:
        direction = "Chinese → English"
        show_pinyin = True
    st.divider()
    st.caption("Progress is independent for each visitor and stays in the current session.")
    with st.expander("Manage progress"):
        if S.progress:
            progress_csv = io.StringIO()
            writer = csv.writer(progress_csv)
            writer.writerow(["card_id", "status"])
            writer.writerows(sorted(S.progress.items()))
            st.download_button("Export my progress", progress_csv.getvalue(), "review_progress.csv", "text/csv",
                               width="stretch")
        upload = st.file_uploader("Restore progress CSV", type=["csv"], label_visibility="collapsed")
        if upload is not None and st.button("Restore progress", width="stretch"):
            try:
                imported = {}
                for r in csv.DictReader(io.StringIO(upload.getvalue().decode("utf-8-sig"))):
                    card_id, status = int(r["card_id"]), r["status"]
                    if card_id not in BY_ID or status not in ("Mastered", "Review again"):
                        raise ValueError("Invalid card ID or status")
                    imported[card_id] = status
                S.progress = imported
                S.deck_signature = None
                st.success("Progress restored.")
            except (ValueError, KeyError, UnicodeError):
                st.error("Please select a progress CSV exported from this app.")
        st.button("Reset progress", on_click=reset_session, width="stretch")

filtered = filter_words(lessons, categories, query, status_filter, S.progress)
ids = tuple(w["id"] for w in filtered)
signature = (tuple(lessons), tuple(categories), normalized(query.strip()), status_filter)
# Retain shuffled order across reruns; rebuild when filters change. Remove cards
# from a status-filtered deck when their status changes, preserving the next card.
if S.deck_signature != signature:
    S.deck = list(ids)
    S.deck_signature = signature
    S.card_index = 0
    clear_card()
    S.quiz = None
else:
    current = S.deck[S.card_index] if S.deck else None
    valid = set(ids)
    S.deck = [i for i in S.deck if i in valid]
    existing = set(S.deck)
    S.deck += [i for i in ids if i not in existing]
    if S.deck:
        if current in S.deck:
            S.card_index = S.deck.index(current)
        else:
            S.card_index = min(S.card_index, len(S.deck) - 1)
            clear_card()
    else:
        S.card_index = 0

mastered = sum(v == "Mastered" for v in S.progress.values())
review = sum(v == "Review again" for v in S.progress.values())
st.markdown(f"""
<div class="hero"><div class="hero-title">
<h1>Chinese Vocabulary Vault</h1>
<p>Lessons 01–23 · Chinese–English self-study</p></div></div>
<div class="statline">
  <div class="stat"><small>Total vocabulary</small><strong>{len(WORDS)}</strong></div>
  <div class="stat"><small>Mastered</small><strong class="mint">{mastered}</strong></div>
  <div class="stat"><small>Review again</small><strong>{review}</strong></div>
</div>""", unsafe_allow_html=True)

if not filtered and not (mode == "Quick quiz" and S.quiz and S.quiz["checked"]):
    st.info("No matching words. Change the lesson, category, search or review filters.")
    st.stop()

if mode == "Flashcards":
    card_id = S.deck[S.card_index]
    w = BY_ID[card_id]
    status = S.progress.get(card_id, "New")
    st.markdown(f"""<div class="studyline"><span>Flashcard {S.card_index+1} of {len(S.deck)}</span>
    <span>{sum(S.progress.get(i)=="Mastered" for i in S.deck)} mastered in this deck</span></div>""", unsafe_allow_html=True)
    st.progress((S.card_index + 1)/len(S.deck))
    if direction == "Chinese → English":
        front = f'<div class="hanzi">{esc(w["hanzi"])}</div>'
        if show_pinyin or S.card_open:
            front += f'<div class="pinyin">{esc(w["pinyin"])}</div>'
        if S.card_open:
            front += f'<div class="meaning">{esc(w["english"])}</div>'
        else:
            front += '<div class="card-hint">Recall the English meaning</div>'
    else:
        front = f'<div class="english-front">{esc(w["english"])}</div>'
        if S.card_open:
            front += f'<div class="hanzi">{esc(w["hanzi"])}</div><div class="pinyin">{esc(w["pinyin"])}</div>'
        else:
            front += '<div class="card-hint">Recall the Chinese word</div>'
    example = ""
    if S.card_open:
        example = f'<div class="example"><small>Example sentence</small><div class="zh">{esc(w["example_zh"])}</div><div class="en">{esc(w["example_en"])}</div></div>'
    st.markdown(f"""<div class="studycard">
      <div class="card-head"><div><span class="chip">Lesson {w["lesson"]:02d}</span>
      <span class="chip">{esc(w["category"])}</span></div><span class="chip mint">{esc(status)}</span></div>
      <div class="card-center">{front}</div>{example}</div>""", unsafe_allow_html=True)
    if S.card_open:
        a, b, c = st.columns(3)
        a.button("Review again", on_click=mark, args=("Review again",), width="stretch")
        b.button("Hide answer", on_click=clear_card, width="stretch")
        c.button("Mastered  ✓", type="primary", on_click=mark, args=("Mastered",), width="stretch")
    else:
        st.button("Reveal answer & example", type="primary", width="stretch",
                  on_click=lambda: S.update(card_open=True))
    prev, shuf, nxt = st.columns(3)
    prev.button("← Previous", on_click=move, args=(-1,), width="stretch")
    shuf.button("Shuffle deck", on_click=shuffle_deck, width="stretch")
    nxt.button("Next →", on_click=move, args=(1,), width="stretch")
    st.caption("Choose Review again or Mastered after revealing the answer. Use the Review status filter to focus on difficult words.")

elif mode == "Word library":
    st.subheader(f"Word library · {len(filtered)} matching cards")
    st.download_button("Download filtered vocabulary CSV", csv_bytes(filtered),
                       "chinese_english_vocabulary.csv", "text/csv", width="content")
    st.dataframe([{"Lesson": w["lesson"], "Category": w["category"], "Hanzi": w["hanzi"],
                    "Pinyin": w["pinyin"], "English": w["english"], "Chinese example": w["example_zh"],
                    "English example": w["example_en"], "Status": S.progress.get(w["id"], "New")}
                   for w in filtered], hide_index=True, height=560, width="stretch")

else:
    def new_question():
        candidates = [w for w in filtered if not S.quiz or w["id"] != S.quiz["id"]]
        w = random.choice(candidates or filtered)
        answers = [w["english"]]
        # Prefer distractors in the selected categories; fall back to the complete database.
        pool = list(filtered)
        random.shuffle(pool)
        fallback = list(WORDS)
        random.shuffle(fallback)
        for other in pool + fallback:
            if other["english"] not in answers and other["hanzi"] != w["hanzi"]:
                answers.append(other["english"])
            if len(answers) == 4:
                break
        random.shuffle(answers)
        S.quiz_token += 1
        S.quiz = {"id": w["id"], "options": answers, "checked": False, "selected": None}
    if S.quiz is None or (S.quiz["id"] not in ids and not S.quiz["checked"]):
        new_question()
    q = S.quiz
    w = BY_ID[q["id"]]
    st.subheader("Quick quiz")
    st.caption(f"Score this session: {S.quiz_correct} / {S.quiz_attempted} correct")
    st.markdown(f"""<div class="studycard"><div class="card-head">
        <span class="chip">Lesson {w["lesson"]:02d}</span><span class="chip">{esc(w["category"])}</span>
        </div><div class="card-center"><div class="hanzi">{esc(w["hanzi"])}</div>
        <div class="pinyin">{esc(w["pinyin"])}</div>
        <div class="card-hint">Choose the correct English meaning</div></div></div>""",
        unsafe_allow_html=True)
    picked = st.radio("Choose an answer", q["options"], index=None,
                      key=f"answer_{S.quiz_token}", disabled=q["checked"], label_visibility="collapsed")
    if q["checked"]:
        if q["selected"] == w["english"]:
            st.success("Correct!")
        else:
            st.error(f"Not quite. Correct answer: {w['english']}")
        st.markdown(f'<div class="example"><small>Example sentence</small><div class="zh">{esc(w["example_zh"])}</div><div class="en">{esc(w["example_en"])}</div></div>',
                    unsafe_allow_html=True)
        st.button("Next question →", type="primary", width="stretch", on_click=new_question, disabled=not filtered)
        if not filtered:
            st.info("No more matching cards. Change the review filter to continue.")
    else:
        if st.button("Check answer", type="primary", disabled=picked is None, width="stretch"):
            q["checked"] = True
            q["selected"] = picked
            S.quiz_attempted += 1
            correct = picked == w["english"]
            S.quiz_correct += int(correct)
            if not correct:
                S.progress[w["id"]] = "Review again"
            st.rerun()
