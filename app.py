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
    [
        "📚 Kísértés Katalógus",
        "🗺️ Vizuális Folyamatábra",
        "🚨 SOS Vészhelyzeti Megszakító",
        "🎭 Önámítás-Detektor Kvíz"
    ]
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
# --- 4. MODUL: VIZUÁLIS FOLYAMATÁBRA ---
elif menu == "🗺️ Vizuális Folyamatábra":
    st.subheader("🗺️ A Kísértés Anatómiája & Vészfékek (Vizuális Térkép)")
    st.write("Válassz ki egy kísértést, és nézd meg a lefelé tartó hormonális spirált, valamint a bibliai-idegrendszeri kilépési pontokat:")

    item_names = {t["name"]: t for t in temptations}
    selected_name = st.selectbox("Vizsgált kísértés kiválasztása:", list(item_names.keys()))
    item = item_names[selected_name]

    steps = item["stepsOfTemptation"]
    hormones = ", ".join(item["hormonalMechanism"]["primaryHormones"])
    jesus_ref = item["masterAndDisciplesSolution"]["jesusTeaching"]["reference"]
    counter_1 = item["practicalCountermeasures"][0]
    counter_2 = item["practicalCountermeasures"][1] if len(item["practicalCountermeasures"]) > 1 else counter_1

    # Szövegek tördelése a szebb megjelenésért
    def wrap_text(text, max_len=36):
        words = text.split()
        lines, current = [], ""
        for w in words:
            if len(current) + len(w) + 1 <= max_len:
                current += (" " if current else "") + w
            else:
                lines.append(current)
                current = w
        if current:
            lines.append(current)
        return "\\n".join(lines)

    s1 = wrap_text(f"1. {steps[0]['phase']}: {steps[0]['description']}")
    s2 = wrap_text(f"2. {steps[1]['phase']}: {steps[1]['description']}")
    s3 = wrap_text(f"3. {steps[2]['phase']}: {steps[2]['description']}")
    s4 = wrap_text(f"4. {steps[3]['phase']}: {steps[3]['description']}")
    shield = wrap_text(f"Önámítás: „{item['selfDeceptionShield']}”")
    true_need = wrap_text(f"VALÓDI MEGOLDÁS:\\n{item['replacesTrueNeed']}")
    brake1 = wrap_text(f"🛑 VÉSZFÉK 1 (Inger-szint):\\n{counter_1}")
    brake2 = wrap_text(f"✝️ VÉSZFÉK 2 ({jesus_ref}):\\n{counter_2}")

    dot_code = f"""
    digraph TemptationFlow {{
        rankdir=TB;
        bgcolor="transparent";
        node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=11, margin="0.18,0.12"];
        edge [fontname="Helvetica", fontsize=10];

        // Piros/Narancs spirál csomópontok
        step1 [label="{s1}", fillcolor="#FFF3CD", color="#D97706", penwidth=1.5];
        hormone [label="🧬 Hormonális reakció:\\n{hormones}", shape=ellipse, fillcolor="#FDE8E8", color="#DC2626"];
        step2 [label="{s2}", fillcolor="#FEE2E2", color="#DC2626", penwidth=1.5];
        step3 [label="{s3}\\n\\n🎭 {shield}", fillcolor="#FECACA", color="#B91C1C", penwidth=1.5];
        step4 [label="{s4}", fillcolor="#991B1B", fontcolor="white", color="#7F1D1D", penwidth=2];

        // Zöld megoldási csomópontok
        escape1 [label="{brake1}", fillcolor="#D1FAE5", color="#059669", penwidth=1.5];
        escape2 [label="{brake2}", fillcolor="#A7F3D0", color="#047857", penwidth=1.5];
        victory [label="✅ {true_need}", fillcolor="#065F46", fontcolor="white", color="#064E3B", penwidth=2];

        // Lefelé tartó spirál élek
        step1 -> hormone [color="#DC2626", style=dashed];
        hormone -> step2 [color="#DC2626", label=" Dopamin-várakozás"];
        step2 -> step3 [color="#B91C1C", label=" Józan ész kikapcsol"];
        step3 -> step4 [color="#7F1D1D", label=" Impulzus győz"];
        step4 -> step1 [color="#991B1B", style=dotted, label=" Szégyen-ciklus (újraindul)", constraint=false];

        // Zöld kilépési élek (Vészfékek)
        step2 -> escape1 [color="#059669", penwidth=1.8, label=" Kilépés / Súrlódás"];
        step3 -> escape2 [color="#047857", penwidth=1.8, label=" Gondolat leleplezése"];
        escape1 -> victory [color="#059669", penwidth=1.8];
        escape2 -> victory [color="#047857", penwidth=1.8];
    }}
    """

    st.graphviz_chart(dot_code, use_container_width=True)

    # Jelmagyarázat és mélyebb elemzés az ábra alatt
    col_leg1, col_leg2 = st.columns(2)
    with col_leg1:
        st.error("**🔴 Bal oldali útvonal (A Csapda):** A Jakab 1:14–15 szerinti lefelé tartó spirál. Figyeld meg a szaggatott visszacsatoló nyilat alulról felfelé: a tett utáni dopamin-zuhanás és szégyenérzet visszadob az 1. lépésbe.")
    with col_leg2:
        st.success("**🟢 Jobb oldali útvonal (A Szabadulás):** Minél korábban (már a 2. lépésnél) húzod be a vészféket, annál kevesebb akaraterőre van szükség, mert a prefrontális kéreg még aktív.")
