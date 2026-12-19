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

# Jogos igazságérzet / egészséges határhúzás példák a kvízhez
HEALTHY_REALITY_CASES = [
    {
        "monologue": "Őszintén és higgadtan elmondtam neki négyszemközt, hogy a viselkedése megbántott és átlépett egy határt, mert szeretném, ha tisztán látnánk egymást.",
        "explanation": "Ez nem harag vagy ítélkezés, hanem a Máté 18:15 szerinti egészséges, négyszemközti határhúzás és az igazság szeretetben való kimondása (Efézus 4:15)."
    },
    {
        "monologue": "Látom a tényeket: ez a döntés szakmailag és erkölcsileg is káros a közösségre, ezért nemet mondok rá, még akkor is, ha ebből konfliktus lesz.",
        "explanation": "A valóság józan, tényszerű megfogalmazása nem kevélység vagy lázadás, hanem bibliai józanság és felelősségvállalás."
    },
    {
        "monologue": "Most nagyon elfáradtam lelkileg és testileg is, ezért ma este nemet mondok az újabb szolgálatra, pihenek és imádkozom, hogy holnap újra erőm legyen.",
        "explanation": "A határaid ismerete és a pihenés (Sabbath-elv) nem restség (acedia), hanem bölcs sáfárság a saját testeddel és lelkeddel."
    },
    {
        "monologue": "Ez a kapcsolat vagy munkahelyi környezet folyamatosan rombolja a méltóságomat és a hitemet, ezért távolságot tartok és segítséget kérek.",
        "explanation": "Az önvédelem és a mérgező helyzetekből való kilépés nem szeretetlenség vagy megbocsátás hiánya, hanem egészséges önazonosság."
    },
    {
        "monologue": "A kérdésre válaszolva tárgyilagosan elmondtam a vezetőnek, hogy mi történt, szépítés és rosszindulat nélkül, mert az átláthatóság mindenkinek érdeke.",
        "explanation": "A tények tárgyilagos közlése az illetékes személynek nem rágalmazás vagy pletyka, hanem az igazság szolgálata."
    },
    {
        "monologue": "Átgondoltam a családi költségvetést, és félretettem egy biztonsági tartalékot a várható kiadásokra, majd hálát adtam Istennek azért, amink van.",
        "explanation": "A józan tervezés és tartalékolás (Példabeszédek 21:20) nem aggodalmaskodás vagy kapzsiság, ha békesség és hála kíséri."
    }
]

# Segédfüggvény a pajzsok egységes lekéréséhez (visszafelé is kompatibilis)
def get_shields(item):
    if "selfDeceptionShields" in item and item["selfDeceptionShields"]:
        return item["selfDeceptionShields"]
    elif "selfDeceptionShield" in item:
        return [{"attitude": "🎭 Alapértelmezett belső kifogás", "monologue": item["selfDeceptionShield"]}]
    return []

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
    categories = ["Összes kategória"] + sorted(list(set(t["category"] for t in temptations)))
    selected_cat = st.sidebar.selectbox("Szűrés kategória szerint:", categories)

    all_hormones = sorted(list(set(h for t in temptations for h in t["hormonalMechanism"]["primaryHormones"])))
    selected_hormone = st.sidebar.selectbox("Szűrés érintett hormon szerint:", ["Összes hormon"] + all_hormones)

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

                st.markdown("#### 🎭 Az Önámítás Pajzsa (Belső monológok)")
                shields = get_shields(item)
                if shields:
                    attitude_map = {s["attitude"]: s["monologue"] for s in shields}
                    selected_att = st.selectbox(
                        "Milyen gondolatmenettel szoktad ezt megindokolni?",
                        ["— Válassz hozzáállást a tükörhöz —"] + list(attitude_map.keys()),
                        key=f"shield_sel_{item['id']}"
                    )
                    if selected_att != "— Válassz hozzáállást a tükörhöz —":
                        st.warning(f"„{attitude_map[selected_att]}”")

                # ÚJ: Bűn vagy Jogos Igazságérzet? (Valóság-teszt)
                with st.popover("⚖️ Bűn vagy Jogos Igazságérzet? (Valóság-teszt)", use_container_width=True):
                    st.markdown("**Sokszor a valóság kimondására is rásütjük, hogy bűn. Ellenőrizd 3 kérdéssel:**")
                    q1 = st.checkbox("1. A valóság tisztázása / határhúzás a célom (nem a másik megalázása)?", key=f"v1_{item['id']}")
                    q2 = st.checkbox("2. Higgadt állapotban, nem pedig dühből vagy bosszúból reagálok?", key=f"v2_{item['id']}")
                    q3 = st.checkbox("3. Tényszerűen azt mondom ki, ami történt (túlzás és hátbatámadás nélkül)?", key=f"v3_{item['id']}")

                    score = sum([q1, q2, q3])
                    if score == 3:
                        st.success("✅ **Jogos igazságérzet / Egészséges határhúzás:** Ez nem bűn! A tények kimondása szeretettel és józansággal bibliai kötelesség (Efézus 4:15; Máté 18:15).")
                    elif score in (1, 2):

                        st.warning("⚠️ **Vegyes állapot:** A helyzet valós lehet, de az indulat vagy a módszer már csúszik át önigazolásba. Érdemes előbb megnyugodni.")
                    else:
                        st.info("Jelöld be a fenti állításokat, ha igazak a jelenlegi helyzetedre!")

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

        related_ids = trigger.get("relatedTemptations", [])
        related_items = [t for t in temptations if t["id"] in related_ids]
        if related_items:
            st.markdown("#### 🔗 Kapcsolódó csapdák, amelyekre most fogékonyabb vagy:")
            for r in related_items:
                st.markdown(f"- **{r['name']}** ({r['replacesTrueNeed']})")



# --- 3. MODUL: ÖNÁMÍTÁS-DETEKTOR KVÍZ ---
elif menu == "🎭 Önámítás-Detektor Kvíz":
    st.subheader("🎭 Bűn vagy Jogos Igazságérzet? – Önámítás-Detektor")
    st.write("Döntsd el első lépésben, hogy ez a gondolat a valóság józan megfogalmazása, vagy egy kísértés önigazolása!")

    def generate_quiz_question():
        pool = []
        for t in temptations:
            for s in get_shields(t):
                pool.append({
                    "is_healthy": False,
                    "name": t["name"],
                    "attitude": s["attitude"],
                    "monologue": s["monologue"],
                    "explanation": t["replacesTrueNeed"]
                })
        for h in HEALTHY_REALITY_CASES:
            pool.append({
                "is_healthy": True,
                "name": "✅ Jogos igazságérzet / Egészséges határhúzás (Nem bűn)",
                "attitude": "⚖️ Valóság és józanság",
                "monologue": h["monologue"],
                "explanation": h["explanation"]
            })
        return random.choice(pool)

    if "quiz_data" not in st.session_state:
        st.session_state.quiz_data = generate_quiz_question()
    if "quiz_step1" not in st.session_state:
        st.session_state.quiz_step1 = None  # "healthy" vagy "sin"

    q_data = st.session_state.quiz_data

    st.info(f"**Belső monológ / Gondolat:**\n\n### „{q_data['monologue']}”")

    # 1. LÉPÉS: Két nagy döntési gomb egymás mellett
    col_g1, col_g2 = st.columns(2)
    with col_g1:
        if st.button("✅ Valóság / Jogos igazságérzet (Nem bűn)", use_container_width=True):
            st.session_state.quiz_step1 = "healthy"
    with col_g2:
        if st.button("🐍 Önámítás / Kísértés (Bűn)", use_container_width=True):
            st.session_state.quiz_step1 = "sin"

    # 2. LÉPÉS: Értékelés a választás alapján
    if st.session_state.quiz_step1 == "healthy":
        if q_data["is_healthy"]:
            st.success("🎯 **Telitalálat! Ez nem bűn.**")
            st.write(q_data["explanation"])
        else:
            st.error(f"❌ **Ez sajnos önámítás!** Itt a **{q_data['name']}** próbálja igazolni magát ({q_data['attitude']}).")
            st.write(f"**Valódi szükséglet, amit helyettesít:** {q_data['explanation']}")

    elif st.session_state.quiz_step1 == "sin":
        if q_data["is_healthy"]:
            st.warning("⚠️ **Vigyázat, itt túlzott a bűntudat!** Ez valójában egy egészséges határhúzás vagy ténymegállapítás, nem bűn.")
            st.write(q_data["explanation"])
        else:
            st.success("👍 **Jól érezted, ez valóban önámítás!** Melyik kísértés hangja ez pontosan?")
            sin_options = ["— Válassz a listából —"] + [t["name"] for t in temptations]
            selected_sin = st.selectbox("Melyik kísértés próbálja ezzel igazolni magát?", sin_options, key="sin_select")

            if selected_sin != "— Válassz a listából —":
                if selected_sin == q_data["name"]:
                    st.success(f"🎯 **Tökéletes diagnózis!** Ez a **{q_data['name']}** ({q_data['attitude']}).")
                    st.write(f"**Valódi szükséglet, amit helyettesít:** {q_data['explanation']}")
                else:
                    st.error(f"❌ **Majdnem!** Ez konkrétan a **{q_data['name']}** csapdájához tartozik ({q_data['attitude']}).")
                    st.write(f"**Valódi szükséglet, amit helyettesít:** {q_data['explanation']}")

    st.divider()
    if st.button("Következő helyzet ➡️"):
        st.session_state.quiz_data = generate_quiz_question()
        st.session_state.quiz_step1 = None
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

    shields = get_shields(item)
    primary_shield = shields[0]["monologue"] if shields else ""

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
    shield = wrap_text(f"Önámítás: „{primary_shield}”")
    true_need = wrap_text(f"VALÓDI MEGOLDÁS:\\n{item['replacesTrueNeed']}")
    brake1 = wrap_text(f"🛑 VÉSZFÉK 1 (Inger-szint):\\n{counter_1}")
    brake2 = wrap_text(f"✝️ VÉSZFÉK 2 ({jesus_ref}):\\n{counter_2}")

    dot_code = f"""
    digraph TemptationFlow {{
        rankdir=TB;
        bgcolor="transparent";
        node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=11, margin="0.18,0.12"];
        edge [fontname="Helvetica", fontsize=10];

        step1 [label="{s1}", fillcolor="#FFF3CD", color="#D97706", penwidth=1.5];
        hormone [label="🧬 Hormonális reakció:\\n{hormones}", shape=ellipse, fillcolor="#FDE8E8", color="#DC2626"];
        step2 [label="{s2}", fillcolor="#FEE2E2", color="#DC2626", penwidth=1.5];
        step3 [label="{s3}\\n\\n🎭 {shield}", fillcolor="#FECACA", color="#B91C1C", penwidth=1.5];
        step4 [label="{s4}", fillcolor="#991B1B", fontcolor="white", color="#7F1D1D", penwidth=2];

        escape1 [label="{brake1}", fillcolor="#D1FAE5", color="#059669", penwidth=1.5];
        escape2 [label="{brake2}", fillcolor="#A7F3D0", color="#047857", penwidth=1.5];
        victory [label="✅ {true_need}", fillcolor="#065F46", fontcolor="white", color="#064E3B", penwidth=2];

        step1 -> hormone [color="#DC2626", style=dashed];
        hormone -> step2 [color="#DC2626", label=" Dopamin-várakozás"];
        step2 -> step3 [color="#B91C1C", label=" Józan ész kikapcsol"];
        step3 -> step4 [color="#7F1D1D", label=" Impulzus győz"];
        step4 -> step1 [color="#991B1B", style=dotted, label=" Szégyen-ciklus (újraindul)", constraint=false];

        step2 -> escape1 [color="#059669", penwidth=1.8, label=" Kilépés / Súrlódás"];
        step3 -> escape2 [color="#047857", penwidth=1.8, label=" Gondolat leleplezése"];
        escape1 -> victory [color="#059669", penwidth=1.8];
        escape2 -> victory [color="#047857", penwidth=1.8];
    }}
    """

    st.graphviz_chart(dot_code, use_container_width=True)

    col_leg1, col_leg2 = st.columns(2)
    with col_leg1:
        st.error("**🔴 Bal oldali útvonal (A Csapda):** A Jakab 1:14–15 szerinti lefelé tartó spirál. Figyeld meg a szaggatott visszacsatoló nyilat alulról felfelé: a tett utáni dopamin-zuhanás és szégyenérzet visszadob az 1. lépésbe.")
    with col_leg2:
        st.success("**🟢 Jobb oldali útvonal (A Szabadulás):** Minél korábban (már a 2. lépésnél) húzod be a vészféket, annál kevesebb akaraterőre van szükség, mert a prefrontális kéreg még aktív.")
