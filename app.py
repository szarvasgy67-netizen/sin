import streamlit as st
import json
import random

# Oldal konfiguráció
st.set_page_config(
    page_title="Kísértéstől a Bűnig – Neurobiológiai & Bibliai Iránytű",
    page_icon="🧭",
    layout="wide"
)

# Adatok betöltése a data.json fájlból
@st.cache_data
def load_data():
    with open("data.json", "r", encoding="utf-8") as f:
        return json.load(f)

try:
    data = load_data()
except FileNotFoundError:
    st.error("⚠️ Hiányzik a 'data.json' fájl! Hozd létre az előzőleg generált JSON tartalommal ugyanabban a mappában.")
    st.stop()

temptations = data.get("temptations", [])
sos_triggers = data.get("triggers", [])

# Fejléc
st.title("🧭 Kísértéstől a Bűnig")
st.markdown("*A kísértések anatómiája: hormonális csapdák, modern digitális verziók és a bibliai megoldások mögötti valós idegrendszeri mechanizmusok.*")
st.divider()

# Oldalsáv (Navigáció és Szűrők)
st.sidebar.header("🔍 Navigáció & Szűrés")
menu = st.sidebar.radio(
    "Válassz modult:",
    ["📚 Kísértés Katalógus", "🚨 SOS Vészhelyzeti Megszakító", "🎭 Önámítás-Detektor Kvíz"]
)

# --- 1. MODUL: KATALÓGUS ---
if menu == "📚 Kísértés Katalógus":
    # Kategória és Hormon szűrők
    categories = ["Összes kategória"] + sorted(list(set(t["category"] for t in temptations)))
    selected_cat = st.sidebar.selectbox("Szűrés kategória szerint:", categories)

    all_hormones = sorted(list(set(h for t in temptations for h in t["hormonalMechanism"]["primaryHormones"])))
    selected_hormone = st.sidebar.selectbox("Szűrés érintett hormon szerint:", ["Összes hormon"] + all_hormones)

    # Szűrés alkalmazása
    filtered = temptations
    if selected_cat != "Összes kategória":
        filtered = [t for t in filtered if t["category"] == selected_cat]
    if selected_hormone != "Összes hormon":
        filtered = [t for t in filtered if selected_hormone in t["hormonalMechanism"]["primaryHormones"]]

    st.subheader(f"Találatok száma: {len(filtered)} db")

    for item in filtered:
        with st.expander(f"🐍 {item['name']} ({item['latinName']}) — [{item['category']}]", expanded=False):
            col1, col2 = st.columns([1, 1])

            with col1:
                st.markdown("#### 🎯 Mit helyettesít (Valódi szükséglet)?")
                st.info(item["replacesTrueNeed"])

                st.markdown("#### 🧬 Hormonális mechanizmus")
                hormones_str = ", ".join([f"**{h}**" for h in item["hormonalMechanism"]["primaryHormones"]])
                st.write(f"Érintett hormonok: {hormones_str}")
                st.write(item["hormonalMechanism"]["explanation"])

                st.markdown("#### 📱 Modern digitális verziói")
                for mv in item["modernVersions"]:
                    st.markdown(f"- {mv}")

            with col2:
                st.markdown("#### 🪤 A kísértés 4 lépése")
                for step in item["stepsOfTemptation"]:
                    st.markdown(f"**{step['step']}. {step['phase']}:** {step['description']}")

                st.markdown("#### 🎭 Az Önámítás Pajzsa (Belső kifogás)")
                st.warning(f"„{item['selfDeceptionShield']}”")

            st.divider()
            st.markdown("### ✝️ A Mester és a Tanítványok Stratégiája")
            sol = item["masterAndDisciplesSolution"]
            st.success(f"**Jézus tanítása ({sol['jesusTeaching']['reference']}):** „{sol['jesusTeaching']['quote']}”")

            for adv in sol["apostlesAdvice"]:
                st.markdown(f"- **{adv['author']} ({adv['reference']}):** „{adv['quote']}”")

            st.markdown("#### 🧠 Miért működik a valóságban? (Neurobiológia)")
            st.write(sol["realWorldMechanism"])

            st.markdown("#### 🛡️ Gyakorlati ellenlépések")
            for cm in item["practicalCountermeasures"]:
                st.markdown(f"✅ {cm}")
# --- 2. MODUL: SOS VÉSZHELYZETI MEGSZAKÍTÓ ---
elif menu == "🚨 SOS Vészhelyzeti Megszakító":
    st.subheader("🚨 Azonnali 60 másodperces protokoll")
    st.write("Válaszd ki, milyen állapotban vagy most, és kapj egy azonnali idegrendszeri és lelki megszakítót:")

    if not sos_triggers:
        st.warning("A 'data.json' fájlban még nincs 'triggers' lista. Illeszd be az SOS JSON blokkot is!")
    else:
        feeling_options = {t["userFeeling"]: t for t in sos_triggers}
        selected_feeling = st.selectbox("Mit érzel ebben a pillanatban?", list(feeling_options.keys()))

        trigger = feeling_options[selected_feeling]

        st.divider()
        st.error(f"**🧠 Mi történik most az agyadban?**\n\n{trigger['whatsHappeningInBrain']}")
        st.warning(f"**⚡ 1. lépés – Fiziológiai Reset (most azonnal):**\n\n{trigger['physiologicalReset']}")
        st.success(f"**✝️ 2. lépés – Bibliai Horgony ({trigger['biblicalAnchor']['reference']}):**\n\n„{trigger['biblicalAnchor']['quote']}”")
        st.info(f"**🎯 3. lépés – Azonnali cselekvés:**\n\n{trigger['immediateAction']}")

        # Kapcsolódó kísértések megjelenítése
        related_ids = trigger.get("relatedTemptations", [])
        related_items = [t for t in temptations if t["id"] in related_ids]
        if related_items:
            st.markdown("#### 🔗 Kapcsolódó csapdák, amelyekre most fogékonyabb vagy:")
            for r in related_items:
                st.markdown(f"- **{r['name']}** ({r['replacesTrueNeed']})")

# --- 3. MODUL: ÖNÁMÍTÁS-DETEKTOR KVÍZ ---
elif menu == "🎭 Önámítás-Detektor Kvíz":
    st.subheader("🎭 Kinek a hangja ez? – Önámítás-Detektor")
    st.write("Ismerd fel, melyik kísértés bújik meg egy-egy ártatlannak tűnő belső kifogás mögött!")

    if "quiz_item" not in st.session_state:
        st.session_state.quiz_item = random.choice(temptations)

    q_item = st.session_state.quiz_item

    st.info(f"**Belső monológ / Kifogás:**\n\n### „{q_item['selfDeceptionShield']}”")

    options = [t["name"] for t in temptations]
    user_guess = st.radio("Melyik kísértés próbálja ezzel igazolni magát?", options, key="quiz_radio")

    col_btn1, col_btn2 = st.columns([1, 4])
    with col_btn1:
        check_btn = st.button("Ellenőrzés")
    with col_btn2:
        next_btn = st.button("Következő kifogás ➡️")

    if check_btn:
        if user_guess == q_item["name"]:
            st.success(f"🎯 **Telitalálat!** Ez valóban a **{q_item['name']}** önigazolása.")
            st.write(f"**Valódi szükséglet, amit helyettesít:** {q_item['replacesTrueNeed']}")
        else:
            st.error(f"❌ **Nem egészen!** Ez a kifogás a **{q_item['name']}** csapdájához tartozik.")
            st.write(f"**Miért veszélyes?** {q_item['replacesTrueNeed']}")

    if next_btn:
        st.session_state.quiz_item = random.choice(temptations)
        st.rerun()
