import streamlit as st
import json
import os
import plotly.graph_objects as go
import random
from datetime import datetime, date

st.set_page_config(page_title="Quantum PG Lab", layout="wide")
# ==========================================
# 1. DATABASE MANAGEMENT (ניהול מסד הנתונים)
# ==========================================
DB_FILE = "quantum_pg_performance_db.json"


def initialize_empty_db():
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return {
        "metadata": {"version": "8.0", "created_at": str(date.today())},
        "shooting_totals": {spot: {"makes": 0, "attempts": 0} for spot in [
            "Mid-Left Corner", "Mid-Left Wing", "Mid-Top", "Mid-Right Wing", "Mid-Right Corner",
            "3PT-Left Corner", "3PT-Left Wing", "3PT-Top", "3PT-Right Wing", "3PT-Right Corner"
        ]},
        # --- כאן מוסיפים את השורה החדשה ---
        "shooting_history": [],
        # ----------------------------------
        "custom_workouts": {day: [] for day in days},
        "daily_log": {},
        "nutrition_targets": {"calories": 2800, "protein": 160, "carbs": 350, "fats": 70},
        "nutrition_log": {},
        "workload_history": [],
        "injury_status": {zone: {"pain_level": 0, "notes": ""} for zone in
                          ["Ankle (R)", "Ankle (L)", "Knee (R)", "Knee (L)", "Hip", "Lower Back", "Shoulder"]},
        "personal_records": {
            "📸 שלשות ברצף באימון": "0",
            "📸 לייאפים ברצף ביד שמאל": "0",
            "📸 ימי אימון רצופים (Streak)": "0"
        },
        "video_playbook": [],
        "scouting_reports": []
    }


def load_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
                # וידוא קיום מפתחות קריטיים
                if "custom_workouts" not in data:
                    data = initialize_empty_db()
                return data
            except:
                return initialize_empty_db()
    return initialize_empty_db()


def save_db(data):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def log_event(db, category, text):
    today_str = str(date.today())
    if today_str not in db["daily_log"]:
        db["daily_log"][today_str] = {"shooting": [], "skills": [], "notes": ""}
    if text not in db["daily_log"][today_str].get(category, []):
        db["daily_log"][today_str][category].append(text)


# ==========================================
# 2. MODERN SLATE & CREAM UI (עיצוב מודרני ורגוע)
# ==========================================
def inject_modern_styles():
    st.markdown("""
        <style>
        /* צבעים כלליים */
        .stApp { background-color: #f8fafc; }

        /* כותרות וטקסט */
        h1, h2, h3, h4, p, div { color: #334155 !important; }

        /* הכרטיס המודרני עם נגיעת כתום */
        .modern-card {
            background: rgba(255, 255, 255, 0.8);
            border-left: 5px solid #f97316;
            border-radius: 15px;
            padding: 20px;
            margin-bottom: 20px;
            box-shadow: 0 4px 10px rgba(249, 115, 22, 0.1);
        }

        /* כפתורים בצבע כתום מותג */
        div.stButton > button {
            border-radius: 10px !important;
            font-weight: bold !important;
            background-color: #f97316 !important;
            color: white !important;
            border: none !important;
        }

        div.stButton > button:hover { 
            background-color: #ea580c !important; 
            transform: scale(1.02); 
        }

        /* מניעת טקסט לבן ב-Metric */
        [data-testid="stMetricValue"] { color: #f97316 !important; }
        </style>
        """, unsafe_allow_html=True)


# ==========================================
# 3. 10 CORE SYSTEMS (10 המערכות המובנות בקוד)
# ==========================================

# מערכת 1: מרכז שליטה ומדד מוכנות פיזית
# מערכת 1: מרכז שליטה ומדד מוכנות פיזית
def render_dashboard(db):
    st.title("🏠 Quantum PG Hub")

    # הוספת רכיבי הקלט החסרים:
    col1, col2, col3 = st.columns(3)
    with col1:
        sleep = st.slider("שעות שינה:", 4, 12, 8)
    with col2:
        soreness = st.slider("עייפות שרירים (1-10):", 1, 10, 3)
    with col3:
        stress = st.slider("רמת לחץ (1-10):", 1, 10, 2)

    # עכשיו החישוב יעבוד כי המשתנים הוגדרו:
    readiness = max(0, min(100, 60 + (sleep - 8) * 10 - (soreness - 3) * 5 - (stress - 2) * 4))

    # גרף מד חכם
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=readiness,
        gauge={'axis': {'range': [0, 100]},
               'bar': {'color': "#f97316" if readiness > 60 else "#ef4444"}},
        domain={'x': [0, 1], 'y': [0, 1]}
    ))
    st.plotly_chart(fig, use_container_width=True)


# מערכת 2: מגרש קליעה ויזואלי טקטי (Shot Court GUI)
def render_shot_court(db):
    st.title("🏟️ Shot Court Tactical GUI")
    st.write("לחץ על העמדה שתרגלת על המגרש כדי להזין תוצאות ולעדכן את אחוזי ההצלחה:")

    spots_3pt = ["3PT-Left Corner", "3PT-Left Wing", "3PT-Top", "3PT-Right Wing", "3PT-Right Corner"]
    names_3pt = ["פינה שמאל [3]", "כנף שמאל [3]", "טופ [3]", "כנף ימין [3]", "פינה ימין [3]"]
    spots_mid = ["Mid-Left Corner", "Mid-Left Wing", "Mid-Top", "Mid-Right Wing", "Mid-Right Corner"]
    names_mid = ["פינה שמאל [M]", "כנף שמאל [M]", "טופ [M]", "כנף ימין [M]", "פינה ימין [M]"]

    # תצוגת מגרש טקטי בעיצוב סלייט מודרני
    st.markdown("<div class='court-container'>", unsafe_allow_html=True)
    st.markdown("<div class='court-title'>🎯 טווח השלוש (3-Point Arc)</div>", unsafe_allow_html=True)
    c3 = st.columns(5)
    for idx, spot in enumerate(spots_3pt):
        with c3[idx]:
            v = db["shooting_totals"][spot]
            pct = (v["makes"] / v["attempts"] * 100) if v["attempts"] > 0 else 0
            if st.button(f"{names_3pt[idx]}\n{pct:.0f}%", key=f"court_{spot}"):
                st.session_state.active_spot = spot
                st.session_state.active_spot_name = names_3pt[idx]

    st.markdown("<br/><div class='court-title'>🏀 טווח חצי מרחק (Mid-Range Area)</div>", unsafe_allow_html=True)
    cm = st.columns(5)
    for idx, spot in enumerate(spots_mid):
        with cm[idx]:
            v = db["shooting_totals"][spot]
            pct = (v["makes"] / v["attempts"] * 100) if v["attempts"] > 0 else 0
            if st.button(f"{names_mid[idx]}\n{pct:.0f}%", key=f"court_{spot}"):
                st.session_state.active_spot = spot
                st.session_state.active_spot_name = names_mid[idx]
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("---")
    active_spot = st.session_state.get("active_spot", "3PT-Top")
    active_name = st.session_state.get("active_spot_name", "טופ [3]")

    st.subheader(f"📊 הזנת נתונים בזמן אמת: {active_name}")
    col_in1, col_in2 = st.columns(2)
    with col_in1:
        makes = st.number_input("זריקות שנכנסו (Makes):", min_value=0, value=0, key="inc_m")
    with col_in2:
        attempts = st.number_input("סך הכל זריקות (Attempts):", min_value=1, value=1, key="inc_att")

    if st.button("💾 שמור תוצאות למגרש"):
        if makes <= attempts:
            db["shooting_totals"][active_spot]["makes"] += makes
            db["shooting_totals"][active_spot]["attempts"] += attempts
            log_event(db, "shooting", f"{active_name}: {makes}/{attempts}")
            save_db(db)
            st.success(f"הנתונים נשמרו בהצלחה עבור עמדת {active_name}!")
            st.rerun()
        else:
            st.error("שגיאה: כמות הקליעות לא יכולה להיות גבוהה מכמות הניסיונות.")


def render_shooting_comparison(db):
    st.subheader("📊 השוואת אימוני קליעה")
    if not db["shooting_history"]:
        st.warning("אין עדיין אימונים שמורים בארכיון.")
        return

    # בחירת שני אימונים להשוואה
    hist = db["shooting_history"]
    options = [f"{i['date']} - {i['session_name']}" for i in hist]

    col1, col2 = st.columns(2)
    with col1:
        s1 = st.selectbox("בחר אימון ראשון להשוואה:", options, key="s1")
    with col2:
        s2 = st.selectbox("בחר אימון שני להשוואה:", options, key="s2")

    if st.button("השווה אימונים"):
        idx1 = options.index(s1)
        idx2 = options.index(s2)

        # בניית טבלת השוואה
        data1 = hist[idx1]["stats"]
        data2 = hist[idx2]["stats"]

        comparison_data = []
        for spot in data1:
            pct1 = (data1[spot]["makes"] / data1[spot]["attempts"] * 100) if data1[spot]["attempts"] > 0 else 0
            pct2 = (data2[spot]["stats"][spot]["makes"] / data2[spot]["stats"][spot]["attempts"] * 100) if \
            data2[spot]["stats"][spot]["attempts"] > 0 else 0
            comparison_data.append({"עמדה": spot, f"אימון 1 (%)": f"{pct1:.1f}%", f"אימון 2 (%)": f"{pct2:.1f}%"})

        st.table(comparison_data)

# מערכת 3 & 4: בונה תוכנית אימונים מותאמת אישית (כדרור, סיומות, גמישות) ולוח סימון V
def render_workout_builder(db):
    st.title("🛠️ Custom Workout Builder & Execution")
    st.write("כאן אתה המאמן. תבנה לעצמך את תרגילי הכדרור, הסיומות, הגמישות והכושר, ותסמן וי על הביצוע:")

    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    hebrew_days = {"Monday": "שני", "Tuesday": "שלישי", "Wednesday": "רביעי", "Thursday": "חמישי", "Friday": "שישי",
                   "Saturday": "שבת", "Sunday": "ראשון"}

    col_left, col_right = st.columns([1, 2])
    with col_left:
        st.subheader("➕ הוספת תרגיל ללוח")
        t_day = st.selectbox("בחר יום:", days, format_func=lambda x: hebrew_days[x])
        category = st.selectbox("סוג תרגיל:",
                                ["🏀 כדרור ושליטה", "🍇 סיומות (Layups)", "🧘 גמישות ומתיחות", "🏋️ כושר וכוח"])
        name = st.text_input("שם התרגיל בהתאמה אישית:")
        sets = st.number_input("יעד (כמות סטים או חזרות):", min_value=1, value=4)

        if st.button("🚀 שמור לתוכנית השבועית"):
            if name:
                db["custom_workouts"][t_day].append(
                    {"category": category, "name": name, "target_sets": sets, "done_sets": 0})
                save_db(db)
                st.success("התרגיל נשמר!")
                st.rerun()

    with col_right:
        st.subheader("📋 התוכנית השבועית שלך")
        for d in days:
            with st.expander(f"יום {hebrew_days[d]} ({len(db['custom_workouts'][d])} תרגילים)"):
                if not db["custom_workouts"][d]:
                    st.write("*אין תרגילים מתוכננים. הוסף תרגיל בצד ימין!*")
                for idx, drill in enumerate(db["custom_workouts"][d]):
                    cx, cy = st.columns([4, 1])
                    cx.write(f"[{drill['category']}] **{drill['name']}** — יעד: {drill['target_sets']}")
                    if cy.button("🗑️", key=f"del_{d}_{idx}"):
                        db["custom_workouts"][d].pop(idx)
                        save_db(db)
                        st.rerun()


def render_daily_execution(db):
    st.title("⚡ אימון יומי פעיל")
    today = datetime.now().strftime("%A")  # מוודא איזה יום היום

    # שליפת התרגילים של היום ממסד הנתונים
    drills = db["custom_workouts"].get(today, [])

    if not drills:
        st.info("אין תרגילים מתוכננים להיום.")
        return

    for idx, drill in enumerate(drills):
        st.markdown(f"<div class='modern-card'>", unsafe_allow_html=True)
        st.subheader(f"{drill['category']} — {drill['name']}")

        # מניעת חלוקה באפס אם target_sets הוא 0
        target = drill.get('target_sets', 1)
        progress = min(1.0, drill.get('done_sets', 0) / target)

        st.progress(progress)
        st.write(f"התקדמות: {drill.get('done_sets', 0)} מתוך {target} סטים")

        if st.button(f"✅ סמן סט ל-{drill['name']}", key=f"btn_{today}_{idx}"):
            db["custom_workouts"][today][idx]["done_sets"] += 1
            save_db(db)
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)


# מערכת 5: יומן לוח שנה אינטראקטיבי
def render_calendar_journal(db):
    st.title("📜 Athlete Journal - יומן לוח שנה")
    sel_date = st.date_input("📅 בחר תאריך לעיון או תיעוד:", date.today())
    date_str = str(sel_date)

    if date_str not in db["daily_log"]:
        db["daily_log"][date_str] = {"shooting": [], "skills": [], "notes": ""}

    day_data = db["daily_log"][date_str]
    c1, c2 = st.columns(2)

    with c1:
        st.subheader("📋 פעילות אוטומטית שתועדה")
        found = False
        for k, name in [("shooting", "🎯 אימוני קליעה"), ("skills", "⚡ כדרור, סיומות וגמישות")]:
            if day_data.get(k):
                found = True
                st.markdown(f"**{name}:**")
                for item in day_data[k]:
                    st.markdown(
                        f"<div style='background:#f1f5f9; padding:10px; border-radius:8px; margin-bottom:5px; border-right:4px solid #f97316;'>{item}</div>",
                        unsafe_allow_html=True)
        if not found:
            st.info("אין נתוני אימון אוטומטיים לתאריך זה במערכת.")

    with c2:
        st.subheader("✍️ סיכום אישי ומסקנות מהאימון")
        notes = st.text_area("איך הרגשת? מה דורש שיפור מחר?", value=day_data.get("notes", ""), height=150)
        if st.button("💾 שמור הערות יומן"):
            db["daily_log"][date_str]["notes"] = notes
            save_db(db)
            st.success("היומן עודכן בהצלחה!")


# מערכת 6: יומן תזונה ומאקרו לספורטאים
def render_nutrition_hub(db):
    st.title("🥦 Athlete Nutrition & Fuel Hub")
    st.write("ניהול ומעקב תזונה מותאם אישית כדי לשמור על מהירות, כוח ואנרגיה מירבית:")

    nt = db["nutrition_targets"]
    st.subheader("🎯 יעדי התזונה היומיים שלך")
    col_t1, col_t2, col_t3 = st.columns(3)
    with col_t1:
        st.metric("🔥 קלוריות", f"{nt['calories']} kcal")
    with col_t2:
        st.metric("🥩 חלבון חובה", f"{nt['protein']}g")
    with col_t3:
        st.metric("🥑 שומנים בריאים", f"{nt['fats']}g")

    st.markdown("---")
    st.subheader("🥞 סימון ארוחות שבוצעו היום")
    today_str = str(date.today())
    if today_str not in db["nutrition_log"]:
        db["nutrition_log"][today_str] = {"pre_workout": False, "post_protein": False, "heavy_meal": False}

    log = db["nutrition_log"][today_str]
    log["pre_workout"] = st.checkbox("🍌 ארוחת פחמימות זמינה לפניה אימון (אנרגיה)", value=log["pre_workout"])
    log["post_protein"] = st.checkbox("🥛 שייק / מנת חלבון להתאוששות השריר בסיום האימון", value=log["post_protein"])
    log["heavy_meal"] = st.checkbox("🥗 ארוחה מרכזית מאוזנת (חלבון, ירקות, שומן בריא)", value=log["heavy_meal"])

    if st.button("💾 שמור מצב תזונה להיום"):
        db["nutrition_log"][today_str] = log
        save_db(db)
        st.success("יומן התזונה עודכן!")


# מערכת 7: מדד עומס שבועי ומניעת פציעות (ACWR)
def render_workload_acwr(db):
    st.title("📈 Training Workload & Injury Prevention (ACWR)")
    st.write("מערכת מדעי הספורט העוקבת אחרי עומס האימונים שלך למניעת פציעות עקב עומס יתר (Overtraining):")

    c1, c2 = st.columns(2)
    with c1:
        duration = st.number_input("משך זמן האימון היום (בדקות):", min_value=1, value=60)
    with c2:
        rpe = st.slider("קושי האימון (RPE) מ-1 עד 10:", 1, 10, 6)

    if st.button("📊 תעד עומס אימונים נוכחי"):
        calculated_load = duration * rpe
        db["workload_history"].append({"date": str(date.today()), "load": calculated_load})
        save_db(db)
        st.success(f"האימון תועד! נפח עומס: {calculated_load} יחידות.")

    st.markdown("---")
    st.subheader("🛡️ סטטוס עומס שבועי מצטבר")
    recent_loads = [x["load"] for x in db["workload_history"][-7:]] if db["workload_history"] else []

    if len(recent_loads) < 3:
        st.info("כדי לחשב את מדד ה-ACWR במדויק יש לצבור לפחות 3 ימי תיעוד אימונים במערכת.")
    else:
        avg_load = sum(recent_loads) / len(recent_loads)
        st.metric("🎯 ממוצע עומס שבועי פעיל", f"{avg_load:.0f} יחידות נפח")
        if avg_load > 600:
            st.error("⚠️ אזהרת עומס יתר קריטי! מומלץ לקחת יום מנוחה או להוריד 50% מנפח האימונים הקרובים.")
        else:
            st.success("🟢 עומס האימונים תקין ובתוך 'חלון הזהב' לבניית כושר ללא סיכון לפציעות.")


# מערכת 8: מפת כאבים ופרוטוקול פיזיותרפיה
def render_injury_map(db):
    st.title("🛑 Injury Map & Rehab Logger - ניהול כאב")
    st.write("בחר אזור בגוף כדי לעדכן רמת כאב או עומס שריר ולבנות לעצמך פרוטוקול שיקום ופיזיו:")

    zones = ["Ankle (R)", "Ankle (L)", "Knee (R)", "Knee (L)", "Hip", "Lower Back", "Shoulder"]
    selected_zone = st.selectbox("בחר אזור רגיש בגוף:", zones)

    c1, c2 = st.columns([1, 2])
    with c1:
        pain = st.slider("רמת כאב/עומס (0-10):", 0, 10, int(db["injury_status"][selected_zone]["pain_level"]))
    with c2:
        notes = st.text_input("פרוטוקול מניעה או תרגילים שאתה מבצע (למשל: 3 סטים חיזוק קרסול):",
                              value=db["injury_status"][selected_zone]["notes"])

    if st.button("💾 שמור סטטוס רפואי"):
        db["injury_status"][selected_zone]["pain_level"] = pain
        db["injury_status"][selected_zone]["notes"] = notes
        save_db(db)
        st.success(f"הסטטוס עבור {selected_zone} עודכן במערכת!")
        st.markdown("---")

    st.subheader("📋 תמונת מצב רפואית נוכחית של הגוף")
    for z in zones:
        z_p = db["injury_status"][z]["pain_level"]
        z_n = db["injury_status"][z]["notes"]
        if z_p > 0:
            st.markdown(f"🔴 **{z}** — רמת כאב: `{z_p}/10` | תוכנית שיקום: *{z_n}*")
        else:
            st.markdown(f"🟢 **{z}** — תקין לחלוטין (No Pain)")


# מערכת 9: היכל השיאים האישי (Personal Records)
def render_hall_of_fame(db):
    st.title("🏆 Personal Records - היכל השיאים")
    st.write("חוגגים את העבודה הקשה וההישגים שלך! שברת שיא אישי על המגרש? תעד אותו כאן:")

    for record_name, current_val in db["personal_records"].items():
        st.markdown(f"#### {record_name}")
        new_val = st.text_input(f"שיא נוכחי במערכת: {current_val}", value=current_val, key=f"rec_{record_name}")
        if new_val != current_val:
            db["personal_records"][record_name] = new_val
            save_db(db)
            st.success("השיא נשבר ועודכן בהיכל התהילה!")
            st.rerun()


# מערכת 10: פלייבוק וידאו וסקאוטינג (Video & Scouting Library)
def render_video_playbook(db):
    st.title("🎥 Video Playbook & Scouting Hub")

    tab1, tab2 = st.tabs(["📺 ספריית וידאו", "📝 דו\"חות סקאוטינג על יריבים"])

    with tab1:
        st.subheader("הוספת סרטון השראה או ניתוח טכני")
        v_title = st.text_input("שם התרגיל/הסרטון (לדוגמה: שינויי קצב קיירי):")
        v_url = st.text_input("קישור מלא מיוטיוב:")
        if st.button("➕ שמור וידאו לפלייבוק"):
            if v_title and v_url:
                if "watch?v=" in v_url: v_url = v_url.replace("watch?v=", "embed/")
                db["video_playbook"].append({"title": v_title, "url": v_url})
                save_db(db)
                st.rerun()
        st.markdown("---")
        for idx, vid in enumerate(db["video_playbook"]):
            st.markdown(f"### 📺 {vid['title']}")
            st.video(vid["url"])
            if st.button("🗑️ מחק סרטון", key=f"del_v_{idx}"):
                db["video_playbook"].pop(idx)
                save_db(db)
                st.rerun()

    with tab2:
        st.subheader("📝 ניהול דו\"חות סקאוטינג על שחקנים בליגה שלך")
        team = st.text_input("שם הקבוצה היריבה:")
        player = st.text_input("שם השחקן היריב ומספר גופייה:")
        scout_notes = st.text_area("מה היד החזקה שלו? לאן הוא חודר? איך לעצור אותו בהגנה?")

        if st.button("💾 שמור דו\"ח סקאוטינג למשחק הבא"):
            if team and player:
                db["scouting_reports"].append({"team": team, "player": player, "notes": scout_notes})
                save_db(db)
                st.success("דו\"ח הסקאוטינג נשמר במערכת!")
                st.rerun()
        st.markdown("---")
        for r in db["scouting_reports"]:
            st.markdown(f"🏀 **קבוצה:** {r['team']} | **שחקן:** {r['player']}")
            st.info(f"📋 **דגשי הגנה:** {r['notes']}")


# ==========================================
# 4. 🔥 SYSTEM 10+: FLOATING AI COACH CHAT (בועת צ'אט ימין למטה)
# ==========================================
def render_floating_ai_chat():
    """מייצרת את מערכת הצ'אט האינטראקטיבית בבועה קבועה בצד ימין למטה"""
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🤖 Elite PG Coach Chat")
    st.sidebar.write("התייעץ איתי על תוכניות אימון, תזונה, גמישות או איך לשפר את קבלת ההחלטות:")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {"role": "assistant",
             "content": "שלום! אני מאמן ה-AI האישי שלך. איך אני יכול לעזור לך למקסם את הביצועים שלך היום? (שאל אותי על דריבל, לייאפים, מתיחות או בניית לוז)"}
        ]

    for msg in st.session_state.chat_history:
        if msg["role"] == "assistant":
            st.sidebar.markdown(f"🧠 **מאמן:** {msg['content']}")
        else:
            st.sidebar.markdown(f"🏀 **אתה:** {msg['content']}")

    u_input = st.sidebar.text_input("כתוב לי שאלה כאן ולחץ Enter:", key="ai_input_field")
    if st.sidebar.button("💬 שלח למאמן") and u_input:
        st.session_state.chat_history.append({"role": "user", "content": u_input})

        # לוגיקת תגובות חכמה של מאמן כדורסל
        ans = "אימון נהדר! כדי לקחת את זה לרמה הבאה, תוודא שאתה מוסיף את התרגיל הזה לתוכנית השבועית שלך בטאב 'בניית אימונים', ועובד עליו ב-100% עצימות משחק."
        if "כדרור" in u_input or "דריבל" in u_input or "שליטה" in u_input:
            ans = "בשביל כדרור קטלני ושינויי קצב (Shifty), תבנה לעצמך תוכנית של Pound Dribbles חזקים. תתאמן תמיד כשהראש והעיניים למעלה, ותתרגל מעברים חדים מעמידה גבוהה לנמוכה!"
        elif "סיומות" in u_input or "לייאפ" in u_input:
            ans = "בסיומות בטבעת, המפתח של רכז הוא שימוש בגוף כדי להגן על הכדור מהחוסמים. תרכיב בתוכנית שלך תרגילי Mikan Drill רצופים ותרגל סיומות גבוהות מהקרש (Floaters)."
        elif "גמישות" in u_input or "מתיחות" in u_input:
            ans = "גמישות מונעת פציעות ומשפרת משמעותית את הצעד הראשון שלך! תבנה בתוכנית שלך שגרה של מתיחות דינמיות (לאנג'ים, סיבובי אגן) לפני האימון, ומתיחות סטטיות ארוכות בסיומו."

        st.session_state.chat_history.append({"role": "assistant", "content": ans})
        st.rerun()

def save_full_shooting_session(db, session_name):
    today = str(date.today())
    # יצירת אובייקט של האימון הנוכחי
    session = {
        "date": today,
        "session_name": session_name,
        "stats": db["shooting_totals"].copy() # שמירת מצב הקליעות הנוכחי
    }
    db["shooting_history"].append(session)
    save_db(db)
    st.success(f"אימון '{session_name}' נשמר בארכיון בהצלחה!")

# ==========================================
# 5. MAIN ROUTER & ENTRYPOINT (ניתוב וניהול ראשי)
# ==========================================
def main():
    inject_modern_styles()
    db = load_db()

    # תפריט ניווט מודרני מותאם למובייל
    st.sidebar.title("🔥 Attias Lab")
    st.sidebar.markdown("*Performance OS v8.0*")
    st.sidebar.markdown("---")

    page = st.sidebar.radio("🗂️ מעבר בין מערכות האפליקציה:", [
        "🏠 מרכז שליטה ומוכנות",
        "🏟️ מגרש קליעה טקטי",
        "🛠️ בניית תוכנית אימונים",
        "⚡ אימון יומי פעיל (V)",
        "📜 יומן לוח שנה",
        "🥦 תזונה ומאקרו",
        "📈 מדד עומס ומניעת פציעות",
        "🛑 מפת כאב ושיקום",
        "🏆 היכל השיאים",
        "🎥 פלייבוק וידאו וסקאוטינג"
    ])

    # הפעלת הצ'אט בלוח הצדדי (הבועה מיוצגת שם קבוע לנוחיות משתמשי טלפון)
    render_floating_ai_chat()

    # בועת אינדיקציה חזותית קבועה במסך
    st.markdown("<div class='floating-chat-anchor'><i class='fa-solid fa-robot'></i></div>", unsafe_allow_html=True)

    # ניתוב דפים
    if page == "🏠 מרכז שליטה ומוכנות":
        render_dashboard(db)
    elif page == "🏟️ מגרש קליעה טקטי":
        render_shot_court(db)
    elif page == "🛠️ בניית תוכנית אימונים":
        render_workout_builder(db)
    elif page == "⚡ אימון יומי פעיל (V)":
        render_daily_execution(db)
    elif page == "📜 יומן לוח שנה":
        render_calendar_journal(db)
    elif page == "🥦 תזונה ומאקרו":
        render_nutrition_hub(db)
    elif page == "📈 מדד עומס ומניעת פציעות":
        render_workload_acwr(db)
    elif page == "🛑 מפת כאב ושיקום":
        render_injury_map(db)
    elif page == "🏆 היכל השיאים":
        render_hall_of_fame(db)
    elif page == "🎥 פלייבוק וידאו וסקאוטינג":
        render_video_playbook(db)


if __name__ == "__main__":
    main()