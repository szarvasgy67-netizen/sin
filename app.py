import streamlit as st
import json
import random

# Oldal konfiguráció
st.set_page_config(
    page_title="Kísértéstől a Bűnig – Neurobiológiai & Bibliai Iránytű",
    page_icon="🧭",
    layout="wide"
)

# --- JELSZÓVÉDELEM ---
def check_password():
    if st.session_state.get("authenticated", False):
        return True

    st.title("🔒 Védett hozzáférés")
    st.write("Az alkalmazás megnyitásához add meg a jelszót:")
    pwd = st.text_input("Jelszó:", type="password", key="login_pwd")

    if st.button("Belépés", type="primary"):
        if pwd and pwd == st.secrets.get("APP_PASSWORD", ""):
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("❌ Hibás jelszó!")
    return False

if not check_password():
    st.stop()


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
# Szellemi dimenzió és hadviselés (Efézus 6:12) a 16 kísértéshez
SPIRITUAL_WARFARE_MAP = {
    "kevelyseg": {
        "tactic": "A 'Saját trón' megtévesztése (Ézsaiás 14:13–14): elszigetel a kegyelemtől és a testvéri korrekciótól, mert azt suttogja, hogy nincs szükséged senkire.",
        "weapon": "Tudatos megalázkodás Isten hatalmas keze alatt (1Péter 5:5–6), dicsőítés (a fókusz áthelyezése Istenre) és mások szolgálata."
    },
    "paraznasag": {
        "tactic": "A szentség megszentségtelenítése és a 'Szégyen-vádolás' lánca (Jelenések 12:10): előbb elhiteti, hogy ártalmatlan, utána pedig bűntudattal bénít meg, hogy ne merj Isten elé állni.",
        "weapon": "Menekülés (1Korinthus 6:18), a szem szövetsége (Jób 31:1), megvallás világosságban (1János 1:7) és Krisztus vérének megváltó ereje."
    },
    "kapzsisag": {
        "tactic": "A Mammon szelleme (Máté 6:24): hamis biztonságérzetet és 'isteni' gondoskodást ígér a pénz által, miközben aláássa az Atyába vetett bizalmat.",
        "weapon": "Bőkezű, önkéntes adakozás (megtöri a Mammon hatalmát) és az Isten országának elsőbbsége (Máté 6:33)."
    },
    "harag": {
        "tactic": "'Helyet adni az ördögnek' (Efézus 4:26–27): a jogosnak tűnő indulatot keserűséggé és gyűlöletté mélyíti, amely megmérgezi a közösséget (Zsidók 12:15).",
        "weapon": "Azonnali megbocsátás döntése (Máté 6:14–15), áldás mondása a másikra és a bosszú átadása Istennek (Róma 12:19)."
    },
    "irigység": {
        "tactic": "A 'Gonosz szem' (Máté 20:15) és lázadás Isten szuverenitása ellen: elhiteti, hogy Isten fukar veled, és mások áldása tőled vesz el.",
        "weapon": "Hálaadás a saját elhívásodért és tudatos közbenjáró imádság azért, akire irigy vagy."
    },
    "torkossag": {
        "tactic": "A testi vágyak uralma a szellem felett (Filippi 3:19): a lelki éhséget testi pótszerekkel tompítja el, hogy elaltassa a szellemi éberséget.",
        "weapon": "Böjt és imádság (Máté 17:21) – a test alárendelése a Szentlélek vezetésének."
    },
    "restseg": {
        "tactic": "A 'Bénultság és Kábulat' szelleme (Ézsaiás 29:10): elrabolja a szellemi éberséget, elhiteti, hogy a tetteidnek nincs súlya, és elásatja a talentumaidat.",
        "weapon": "Ébredés és virrasztás (Efézus 5:14), az Ige hangos kimondása és azonnali engedelmesség az apró lépésekben."
    },
    "kepmutatas": {
        "tactic": "A 'Vallásos álarc' (2Timóteus 3:5): megőrzi a kegyesség látszatát, de megtagadja annak belső átformáló erejét, elzárva a valódi gyógyulástól.",
        "weapon": "Bűnvallás egymásnak (Jakab 5:16) – a sötétségben rejtegetett dolgok világosságra hozása megtöri az ellenség hatalmát."
    },
    "hazugsag": {
        "tactic": "A 'Hazugság atyjának' (János 8:44) közvetlen eszköze: párhuzamos valóságot épít, amelyben az ember elszakad az Igazság Szellemétől.",
        "weapon": "Az igazság öve (Efézus 6:14) – radikális őszinteség Isten és ember előtt, az elhallgatások azonnali korrekciója."
    },
    "balvanyimadas": {
        "tactic": "A figyelem és imádat eltérítése (1Korinthus 10:20): minden olyan dolog mögött, ami Isten helyére lép, szellemi kötődés és rabság alakul ki.",
        "weapon": "A bálványok lerombolása (böjt a képernyőtől/tárgytól) és a szív trónjának visszaadása Krisztusnak."
    },
    "aggodalmaskodas": {
        "tactic": "A 'Félelem szelleme' (2Timóteus 1:7): jövőbeli hazugságokkal és hamis próféciákkal bénítja meg a hitet, hogy ne tudj a jelenben szolgálni.",
        "weapon": "A hit pajzsa (Efézus 6:16) és a hálaadó imádság (Filippi 4:6–7), amely Isten békességével őrzi meg a szívet és az elmét."
    },
    "manipulacio": {
        "tactic": "A 'Kontroll és Jézabel-szellem' (Jelenések 2:20): Isten Szelleme helyett félelemmel, bűntudatkeltéssel és lelki nyomással próbál uralkodni mások szabad akaratán.",
        "weapon": "A szabadság tisztelete (2Korinthus 3:17), imádság a másikért (irányítás helyett) és szellemi megkülönböztetés."
    },
    "csalas_sikkasztas": {
        "tactic": "A 'Tolvaj' (János 10:10) mentalitása: elhiteti, hogy az áldás megszerzéséhez meg kell kerülni Isten törvényeit és a becsületes munkát.",
        "weapon": "Zákeus-féle jóvátétel (Lukács 19:8) és a tisztességes sáfárság helyreállítása."
    },
    "korrupcio": {
        "tactic": "A sötétség fejedelemségei (Efézus 6:12): a hatalmi pozíciókon keresztül rendszerszintű igazságtalanságot és vakságot épít ki.",
        "weapon": "Feddhetetlenség, az ajándékok/kivételezések elutasítása és az igazság nyílt képviselete."
    },
    "eroszak_bantalmazas": {
        "tactic": "A 'Gyilkos' szelleme (János 8:44): az Isten képmására teremtett ember méltóságának megtörése és megfélemlítése.",
        "weapon": "A békesség evangéliuma (Efézus 6:15), szelídség (Galata 5:22–23) és az erőszakos minták megtörése Krisztusban."
    },
    "ragalmazas_karaktergyilkossag": {
        "tactic": "A 'Vádló' (Diabolosz – szétdobáló) működése: a nyelvet a pokol tüzével gyújtja fel (Jakab 3:6), hogy szétszakítsa a testvéri egységet.",
        "weapon": "A nyelv megfékezése, áldó beszéd (Efézus 4:29) és a Máté 18:15 szerinti négyszemközti tisztázás."
    }
}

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
menu = st.sidebar.radio(
    "Válassz modult:",
    [
        "📚 Kísértés Katalógus",
        "🗺️ Vizuális Folyamatábra",
        "🚨 SOS Vészhelyzeti Megszakító",
        "🎭 Önámítás-Detektor Kvíz",
        "⚖️ 10-es Bűnszint-Mérő & Bibliai Karakterek",
        "🕊️ Hang-Megkülönböztető Iránytű",
        "🧮 Rágódás & Keserűség Kalkulátor"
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
            sw = SPIRITUAL_WARFARE_MAP.get(item["id"])
            if sw:
                st.markdown("#### ⚔️ Szellemi dimenzió és Hadviselés (Efézus 6:12)")
                st.error(f"**🕳️ Az ellenség stratégiája (Nyitott ajtó):** {sw['tactic']}\n\n**🛡️ Szellemi fegyverzet és ellenállás:** {sw['weapon']}")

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
# --- 5. MODUL: 10-ES BŰNSZINT-MÉRŐ & BIBLIAI KARAKTEREK ---
elif menu == "⚖️ 10-es Bűnszint-Mérő & Bibliai Karakterek":
    st.subheader("⚖️ A Bűn Fejlődési Stádiumai (1–10-es Skála) & Bibliai Esettanulmányok")
    st.markdown("*A Biblia szerint a bűn gyökere minden emberben ott van, de Jakab 1:14–15 alapján a szikrától a teljes megkeményedésig (áttétes pusztításig) különböző szinteken fejlődik.*")

    STAGE_INFO = {
        (1, 2): {
            "title": "1–2. szint: A Szikra és az Azonnali Határhúzás (Kívülről érkező 'tüzes nyíl')",
            "color": "success",
            "brain_and_soul": "Az inger vagy kísértő gondolat megjelenik (a szellemvilág kívülről kopogtat), de a józan döntés és a Szentlélek iránti engedelmesség azonnal eloltja a tüzes nyilat (Efézus 6:16). Még nincs nyitott ajtó.",
            "intervention": "🛡️ **Szükséges lépés:** Azonnali ellenállás az Igével (Máté 4:4), fizikai kilépés a helyzetből és imádság."
        },
        (3, 4): {
            "title": "3–4. szint: Elidőzés, Félelem és Pillanatnyi Botlás (A megnyíló rés)",
            "color": "info",
            "brain_and_soul": "A figyelem megállapodik az ingeren, vagy félelem/adrenalin-pánik hatására megtörténik a botlás. A sötétség erői a pszichés sebezhetőségen keresztül próbálnak vádolni (Jelenések 12:10), de a lelkiismeret még él.",
            "intervention": "⚡ **Szükséges lépés:** Fiziológiai reset, azonnali őszinte bűnvallás (1János 1:9 – ajtó bezárása) és a vádoló gondolatok elutasítása."
        },
        (5, 6): {
            "title": "5–6. szint: Tudatos Határátlépés és Önigazolás ('Helyet adni az ördögnek')",
            "color": "warning",
            "brain_and_soul": "A meg nem bánt, megideologizált bűn már belső fogódzót ('helyet' – Efézus 4:27) ad a démoni befolyásnak. A pszichológiai önámítás és a szellemi megtévesztés egymást erősíti.",
            "intervention": "🔍 **Szükséges lépés:** Az önámítás leleplezése, bűnbánat, közösségi elszámoltathatóság (Jakab 5:16) és jóvátétel."
        },
        (7, 8): {
            "title": "7–8. szint: 'Lavina-effektus' és Szellemi Megkötözöttség",
            "color": "error",
            "brain_and_soul": "A dopamin- és hatalmi körök beszűkítik a tudatot, miközben szellemi szinten a megtévesztés szelleme vakságot okoz (2Korinthus 4:4). A személy már 'szent' ideológiával védi a bűnt.",
            "intervention": "🚨 **Szükséges lépés:** Külső prófétai szembesítés ('Nátán-pillanat'), közbenjáró imádság, böjt és mély lelkigondozás."
        },
        (9, 10): {
            "title": "9–10. szint: Teljes Megkeményedés és Démoni Uralom / Pusztítás",
            "color": "error",
            "brain_and_soul": "A lelkiismeret elnémult (1Timóteus 4:2), a személyiségzavar és a szellemi sötétség teljesen összefonódott (mint Saul királynál vagy Júdásnál). A bűn már aktívan rombolja a környezetet.",
            "intervention": "🛑 **Szükséges lépés:** A környezet azonnali védelme, szabadító imádság és Krisztus hatalma alá való teljes alárendelés."
        }
    }

    BIBLICAL_CHARACTERS = [
        {
            "name": "József (Potifár felesége előtt)",
            "ref": "1Mózes 39:7–12",
            "level": 1,
            "root_sin": "Paráznaság / Bujaság",
            "situation": "Napi szintű, kitartó csábítás és hatalmi nyomás éri egy olyan helyzetben, ahol senki nem látná, ha engedne.",
            "analysis": "József nem kezd el alkudozni az elméjében: felismeri a kísértést, kimondja az igazságot ('hogyan követhetném el ezt a nagy gonoszságot?'), és fizikailag kimenekül a szobából.",
            "outcome": "✅ **Megállt az 1-es szinten:** A bűn nem fogant meg, mert a fizikai távolságtartás megelőzte a hormonális beszűkülést."
        },
        {
            "name": "Jób (A csapások és a fájdalom közepette)",
            "ref": "Jób 1:20–22; 3:1–26",
            "level": 2,
            "root_sin": "Aggodalmaskodás / Kétségbeesett Félelem",
            "situation": "Minden vagyonát, gyermekeit és egészségét elveszíti; keserűen panaszkodik és megkérdőjelezi saját születését is.",
            "analysis": "Jób a fájdalom legmélyén is a határnál marad: őszintén kiönti a haragját és értetlenségét Isten előtt, de nem tagadja meg és nem átkozza meg Istent.",
            "outcome": "✅ **Megállt a 2-es szinten:** A nyers, őszinte panasz Isten felé nem bűn, hanem a hit és a kapcsolat megőrzésének útja."
        },
        {
            "name": "Márta (A vendéglátás és szolgálat közben)",
            "ref": "Lukács 10:38–42",
            "level": 3,
            "root_sin": "Aggodalmaskodás / Irigység",
            "situation": "Miközben Jézust szolgálja ki, felgyülemlik benne a feszültség, és számonkéri Jézust, amiért Mária nem segít neki.",
            "analysis": "Jó szándékú szolgálatból indul, de a szorongás és az összehasonlítás miatt neheztelésbe csúszik át. Jézus szelíd szavára azonnal lehullik róla a feszültség.",
            "outcome": "🔄 **3-as szint – Gyors korrekció:** A lelkiismeret és a Jézussal való közvetlen kapcsolat azonnal helyreállította."
        },
        {
            "name": "Péter apostol (A főpap udvarán)",
            "ref": "Lukács 22:54–62",
            "level": 4,
            "root_sin": "Hazugság / Megtévesztés",
            "situation": "Jézus elfogása után, életveszélyben és pánikban háromszor is megesküszik rá, hogy nem ismeri a Mestert.",
            "analysis": "Ez nem előre kitervelt árulás, hanem akut adrenalin- és félelemvezérelt pánikreakció (a 'megfagyás' reflexe). Amint Jézus ránéz, a lelkiismerete azonnal áttöri a félelmet.",
            "outcome": "🔄 **4-es szint – Mély bűnbánat és helyreállás:** Keserves sírásra fakad, és később Jézus háromszoros kérdése ('Szeretsz-e engem?') teljesen helyreállítja."
        },
        {
            "name": "Jónás próféta (Menekülés és harag Ninive miatt)",
            "ref": "Jónás 1:1–3; 4:1–9",
            "level": 4,
            "root_sin": "Harag / Kevélység",
            "situation": "Isten parancsával ellentétes irányba hajózik, majd amikor Ninive megtér, haragra gerjed Isten irgalma miatt és halált kíván magának.",
            "analysis": "Makacs önfejűség és nemzeti büszkeség vezérli, de végig őszinte párbeszédben marad Istennel, aki türelmes kérdésekkel szembesíti az önzésével.",
            "outcome": "🔄 **4-es szint – Isteni türelem:** A duzzogás és menekülés ellenére nem keményedik meg véglegesen, mert hallgat Isten szavára."
        },
        {
            "name": "Ábrahám és Sára (Hágár története)",
            "ref": "1Mózes 16:1–6",
            "level": 5,
            "root_sin": "Aggodalmaskodás / Manipuláció",
            "situation": "Évekig várnak az ígéretre, majd türelmetlenségükben saját emberi megoldást ('kiskaput') eszelnek ki Hágáron keresztül.",
            "analysis": "Az 'Önámítás Pajzsa' klasszikus esete: 'Isten biztosan így akarja segíteni a saját ígéretét.' A tudatos határátlépés azonnal családi viszályhoz és Hágár elűzéséhez vezet.",
            "outcome": "⚠️ **5-ös szint – Következményekkel járó botlás:** Bár Isten kegyelme megmarad rajtuk, a türelmetlenségből született döntés generációs konfliktust indít el."
        },
        {
            "name": "Mózes (A szikla megütése Meríbánál)",
            "ref": "4Mózes 20:7–12",
            "level": 5,
            "root_sin": "Harag / Kevélység",
            "situation": "A nép állandó zúgolódása miatt felgyülemlett indulatában ahelyett, hogy szólna a sziklához (ahogy Isten kérte), kétszer ráüt a botjával és magának tulajdonítja a csodát.",
            "analysis": "Hosszú évek elfojtott frusztrációja robban ki egy pillanat alatt. Nem gonoszságból teszi, de vezetőként nyilvánosan eltorzítja Isten jellemét a nép előtt.",
            "outcome": "⚠️ **5-ös szint – Súlyos vezetői felelősség:** Megbocsátást nyer, de az engedetlenség miatt nem léphet be az Ígéret Földjére."
        },
        {
            "name": "Sámson (Delila és a határok feszegetése)",
            "ref": "Bírák 16:4–21",
            "level": 6,
            "root_sin": "Paráznaság / Kevélység",
            "situation": "Újra és újra eljátszik a titkával Delila ölében, elhitelve magával, hogy bármikor lerázza magáról a következményeket.",
            "analysis": "A bűn fokozatos eltompító hatása: a sorozatos határátlépések miatt észre sem veszi, hogy az Úr ereje már eltávozott tőle.",
            "outcome": "⚠️ **6-os szint – Fogság és ébredés:** A vakság és a rabság töri meg a kevélységét, és az utolsó imájában tér vissza Istenhez."
        },
        {
            "name": "Anániás és Szafira (A gyülekezeti adomány)",
            "ref": "Apostolok Cselekedetei 5:1–11",
            "level": 7,
            "root_sin": "Képmutatás / Kapzsiság",
            "situation": "Eladják a birtokukat, a pénz egy részét félreteszik, de a gyülekezet előtt úgy tesznek, mintha a teljes összeget adták volna oda.",
            "analysis": "Előre megbeszélt, közösségi elismerésre hajtó képmutatás. Nem kötelező mindent odaadniuk, de a 'szent' látszatért hazudnak a Szentléleknek.",
            "outcome": "🚨 **7-es szint – Azonnali ítélet:** A kezdeti gyülekezet tisztaságának védelmében a megtévesztés azonnal lelepleződik."
        },
        {
            "name": "Dávid király (Betsabé és Uriás)",
            "ref": "2Sámuel 11:1–27; 12:1–13",
            "level": 8,
            "root_sin": "Paráznaság / Korrupció / Erőszak",
            "situation": "A palota tetejéről meglátja Betsabét, magához viteti, majd amikor teherbe esik, a hűséges férjet, Uriást csellel a frontvonalban megöleti.",
            "analysis": "A 'lavina-effektus' tankönyvi példája: a szem kívánságából (3) házasságtörés (6), a lebukástól való félelemből pedig előre kitervelt gyilkosság (8) lesz. Nátán próféta példázata azonban áttöri a vakságát.",
            "outcome": "🔄 **8-as szint – Nátán-pillanat és megtérés:** A Zsoltárok 51 mély bűnbánatában megtörik a szíve, bár a bűn következményei végigkísérik a családját."
        },
        {
            "name": "Saul (Pál apostol megtérése előtt)",
            "ref": "Apostolok Cselekedetei 8:1–3; 9:1–9",
            "level": 8,
            "root_sin": "Erőszak / Kevélység",
            "situation": "Szent meggyőződéssel, hivatalos felhatalmazással tör be keresztény otthonokba, börtönbe veti a hívőket és helyesli István megkövezését.",
            "analysis": "Ideológiai megkeményedés: a harag és erőszak vallási buzgalom mögé bújik. Mivel őszintén hiszi, hogy Istennek szolgál, emberi érvek már nem hatnak rá.",
            "outcome": "⚡ **8-as szint – Damaszkuszi vészfék:** Csak egy közvetlen, radikális isteni beavatkozás (vakság és szembesítés) képes ledönteni az önámítás falát."
        },
        {
            "name": "Káin (Testvérgyilkosság az irigység miatt)",
            "ref": "1Mózes 4:3–16",
            "level": 9,
            "root_sin": "Irigység / Harag / Erőszak",
            "situation": "Isten nem fogadja el az áldozatát, de előre figyelmezteti: 'az ajtó előtt leselkedik a bűn, de te uralkodj rajta!' Káin mégis megöli Ábelt.",
            "analysis": "Tudatos elutasítása az önreflexiónak. A tett után sem bűnbánat, hanem cinikus elhárítás ('Őrzője vagyok én az én testvéremnek?') és önsajnálat következik.",
            "outcome": "🛑 **9-es szint – Megkeményedés és elidegenedés:** Elmegy az Úr színe elől, és a bűn láncreakciója a leszármazottaiban (Lámek) tovább fokozódik."
        },
        {
            "name": "Saul király (Féltékenység Dávidra)",
            "ref": "1Sámuel 18:6–11; 22:17–19; 28:7",
            "level": 9,
            "root_sin": "Irigység / Kevélység / Bálványimádás",
            "situation": "A kezdeti szerénységből eljut oda, hogy dárdát dob Dávidra, 85 papot lemészároltat, végül pedig halottidézőhöz fordul.",
            "analysis": "A hatalom és a státusz féltése fokozatosan felemészti a józan eszét. Minden figyelmeztetés után csak ideiglenesen sajnálkozik, de nem változtat.",
            "outcome": "🛑 **9-es szint – Teljes lelki összeomlás:** A krónikus irigység és paranoia elszigeteli Istentől és az emberektől is."
        },
        {
            "name": "Ahab király és Jezabel (Nábót szőlője)",
            "ref": "1Királyok 21:1–16",
            "level": 10,
            "root_sin": "Kapzsiság / Korrupció / Erőszak",
            "situation": "Ahab duzzog, mert Nábót nem adja el az ősi örökségét; Jezabel hamis tanúkat bérel fel, megkövezteti Nábótot, és birtokba veszik a szőlőt.",
            "analysis": "Rendszerszintű, hidegvérű hatalmi visszaélés, korrupció és gyilkosság egyetlen önző vágy kielégítésére. A lelkiismeret teljesen elnémult.",
            "outcome": "🛑 **10-es szint – Áttétes pusztítás:** A bűn már az egész ország igazságszolgáltását és erkölcsi rendjét megmérgezte."
        },
        {
            "name": "Júdás Iskariótes (Sikkasztás és árulás)",
            "ref": "János 12:4–6; Máté 26:14–16; 27:3–5",
            "level": 10,
            "root_sin": "Csalás / Kapzsiság / Képmutatás",
            "situation": "Miközben Jézussal jár, rendszeresen lop a közös kasszából, majd 30 ezüstpénzért hidegvérrel elárulja a Mesterét egy csókkal.",
            "analysis": "Hosszú időn át fenntartott kettős élet (képmutatás + kapzsiság), amely teljesen érzéketlenné tette Jézus szeretetére. Utólag csak kétségbeesett önvádra jut, kegyelemre nem.",
            "outcome": "🛑 **10-es szint – Tragikus végkifejlet:** A bűnbánat (metanoia – visszafordulás Istenhez) helyett a reménytelenségbe menekül."
        }
    ]
    tab1, tab2, tab3 = st.tabs([
        "🌡️ Interaktív 1–10-es Skála & Karakterek",
        "🎯 Játékos Karakter-Diagnózis Kvíz",
        "🤖 AI Modern Párhuzam & Karakter-Lekérdező"
    ])


    # --- TAB 1: INTERAKTÍV SKÁLA ---
    with tab1:
        st.write("Húzd a csúszkát **1-től 10-ig**, és nézd meg, hogyan mélyül el a bűn a szívben és az idegrendszerben, valamint kik álltak meg vagy buktak el ezen a szinten a Bibliában:")
        selected_level = st.slider("Válassz súlyossági / stádium-szintet (1 = első szikra, 10 = teljes megkeményedés):", 1, 10, 4)

        current_stage = None
        for (low, high), info in STAGE_INFO.items():
            if low <= selected_level <= high:
                current_stage = info
                break

        if current_stage:
            box_fn = getattr(st, current_stage["color"])
            box_fn(f"### {current_stage['title']}\n\n**🧠 Mi történik a szívben és az agyban?**\n{current_stage['brain_and_soul']}\n\n{current_stage['intervention']}")

        exact_chars = [c for c in BIBLICAL_CHARACTERS if c["level"] == selected_level]
        st.markdown(f"#### 📜 Bibliai karakterek pontosan a(z) **{selected_level}. szinten** ({len(exact_chars)} fő):")

        if not exact_chars:
            st.info("Ezen a pontos számon nincs kiemelt karakter, húzd a csúszkát 1 lépéssel feljebb vagy lejjebb!")
        else:
            for char in exact_chars:
                with st.container(border=True):
                    st.markdown(f"### 👤 {char['name']} — `{char['ref']}`")
                    st.caption(f"Gyökér-kísértés: **{char['root_sin']}** | Stádium: **{char['level']} / 10**")
                    st.write(f"**A helyzet:** {char['situation']}")
                    st.write(f"**Diagnózis:** {char['analysis']}")
                    st.markdown(char["outcome"])

    # --- TAB 2: JÁTÉKOS KARAKTER-DIAGNÓZIS KVÍZ ---
    with tab2:
        st.write("Olvasd el a bibliai karakter élethelyzetét, és tippeld meg az **1–10-es skálán**, hol tartott a bűn fejlődésének folyamatában!")

        if "char_quiz" not in st.session_state:
            st.session_state.char_quiz = random.choice(BIBLICAL_CHARACTERS)

        cq = st.session_state.char_quiz

        with st.container(border=True):
            st.markdown(f"### 👤 {cq['name']} (`{cq['ref']}`)")
            st.write(f"**Élethelyzet:** {cq['situation']}")

            guess_level = st.slider("Szerinted hányas szinten tartott ezen az 1–10-es skálán?", 1, 10, 5, key="char_guess_slider")

            col_c1, col_c2 = st.columns([1, 4])
            with col_c1:
                check_char_btn = st.button("Kiértékelés", type="primary", key="check_char")
            with col_c2:
                next_char_btn = st.button("Következő karakter ➡️", key="next_char")

            if check_char_btn:
                diff = abs(guess_level - cq["level"])
                if diff == 0:
                    st.success(f"🎯 **Telitalálat! Pontosan {cq['level']}/10-es szint.**")
                elif diff == 1:
                    st.success(f"👍 **Nagyon közel!** A pontos besorolás **{cq['level']}/10** (te {guess_level}-est tippeltél).")
                else:
                    st.warning(f"📊 **Eltérés:** A pontos besorolás **{cq['level']}/10** (te {guess_level}-est tippeltél).")

                st.info(f"**Gyökér-kísértés:** {cq['root_sin']}\n\n**Mélyelemzés:** {cq['analysis']}\n\n{cq['outcome']}")

            if next_char_btn:
                st.session_state.char_quiz = random.choice(BIBLICAL_CHARACTERS)
                st.rerun()

    # --- TAB 3: AI MODERN PÁRHUZAM & EXTRA BIBLIAI KARAKTER LEKÉRDEZŐ ---
    with tab3:
        st.write("Vess össze bibliai és modern karaktereket, és tárd fel a **szellemi, pszichés és döntési lépcsőfokokat**!")

        api_key = st.secrets.get("GEMINI_API_KEY", "")
        if not api_key:
            api_key = st.sidebar.text_input("🔑 Gemini API kulcs:", type="password", placeholder="AIzaSy...")

        if not api_key:
            st.warning("⚠️ Add meg a `GEMINI_API_KEY` kulcsot a Streamlit Secrets-ben, vagy írd be a bal oldalsávon megjelent mezőbe!")
        else:
            from google import genai
            client = genai.Client(api_key=api_key)

            def generate_with_fallback(prompt_text):
                candidate_models = [
                    "gemini-3.1-flash-lite",
                    "gemini-3.1-flash-lite-preview",
                    "gemini-3-flash",
                    "gemini-3-flash-preview",
                    "gemini-3.1-pro",
                    "gemini-3.1-pro-preview",
                    "gemini-3-pro-preview"
                ]

                try:
                    for m in client.models.list():
                        m_name = m.name.replace("models/", "")
                        if "gemini" in m_name and "2.5" not in m_name and m_name not in candidate_models:
                            if any(tag in m_name for tag in ["flash", "pro"]) and "embedding" not in m_name:
                                candidate_models.append(m_name)
                except Exception:
                    pass

                last_error = None
                for model_name in candidate_models:
                    try:
                        resp = client.models.generate_content(
                            model=model_name,
                            contents=prompt_text
                        )
                        return resp.text, model_name
                    except Exception as e:
                        last_error = e
                        continue

                raise RuntimeError(f"Egyik Gemini modell sem volt elérhető. Utolsó hiba: {last_error}")


            mode_ai = st.radio(
                "Válassz elemzési irányt:",
                [
                    "🔄 Bibliai karakter → Modern archetípus",
                    "🔎 Extra bibliai karakter elemzése",
                    "🎭 Ismert személy → Bibliai tükörkép"
                ],
                horizontal=True
            )

            # 1. MÓD: BIBLIAI -> MODERN
            if mode_ai == "🔄 Bibliai karakter → Modern archetípus":
                char_options = {f"{c['name']} ({c['level']}/10)": c for c in BIBLICAL_CHARACTERS}
                selected_char_label = st.selectbox("Válassz bibliai karaktert:", list(char_options.keys()))
                chosen_char = char_options[selected_char_label]

                if st.button("Modern párhuzam & Szellemi elemzés 🚀", type="primary"):
                    with st.spinner("Neurobiológiai, teológiai és szellemi összevetés készül..."):
                        prompt = f"""
                        Te egy keresztény teológus és klinikai szemléletű neurobiológiai szakértő vagy, aki komolyan veszi mind az idegtudományt, mind a bibliai szellemvilágot (Efézus 6:12).
                        Vedd alapul ezt a bibliai karaktert és diagnózist:
                        - Karakter: {chosen_char['name']} ({chosen_char['ref']})
                        - Súlyossági szint (1-10): {chosen_char['level']}/10
                        - Gyökér-kísértés: {chosen_char['root_sin']}
                        - Bibliai helyzet: {chosen_char['situation']}
                        - Elemzés: {chosen_char['analysis']}

                        Feladatod:
                        1. **21. századi modern tükörkép:** Mutass be egy pontos mai karaktert / élethelyzetet, aki ugyanezen a {chosen_char['level']}/10-es szinten működik.
                        2. **🛤️ Életelcsúszások és Milestone lépcsőfokok:** Írd le azt a 3–4 konkrét döntési mérföldkövet, ahogyan a kezdeti szikrából teljessé vált a bűn (Jakab 1:15), és hol lett volna a kiszállási pont.
                        3. **⚔️ Szellemi dimenzió és Hadviselés (Efézus 6:12):** Mutasd be, hogyan képeződött le a démoni megtévesztés, vádolás vagy megkötözés a pszichológiai és hormonális folyamatokban (hol nyílt ajtó az ellenségnek – Efézus 4:27).
                        4. **⚖️ Pszichés hajlam vs. Kiegyenlített pálya:** Elemezd, milyen esetleges személyiségzavar-jellegű sérülékenység tette csúszóssá a talajt, de mutass rá, hogyan egyenlítette ki Isten a pályát (figyelmeztetések, lelkiismeret, kegyelem), ami miatt a hajlam nem ad morális felmentést.
                        5. **🛡️ Önámítás és Konkrét Vészfék (Testi + Szellemi):** Hasonlítsd össze a belső monológjukat és a mai kilépési pontot.
                        Legyél mély, tárgyilagos és bibliailag hű.
                        """
                        try:
                            result_text, used_model = generate_with_fallback(prompt)
                            st.caption(f"🤖 Felhasznált modell: `{used_model}`")
                            st.markdown(result_text)
                        except Exception as err:
                            st.error(f"❌ Hiba történt a generálás során: {err}")

            # 2. MÓD: EXTRA BIBLIAI KARAKTER
            elif mode_ai == "🔎 Extra bibliai karakter elemzése":
                custom_char = st.text_input(
                    "Írj be bármilyen bibliai karaktert (pl. Salamon, Bálám, Eszsau, Tamás, Mária Magdolna, Zákeus, Gedeon):",
                    placeholder="pl. Salamon király vagy Bálám próféta..."
                )
                if st.button("Karakter elemzése az 1–10-es skálán 🔍", type="primary") and custom_char:
                    with st.spinner(f"{custom_char} életútjának és szellemi-pszichés dinamikájának elemzése..."):
                        prompt = f"""
                        Te egy keresztény teológus és klinikai szemléletű neurobiológiai szakértő vagy, aki komolyan veszi mind az idegtudományt, mind a bibliai szellemvilágot (Efézus 6:12).
                        Elemezd a következő bibliai karaktert a 'Kísértéstől a Bűnig' 1–10-es súlyossági skálája alapján:

                        Vizsgált karakter: {custom_char}

                        Add meg az eredményt ebben a pontos struktúrában:
                        - **Bibliai igehelyek:** (pontos hivatkozások)
                        - **Bűnszint besorolás:** X / 10 (indoklással, miért ezen a szinten állt meg vagy bukott el)
                        - **🛤️ Életelcsúszások és Milestone lépcsőfokok:** (a 3–4 konkrét döntési lépcsőfok, ahogyan a bűn kifejlődött vagy megállt)
                        - **⚔️ Szellemi dimenzió és Démoni befolyás:** (hogyan használták ki a sötétség erői a belső kívánságot/sebezhetőséget, milyen 'nyitott ajtó' jött létre, és hogyan képeződött ez le pszichológiailag/hormonálisan)
                        - **⚖️ Pszichés hajlam vs. Kiegyenlített pálya:** (milyen temperamentum, sebzettség vagy személyiségzavar-jellegű dinamika hajtotta, és hogyan biztosított Isten mégis egyenlő esélyt és figyelmeztetést a helyes döntéshez – miért nincs felmentés)
                        - **Az Önámítás Pajzsa & Tanulság:** (mi volt a belső monológja, és mi ebből a szellemi-gyakorlati tanulság ma)
                        """
                        try:
                            result_text, used_model = generate_with_fallback(prompt)
                            st.caption(f"🤖 Felhasznált modell: `{used_model}`")
                            st.markdown(result_text)
                        except Exception as err:
                            st.error(f"❌ Hiba történt a generálás során: {err}")

            # 3. MÓD: ISMERT SZEMÉLY -> BIBLIAI TÜKÖRKÉP
            else:
                col_p1, col_p2 = st.columns([2, 2])
                with col_p1:
                    famous_person = st.text_input(
                        "Írj be egy ismert személyt (történelmi, közéleti, kulturális vagy fiktív karaktert):",
                        placeholder="pl. Steve Jobs, Napóleon, Elon Musk, II. Erzsébet..."
                    )
                with col_p2:
                    person_context = st.text_input(
                        "Opcionális fókusz / életszakasz:",
                        placeholder="pl. a hatalma csúcsán, vagy egy konkrét döntése kapcsán..."
                    )

                if st.button("Bibliai tükörkép & Szellemi elemzés 🧭", type="primary") and famous_person:
                    with st.spinner(f"Bibliai párhuzam és szellemi-pszichés dinamikák elemzése: {famous_person}..."):
                        context_line = f"Kiemelt kontextus / életszakasz: {person_context}" if person_context else "Általános életút és fő karaktervonások alapján."
                        prompt = f"""
                        Te egy keresztény teológus és klinikai szemléletű neurobiológiai szakértő vagy, aki komolyan veszi mind az idegtudományt, mind a bibliai szellemvilágot (Efézus 6:12).
                        A feladatod, hogy a megadott ismert személyhez (tárgyilagos, nem ítélkező, hanem a szellemi, pszichológiai és lelki dinamikákat elemző módon) hozzárendeld a legpontosabb **bibliai tükörképet (karaktert)** a 'Kísértéstől a Bűnig' 1–10-es súlyossági skálája alapján.

                        Vizsgált ismert személy: {famous_person}
                        {context_line}

                        Add meg az elemzést ebben a pontos struktúrában:
                        - **Legpontosabb bibliai tükörkép:** [Bibliai karakter neve + pontos bibliai igehelyek]
                        - **Bűnszint besorolás:** X / 10 (részletes indoklással, miért ezen a szinten találkozik a két életút dinamikája)
                        - **🛤️ Életelcsúszások és Milestone lépcsőfokok:** (hasonlítsd össze a 3–4 kulcsfontosságú döntési lépcsőfokot, ahogyan mindkét életútban a kezdeti kompromisszumokból kialakult a végső állapot)
                        - **⚔️ Szellemi dimenzió és Démoni befolyás (Efézus 6:12):** (mutasd be, hogyan képeződött le a szellemi megtévesztés vagy hatalmi/irigységi/félelem-szellem befolyása a pszichológiai működésükben és hormonális jutalmazási körükben)
                        - **⚖️ Pszichés hajlam vs. Kiegyenlített pálya:** (milyen esetleges személyiségzavar-jellegű vonások vagy gyerekkori hiányok könnyítették meg a csúszást, de hol voltak azok a józan, lelkiismereti és külső figyelmeztető pontok, amelyekkel Isten/a valóság kiegyenlítette a pályát – miért maradt meg a személyes felelősség)
                        - **Közös gyökér-kísértés, Önámítás és Vészfék:** (mi volt a közös belső igazoló monológjuk, és mi a legfontosabb testi-szellemi tanulság a mai hívők számára)
                        """
                        try:
                            result_text, used_model = generate_with_fallback(prompt)
                            st.caption(f"🤖 Felhasznált modell: `{used_model}`")
                            st.markdown(result_text)
                        except Exception as err:
                            st.error(f"❌ Hiba történt a generálás során: {err}")
# --- 6. MODUL: HANG-MEGKÜLÖNBÖZTETŐ IRÁNYTŰ ---
elif menu == "🕊️ Hang-Megkülönböztető Iránytű":
    st.subheader("🕊️ Kinek a hangját hallod? – Szent Szellem, Lelkiismeret vagy Démoni befolyás")
    st.markdown("*Egyetlen cselekvésre vagy élethelyzetre három teljesen eltérő belső reakció érkezhet. Tanuld meg felismerni a forrást, és találd meg a békesség egyensúlypontját (1János 4:1; Kolossé 3:15).*")

    VOICE_SCENARIOS = {
        "😔 Elbuktál egy visszatérő kísértésben": {
            "action": "Megint ugyanabba a bűnbe estél bele, amiből már sokszor meg akartál szabadulni.",
            "holy_spirit": "🕊️ **Szent Szellem (Meggyőzés és Helyreállítás):** „Ez a tett nem méltó ahhoz, akivé Krisztusban tettelek. Valld meg őszintén, zárd be a kiskaput, és állj fel – az én kegyelmem elég neked.” *(1János 1:9; 2Korinthus 12:9)*",
            "conscience": "🧭 **Lelkiismeret (Jelzőrendszer):** „Átléptél egy határt, amit helytelennek tartasz. Belső feszültséget érzel, amíg nem rendezed a dolgot.” *(Róma 2:15)*",
            "demonic": """🐍 **Démoni befolyás 4 arca (Ellentmondásos támadások):**
- **🎭 Hazugság atyja:** „Nem is volt ez igazi bűn, mindenki ezt csinálja, felesleges ezen rágódni.”
- **⚖️ Vádló:** „Te egy reménytelen, képmutató keresztény vagy, Istennek már elege van belőled.”
- **🗡️ Embergyilkos:** „Úgysem tudsz megváltozni, add fel a hitet és a közösséget is!”
- **😨 Félelemkeltő:** „Most biztosan elveszítetted az üdvösségedet és büntetés fog érni!”""",
            "harmony": "⚖️ **A Harmónia Pontja (Békesség-szintézis):** Nem bagatellizálom el a botlást (nem hallgatok a Hazugság atyjára), de nem is menekülök el Isten elől szégyenemben (nem hallgatok a Vádlóra). Megvallom a konkrét tettet Istennek, teszek egy gyakorlati lépést a kiskapu bezárásáért, és elfogadom a teljes bűnbocsánatot *(Róma 8:1)*."
        },
        "🔍 Béreai éberség / Red flag egy gyülekezeti tanításnál": {
            "action": "Egyébként kedves pásztor olyan témát érint (pl. adakozás, tekintély), ami a múltbeli rossz tapasztalataid miatt azonnal vészcsengőt indít el benned.",
            "holy_spirit": "🕊️ **Szent Szellem (Béreai tisztánlátás):** „Vizsgálj meg mindent az Írások és a gyümölcsök fényében! Nem kényszerből, hanem szabad szívvel, józanul dönts.” *(ApCsel 17:11; 2Korinthus 9:7)*",
            "conscience": "🧭 **Lelkiismeret (Spirituális immunrendszer):** A korábbi sérülések miatt érzékenyebben jelez – megóv attól, hogy újra vakon alárendeld magad, de figyelni kell, hogy ne vetítsd rá a múltat a jelenre.",
            "demonic": """🐍 **Démoni befolyás 4 arca (Ellentmondásos támadások):**
- **🎭 Hazugság atyja:** „Ha kérdezel és vizsgálódsz, lázadó és engedetlen vagy a tekintélynek!”
- **⚖️ Vádló:** „Bűnös vagy, amiért gyanakszol – te már képtelen vagy az igazi bizalomra!”
- **🗡️ Embergyilkos:** „Minden pásztor egyforma, csak a pénzedre hajtanak – zárd be a szívedet és menekülj minden közösségből!”
- **😨 Félelemkeltő:** „Ha nem engedelmeskedsz kritikátlanul, átok ér és kimaradsz Isten áldásaiból!”""",
            "harmony": "⚖️ **A Harmónia Pontja (Nyitott szív + Bölcs határok):** Megőrzöm a nyitott, megbocsátó szívemet a jelenlegi közösség felé (nem ítélem el őket a múltam alapján), de megtartom a felnőtt, béreai szabadságomat: a sáfárságomról Isten előtt, átlátható alapokon döntök *(Kolossé 3:15)*."
        },
        "🗣️ Türelmetlen és bántó voltál valakivel": {
            "action": "Feszült voltál, és kemény, bántó szavakat vágtál egy családtagod vagy testvéred fejéhez.",
            "holy_spirit": "🕊️ **Szent Szellem:** „A szavaiddal fájdalmat okoztál. Menj oda hozzá még ma, kérj tőle bocsánatot alázattal, és építsd fel, amit leromboltál.” *(Máté 5:23–24; Efézus 4:29)*",
            "conscience": "🧭 **Lelkiismeret:** „Ez a hangnem nem volt igazságos és nem tükrözte az értékrendedet. Nyugtalan vagy, amíg elnézést nem kérsz.”",
            "demonic": """🐍 **Démoni befolyás 4 arca (Ellentmondásos támadások):**
- **🎭 Hazugság atyja:** „Ő provokált ki, teljesen jogos volt, hogy helyretetted!”
- **⚖️ Vádló:** „Látod, semmit nem fejlődtél, ugyanolyan indulatos és alkalmatlan ember maradtál!”
- **🗡️ Embergyilkos:** „Ne kérj bocsánatot, csak megalázod magad – jobb, ha megszakítod vele a kapcsolatot!”
- **😨 Félelemkeltő:** „Ezzel örökre tönkretetted a kapcsolatot, már úgysem fog megbocsátani!”""",
            "harmony": "⚖️ **A Harmónia Pontja (Alázat és Helyreállítás):** Nem védem az indulatomat, de nem is süllyedek önsajnálatba. Odamegyek hozzá, bocsánatot kérek a bántó stílusért (a tényeket pedig higgadtan tisztázom, ha szükséges), és visszaállítom a békességet *(Efézus 4:26)*."
        },
        "🛌 Fáradt vagy, és nemet mondasz egy szolgálatra": {
            "action": "Kimerült vagy testileg és lelkileg, ezért nemet mondasz egy újabb feladatra, hogy pihenj.",
            "holy_spirit": "🕊️ **Szent Szellem:** „A test a Szentlélek temploma. A pihenés és a csendesség nem önzés, hanem a bölcs sáfárság része – nálam megnyugvást találsz.” *(Márk 6:31; Zsoltárok 23:2)*",
            "conscience": "🧭 **Lelkiismeret:** Ha törvénykező közegből jössz, a lelkiismereted tévesen bűntudatot jelezhet, mert azt tanultad, hogy csak a teljesítményed tesz értékessé *(1Korinthus 8:7)*.",
            "demonic": """🐍 **Démoni befolyás 4 arca (Ellentmondásos támadások):**
- **🎭 Hazugság atyja:** „Istennek csak az számít, mennyit robotolsz – ha pihensz, hűtlen vagy!”
- **⚖️ Vádló:** „Önző és lusta vagy, mások sokkal többet áldoznak nálad!”
- **🗡️ Embergyilkos:** „Szakadj meg a munkában, vagy ha nemet mondasz, hagyd ott az egész gyülekezetet!”
- **😨 Félelemkeltő:** „Ha most nem vállalod el, minden összeomlik és Isten félretesz téged!”""",
            "harmony": "⚖️ **A Harmónia Pontja (Bölcs sáfárság):** Elfogadom, hogy teremtmény vagyok, nem pedig Megváltó – nem nekem kell egyedül megtartanom a világot. Békességgel nemet mondok, feltöltődöm Isten jelenlétében, és csak annyit vállalok, amire valóban erőt adott *(Máté 11:28–30)*."
        }
    }

    tab_v1, tab_v2 = st.tabs(["📊 Szituációs Példák & Harmónia Pontja", "🔍 Saját Cselekvés / Gondolat Szétszálazó (AI)"])

    # --- TAB 1: SZITUÁCIÓS PÉLDÁK ---
    with tab_v1:
        selected_scene = st.selectbox("Válassz egy konkrét cselekvést / élethelyzetet:", list(VOICE_SCENARIOS.keys()))
        scene = VOICE_SCENARIOS[selected_scene]

        st.info(f"**📌 A cselekvés / helyzet:** {scene['action']}")

        col_v1, col_v2 = st.columns(2)
        with col_v1:
            st.success(scene["holy_spirit"])
            st.warning(scene["conscience"])
        with col_v2:
            st.error(scene["demonic"])

        st.success(scene["harmony"])

        st.divider()
        st.markdown("### 🎚️ Interaktív Erény-Egyensúly Csúszka (Diabolosz vs. Krisztusi Szintézis)")
        st.write("A *diabolosz* („szétdobáló”) két végletre szakítja szét Isten összetartozó erényeit. **Mozgasd a csúszkát** a két szélsőség között, és keresd meg a középső egyensúlyi zónát (a Krisztusi szintézist)!")

        VIRTUE_SLIDERS = {
            "⚖️ Igazság vs. Szeretet (Efézus 4:15)": {
                "left_name": "Kíméletlen keménység (Szeretet nélküli igazság)",
                "right_name": "Elvtelen megalkuvás (Igazság nélküli 'szeretet')",
                "left_extreme": "**🔴 Bal oldali árok – Kíméletlen keménység:** Kimondod a nyers tényeket, de irgalom és empátia nélkül. Ez megaláz, rombol és elidegenít.",
                "left_warn": "**🟠 Közelítesz a keménységhez:** Bár a tények igazak, a hangnem már kezd túl élessé válni – vigyázz, nehogy a büszkeség vegye át az irányítást!",
                "right_extreme": "**🔴 Jobb oldali árok – Elvtelen megalkuvás:** A hamis békesség kedvéért elhallgatod a nyilvánvaló hazugságot vagy visszaélést.",
                "right_warn": "**🟠 Közelítesz a megalkuváshoz:** A konfliktuskerülés miatt már kezded feladni a tisztánlátást – ne hagyd, hogy a félelem elhallgattasson!",
                "synthesis": "🟢 **KRISZTUSI SZINTÉZIS (Efézus 4:15 – „Az igazságot követve szeretetben”):** A tényeket tisztán és bátran kimondod, de nem bántásból, hanem a másik és a közösség épüléséért, alázattal és szelídséggel."
            },
            "🔍 Béreai éberség vs. Testvéri bizalom (Máté 10:16)": {
                "left_name": "Cinikus gyanakvás (Bizalom nélküli éberség)",
                "right_name": "Naiv vakság (Éberség nélküli bizalom)",
                "left_extreme": "**🔴 Bal oldali árok – Cinikus gyanakvás:** Mindenkiben rejtett hátsó szándékot látsz, bezárod a szívedet, és képtelen vagy a közösségre.",
                "left_warn": "**🟠 Közelítesz a gyanakváshoz:** A múltbeli sebek miatt kezd túlpörögni a védelmi reflexed – figyelj, hogy ne vetítsd rá a régi mintát ártatlan emberekre!",
                "right_extreme": "**🔴 Jobb oldali árok – Naiv vakság:** 'A szeretet mindent elhisz' alapon kikapcsolod a józan eszedet, és nem nézed a gyümölcsöket.",
                "right_warn": "**🟠 Közelítesz a vaksághoz:** Túlságosan előlegezed a bizalmat anélkül, hogy megvizsgálnád a tanításokat és a gyümölcsöket *(ApCsel 17:11)*!",
                "synthesis": "🟢 **KRISZTUSI SZINTÉZIS (Máté 10:16 – „Okosak mint a kígyók, szelídek mint a galambok”):** Nyitott, jóindulatú szívvel fordulsz az emberek felé, de a tanításokat és a gyümölcsöket mindig az Írásokhoz méred."
            },
            "🕊️ Kegyelem vs. Szentség (János 1:14; 8:11)": {
                "left_name": "Törvénykező önvád (Kegyelem nélküli szentség)",
                "right_name": "Olcsó kegyelem (Szentség nélküli kegyelem)",
                "left_extreme": "**🔴 Bal oldali árok – Törvénykező önvád:** Úgy érzed, minden botlásod után újra ki kell érdemelned Isten szeretetét, és állandó félelemben élsz.",
                "left_warn": "**🟠 Közelítesz a törvénykezéshez:** Kezdesz a saját teljesítményedre támaszkodni Krisztus befejezett munkája helyett.",
                "right_extreme": "**🔴 Jobb oldali árok – Olcsó kegyelem:** 'Isten úgyis megbocsát' alapon közömbössé válsz a bűn súlya és pusztító következményei iránt.",
                "right_warn": "**🟠 Közelítesz a könnyelműséghez:** Kezded elbagatellizálni a határokat azzal, hogy a kegyelem majd úgyis elfedi.",
                "synthesis": "🟢 **KRISZTUSI SZINTÉZIS (János 8:11 – „Én sem ítéllek el téged: menj el, és többé ne vétkezz!”):** A kegyelem nem a bűnre ad engedélyt, hanem erőt és méltóságot ad a felálláshoz és a tisztasághoz."
            },
            "👑 Alázat vs. Krisztusi méltóság (János 13:3–5)": {
                "left_name": "Önutálat / Mártíromság (Méltóság nélküli 'alázat')",
                "right_name": "Felsőbbrendűségi gőg (Alázat nélküli méltóság)",
                "left_extreme": "**🔴 Bal oldali árok – Önutálat és mártíromság:** Elhiteted magaddal, hogy az alázat egyenlő azzal, hogy lábtörlőként mindenki átgázolhat rajtad.",
                "left_warn": "**🟠 Közelítesz az önfeladáshoz:** Kezded összekeverni az önkéntes szolgálatot az egészségtelen önértékelési hiánnyal.",
                "right_extreme": "**🔴 Jobb oldali árok – Felsőbbrendűségi gőg:** Az ajándékaidat vagy szellemi látásodat arra használod, hogy mások fölé emeld magad.",
                "right_warn": "**🟠 Közelítesz a kevélységhez:** Kezded saját érdemnek tekinteni azt, amit kegyelemből kaptál *(1Korinthus 4:7)*.",
                "synthesis": "🟢 **KRISZTUSI SZINTÉZIS (János 13:3–5):** Jézus pontosan tudta, hogy *'minden az ő kezébe adatott'* (teljes méltóság), és éppen ebből a belső erőből hajolt le megmosni a tanítványok lábát (valódi alázat)."
            },
            "🛡️ Megbocsátás vs. Egészséges határhúzás (Róma 12:18–19)": {
                "left_name": "Keserűség és bosszúvágy (Megbocsátás nélküli határ)",
                "right_name": "Határtalan eltűrés (Határhúzás nélküli 'megbocsátás')",
                "left_extreme": "**🔴 Bal oldali árok – Keserűség és bosszúvágy:** Évekig dédelgeted a sérelmet, és igazságtételt követelsz a saját szíved megmérgezése árán.",
                "left_warn": "**🟠 Közelítesz a keserűséghez:** A jogos önvédelem kezd átcsúszni haragba és állandó rágódásba *(Zsidók 12:15)*.",
                "right_extreme": "**🔴 Jobb oldali árok – Határtalan eltűrés:** A 'megbocsátás' nevében újra és újra visszamész egy bántalmazó, romboló helyzetbe.",
                "right_warn": "**🟠 Közelítesz a határtalansághoz:** Összekevered a szívbeli elengedést azzal, hogy feltétel nélkül újra bizalmat szavazol egy bűnbánat nélküli embernek.",
                "synthesis": "🟢 **KRISZTUSI SZINTÉZIS (Róma 12:18–19):** A megbocsátás **feltétel nélküli** (elengedem a bosszút és átadom Istennek), a bizalom és a közelség viszont **feltételhez kötött** (valódi változáshoz és gyümölcsökhöz)."
            }
        }

        selected_slider_pair = st.selectbox("Válassz erénypárt a vizsgálathoz:", list(VIRTUE_SLIDERS.keys()))
        s_data = VIRTUE_SLIDERS[selected_slider_pair]

        col_lbl1, col_lbl2, col_lbl3 = st.columns([2, 1, 2])
        with col_lbl1:
            st.caption(f"⬅️ **-50:** {s_data['left_name']}")
        with col_lbl2:
            st.caption("🎯 **0:** Krisztusi Szintézis")
        with col_lbl3:
            st.caption(f"**+50:** {s_data['right_name']} ➡️")

        balance_val = st.slider(
            "Hol tartasz most ezen a skálán? (Húzd a csúszkát!)",
            min_value=-50,
            max_value=50,
            value=0,
            step=5,
            key="virtue_balance_slider"
        )

        # Dinamikus visszajelzés a csúszka állása alapján
        if balance_val <= -25:
            st.error(f"📊 **Pozíció: {balance_val} (Erős bal oldali szélsőség)**\n\n{s_data['left_extreme']}")
        elif -25 < balance_val < -10:
            st.warning(f"📊 **Pozíció: {balance_val} (Eltolódás balra)**\n\n{s_data['left_warn']}")
        elif -10 <= balance_val <= 10:
            st.success(f"📊 **Pozíció: {balance_val} (Egyensúlyi zóna)**\n\n{s_data['synthesis']}")
        elif 10 < balance_val < 25:
            st.warning(f"📊 **Pozíció: +{balance_val} (Eltolódás jobbra)**\n\n{s_data['right_warn']}")
        else:
            st.error(f"📊 **Pozíció: +{balance_val} (Erős jobb oldali szélsőség)**\n\n{s_data['right_extreme']}")


    # --- TAB 2: SAJÁT CSELEKVÉS SZÉTSZÁLAZÓ (AI) ---
    with tab_v2:
        st.write("Írj le egy **konkrét cselekvést, döntést vagy belső gondolatot**, és az AI megmutatja a három válaszforrást, a 4 démoni taktikát, a **Harmónia Pontját**, és elhelyezi a helyzetedet az **Erény-Egyensúly Csúszkán**!")

        api_key = st.secrets.get("GEMINI_API_KEY", "")
        if not api_key:
            api_key = st.sidebar.text_input("🔑 Gemini API kulcs:", type="password", placeholder="AIzaSy...", key="voice_api_key")

        if not api_key:
            st.warning("⚠️ Add meg a `GEMINI_API_KEY` kulcsot a Streamlit Secrets-ben, vagy írd be a bal oldalsávon!")
        else:
            from google import genai
            import re
            client = genai.Client(api_key=api_key)

            # Az 1. fülön beállított csúszka kontextusának kiolvasása (ha már használta)
            prev_pair = st.session_state.get("selected_slider_pair_key", None)
            prev_val = st.session_state.get("virtue_balance_slider", None)
            slider_context = ""
            if prev_pair and prev_val is not None:
                st.caption(f"🔗 Összekötve az 1. fül csúszkájával: **{prev_pair}** (aktuális pozíció: `{prev_val}`)")
                slider_context = f"\nA felhasználó az 1. fülön ezt az erénypárt és pozíciót állította be: {prev_pair} -> {prev_val} (-50 = bal szélsőség, 0 = Krisztusi szintézis, +50 = jobb szélsőség)."

            user_action = st.text_area(
                "Írd le a cselekvést vagy a helyzetet:",
                placeholder="Írd ide a konkrét cselekvést, helyzetet vagy belső vívódást..."
            )

            if st.button("3 hang szétválasztása & Csúszka-kiértékelés 🕊️🎚️", type="primary") and user_action:
                with st.spinner("A válaszforrások, a Harmónia Pontja és az egyensúlyi pozíció elemzése..."):
                    available_pairs = list(VIRTUE_SLIDERS.keys())
                    prompt = f"""
                    Te egy érett, empatikus keresztény lelkigondozó, teológus és pszichológiai szakértő vagy.
                    A felhasználó megadott egy konkrét cselekvést, élethelyzetet vagy egy hallott tanítással kapcsolatos reflexiót.

                    KÖTELEZŐ TEOLÓGIAI ÉS MÓDSZERTANI ALAPELVEK:
                    1. **Kettős látószög (Ne ragadd ki a kontextusból!):** Soha ne csak a felhasználó belső reakcióját vizsgáld! Mindig vizsgáld meg **egyszerre mindkét oldalt**:
                       - **A) A külső hatás / tanító / másik fél cselekedete:** Megáll-e a Szentírás (különösen az Újszövetség és a kegyelem evangéliuma) mérlegén? Ha téves tanítás vagy manipuláció történt (pl. újszövetségi hívők fenyegetése a Malakiás-átokkal – Galata 3:13; 2Kor 9:7), mondd ki világosan és tárgyilagosan, hogy a tanítás az adott ponton bibliailag téves volt!
                       - **B) A felhasználó belső reakciója:** A fenti tények fényében értékeld a felhasználó válaszát! Ha jogos vészjelzést (Red alert) érzett egy téves tanításnál, **ne fogd a múltbeli traumájára vagy túlérzékenységére** – ismerd el, hogy ez egészséges béreai éberség, miközben segítesz elválasztani a téves tanítást a jó szándékú személytől.
                    2. **A Jézusi határvonal:** A **béreai vizsgálódás** (ApCsel 17:11; 1Thessz 5:21; Máté 7:16) bibliai kötelesség, NEM ítélkezés. Az **ítélkezés** (Máté 7:1; Jakab 4:12) az emberi szív végső kárhoztatása, ami kizárólag Isten privilégiuma.

    # --- TAB 2: SAJÁT CSELEKVÉS SZÉTSZÁLAZÓ (AI) ---
    with tab_v2:
        st.write("Írj le egy **konkrét cselekvést, döntést vagy belső gondolatot**, és az AI megmutatja a három válaszforrást, a 4 démoni taktikát, a **Harmónia Pontját**, és elhelyezi a helyzetedet az **Erény-Egyensúly Csúszkán**!")

        api_key = st.secrets.get("GEMINI_API_KEY", "")
        if not api_key:
            api_key = st.sidebar.text_input("🔑 Gemini API kulcs:", type="password", placeholder="AIzaSy...", key="voice_api_key")

        if not api_key:
            st.warning("⚠️ Add meg a `GEMINI_API_KEY` kulcsot a Streamlit Secrets-ben, vagy írd be a bal oldalsávon!")
        else:
            from google import genai
            import re
            client = genai.Client(api_key=api_key)

            prev_pair = st.session_state.get("selected_slider_pair_key", None)
            prev_val = st.session_state.get("virtue_balance_slider", None)
            slider_context = ""
            if prev_pair and prev_val is not None:
                st.caption(f"🔗 Összekötve az 1. fül csúszkájával: **{prev_pair}** (aktuális pozíció: `{prev_val}`)")
                slider_context = f"\nA felhasználó az 1. fülön ezt az erénypárt és pozíciót állította be: {prev_pair} -> {prev_val} (-50 = bal szélsőség, 0 = Krisztusi szintézis, +50 = jobb szélsőség)."

            user_action = st.text_area(
                "Írd le a cselekvést vagy a helyzetet:",
                placeholder="Írd ide a konkrét cselekvést, helyzetet vagy belső vívódást..."
            )

            if st.button("3 hang szétválasztása & Csúszka-kiértékelés 🕊️🎚️", type="primary") and user_action:
                with st.spinner("A válaszforrások, a Harmónia Pontja és az egyensúlyi pozíció elemzése..."):
                    available_pairs = list(VIRTUE_SLIDERS.keys())
                    prompt = f"""
                    Te egy érett, empatikus keresztény lelkigondozó, teológus és pszichológiai szakértő vagy.
                    A felhasználó megadott egy konkrét cselekvést, élethelyzetet vagy egy hallott tanítással kapcsolatos reflexiót.

                    KÖTELEZŐ TEOLÓGIAI ÉS MÓDSZERTANI ALAPELVEK:
                    1. **Kettős látószög (Ne ragadd ki a kontextusból!):** Soha ne csak a felhasználó belső reakcióját vizsgáld! Mindig vizsgáld meg **egyszerre mindkét oldalt**:
                       - **A) A külső hatás / tanító / másik fél cselekedete:** Megáll-e a Szentírás (különösen az Újszövetség és a kegyelem evangéliuma) mérlegén? Ha téves tanítás vagy manipuláció történt (pl. újszövetségi hívők fenyegetése a Malakiás-átokkal – Galata 3:13; 2Kor 9:7), mondd ki világosan és tárgyilagosan, hogy a tanítás az adott ponton bibliailag téves volt!
                       - **B) A felhasználó belső reakciója:** A fenti tények fényében értékeld a felhasználó válaszát! Ha jogos vészjelzést (Red alert) érzett egy téves tanításnál, **ne fogd a múltbeli traumájára vagy túlérzékenységére** – ismerd el, hogy ez egészséges béreai éberség, miközben segítesz elválasztani a téves tanítást a jó szándékú személytől.
                    2. **A Jézusi határvonal:** A **béreai vizsgálódás** (ApCsel 17:11; 1Thessz 5:21; Máté 7:16) bibliai kötelesség, NEM ítélkezés. Az **ítélkezés** (Máté 7:1; Jakab 4:12) az emberi szív végső kárhoztatása, ami kizárólag Isten privilégiuma.

                    Cselekvés / Helyzet / Gondolat: {user_action}
                    {slider_context}

                    Add meg a választ pontosan ebben a struktúrában, gyakorlatias, bibliailag hű és léleképítő stílusban:

                    ### 0. 🔍 A Helyzet Objektív Mérlege (A külső hatás ÉS a belső válasz együtt)
                    (Röviden, tárgyilagosan elemezd mindkét oldalt: mi volt a másik fél/tanító szavainak vagy tettének bibliai valóságtartalma, és ehhez képest mennyire volt jogos a te reakciód?)

                    ### 1. 🕊️ A Szent Szellem válasza (Béreai tisztánlátás, igazság és szabadság)
                    (Hogyan erősíti meg Isten Szelleme a józan vizsgálódást és a szabadságot, miközben békességet ad? Adj hozzá 1-2 pontos bibliai igét!)

                    ### 2. 🧭 A Lelkiismeret válasza (A belső jelzőrendszer)
                    (Hogyan reagál az emberi lelkiismeret? Mutass rá, hogyan segít a lelkiismeret a határok meghúzásában, és mire figyeljen a felhasználó, hogy ne csússzon át hamis bűntudatba vagy rágódásba.)

                    ### 3. 🐍 A Démoni befolyás 4 arca (Ellentmondásos támadások)
                    Bontsd le pontosan erre a 4 bibliai taktikára, és mindegyikhez adj egy rövid, konkrét ellenállási mondatot:
                    - **🎭 A Hazugság atyja (János 8:44 – A valóság torzítója):** (Hogyan próbálja elferdíteni a tényeket – akár a téves tanítás igazolásával, akár a józan éberség 'lázadásként' való beállításával?)
                    - **⚖️ A Vádló (Jelenések 12:10 – Az identitás támadója):** (Hogyan próbál hamis bűntudattal szégyenbe zárni és elszigetelni?)
                    - **🗡️ Az Embergyilkos (János 8:44; 10:10 – A romboló):** (Hogyan próbál kapcsolatokat, bizalmat vagy a szolgálat örömét kioltani?)
                    - **😨 A Félelemkeltő (2Timóteus 1:7 – A pánikkeltő):** (Milyen fenyegetéssel vagy átok-félelemmel próbál manipulálni és megbénítani?)

                    ### 4. ⚖️ A Harmónia Pontja (Békesség-szintézis – Kolossé 3:15)
                    (Fogalmazz meg egyetlen tiszta, józan, békességet adó egyensúlyi álláspontot és gyakorlati lépést!)

                    VÉGÜL a válasz legeslegvégére illessz be egyetlen JSON blokkot ebben a pontos formátumban, amely megmutatja, melyik erénypár érintett leginkább az alábbiak közül, és hol áll jelenleg a felhasználó a -50 és +50 közötti skálán (FONTOS: ha a felhasználó józanul megkülönbözteti a téves tanítást és a szeretetteljes személyt, miközben szabadon szolgál, az 0 közeli Krisztusi szintézis, NEM negatív szélsőség!):
                    Választható erénypárok pontos nevei: {available_pairs}
                    ```json
                    {{"pair": "pontos név a fenti listából", "score": 0, "reason": "1 mondatos indoklás, amely mindkét felet figyelembe veszi"}}
                    ```
                    """
                    try:
                        models_to_try = [
                            "gemini-3.1-flash-lite",
                            "gemini-3.1-flash-lite-preview",
                            "gemini-3-flash",
                            "gemini-3-flash-preview",
                            "gemini-3.1-pro",
                            "gemini-3.1-pro-preview",
                            "gemini-3-pro-preview"
                        ]
                        try:
                            for m in client.models.list():
                                m_name = m.name.replace("models/", "")
                                if "gemini" in m_name and "2.5" not in m_name and m_name not in models_to_try:
                                    if any(tag in m_name for tag in ["flash", "pro"]) and "embedding" not in m_name:
                                        models_to_try.append(m_name)
                        except Exception:
                            pass

                        res_text, used_m, last_err = None, None, None
                        for m_name in models_to_try:
                            try:
                                resp = client.models.generate_content(model=m_name, contents=prompt)
                                res_text, used_m = resp.text, m_name
                                break
                            except Exception as e:
                                last_err = e
                                continue

                        if res_text:
                            slider_eval = None
                            json_match = re.search(r"```json\s*(\{.*?\})\s*```", res_text, re.DOTALL)
                            if json_match:
                                try:
                                    slider_eval = json.loads(json_match.group(1))
                                except Exception:
                                    slider_eval = None
                                clean_text = res_text[:json_match.start()].strip()
                            else:
                                clean_text = res_text

                            st.session_state.ai_voice_result = clean_text
                            st.session_state.ai_voice_model = used_m
                            st.session_state.ai_slider_eval = slider_eval
                        else:
                            st.error(f"❌ Egyik modell sem válaszolt. Utolsó hiba részletei: {last_err}")
                    except Exception as err:
                        st.error(f"❌ Váratlan hiba történt: {err}")

            if "ai_voice_result" in st.session_state and st.session_state.ai_voice_result:
                st.caption(f"🤖 Felhasznált modell: `{st.session_state.get('ai_voice_model', '')}`")
                st.markdown(st.session_state.ai_voice_result)

                s_eval = st.session_state.get("ai_slider_eval")
                if s_eval and s_eval.get("pair") in VIRTUE_SLIDERS:
                    st.divider()
                    st.markdown("### 🎚️ Helyzeted az Erény-Egyensúly Csúszkán (Élő Kiértékelés)")
                    matched_pair = s_eval["pair"]
                    ai_score = int(max(-50, min(50, s_eval.get("score", 0))))
                    ai_score = round(ai_score / 5) * 5

                    st.info(f"**Érintett erénypár:** {matched_pair}\n\n**AI diagnózis a pozíciódról (`{ai_score}`):** {s_eval.get('reason', '')}")

                    p_data = VIRTUE_SLIDERS[matched_pair]
                    c_a1, c_a2, c_a3 = st.columns([2, 1, 2])
                    with c_a1:
                        st.caption(f"⬅️ **-50:** {p_data['left_name']}")
                    with c_a2:
                        st.caption("🎯 **0:** Krisztusi Szintézis")
                    with c_a3:
                        st.caption(f"**+50:** {p_data['right_name']} ➡️")

                    interactive_val = st.slider(
                        "Próbáld ki a csúszka mozgatását a Krisztusi szintézis (0) irányába:",
                        min_value=-50,
                        max_value=50,
                        value=ai_score,
                        step=5,
                        key="ai_linked_slider"
                    )

                    if interactive_val <= -25:
                        st.error(f"📊 **Aktuális állás: {interactive_val}**\n\n{p_data['left_extreme']}")
                    elif -25 < interactive_val < -10:
                        st.warning(f"📊 **Aktuális állás: {interactive_val}**\n\n{p_data['left_warn']}")
                    elif -10 <= interactive_val <= 10:
                        st.success(f"📊 **Aktuális állás: {interactive_val} (Harmónia Pontja)**\n\n{p_data['synthesis']}")
                    elif 10 < interactive_val < 25:
                        st.warning(f"📊 **Aktuális állás: +{interactive_val}**\n\n{p_data['right_warn']}")
                    else:
                        st.error(f"📊 **Aktuális állás: +{interactive_val}**\n\n{p_data['right_extreme']}")




# --- 7. MODUL: RÁGÓDÁS & KESERŰSÉG KALKULÁTOR ---
elif menu == "🧮 Rágódás & Keserűség Kalkulátor":
    st.subheader("🧮 Rágódás & Keserűség Kalkulátor (Zsidók 12:15)")
    st.markdown("*Mérd fel, hogy az adott helyzeten való gondolkodásod még az építő **béreai tisztánlátás** (egészséges feldolgozás), vagy már a **kortizol-alapú rágódás és keserűség** zónájában jár!*")

    st.divider()

    col_k1, col_k2 = st.columns([1, 1])

    with col_k1:
        st.markdown("#### 1. Gyakoriság, időtartam és fókusz")
        frequency_choice = st.selectbox(
            "Milyen gyakran és mennyi ideig foglalkozol ezzel a témával?",
            [
                "Havonta néhányszor, 1–5 percig (természetes emlékfelidézés)",
                "Heti 1–2 alkalommal, 5–15 percig (egészséges feldolgozás / reflexió)",
                "Naponta 1–2 alkalommal, 15–30 percig (kezdődő mentális körforgás)",
                "Naponta többször, összesen 30–60 percig (aktív rágódás)",
                "Szinte állandóan (napi 1+ óra), nehezen tudok másra figyelni"
            ],
            index=1
        )

        duration_days = st.selectbox(
            "Mióta része az életednek ez a téma?",
            [
                "Friss helyzet (1–3 napja történt)",
                "Néhány hete tartó feldolgozás (1–4 hét)",
                "Hónapok óta visszatérő téma (1–6 hónap)",
                "Évek óta tartó tapasztalat / múltbeli ügy (6+ hónap)"
            ]
        )

        thought_direction = st.radio(
            "Mi a gondolataid fő iránya, amikor eszedbe jut?",
            [
                "🔍 Tisztánlátás és tanulság levonása (hogy legközelebb bölcsebb legyek)",
                "🔄 Folyamatos visszajátszás ('Mit kellett volna mondanom, miért tette ezt?')",
                "⚔️ Igazságszolgáltatás / Leleplezés vágya ('Bárcsak mindenki látná, milyen valójában')"
            ]
        )

    with col_k2:
        st.markdown("#### 2. Kiváltó ok és testi-szellemi tünetek")
        is_boredom = st.checkbox("💡 Sokszor csak 'unalomból' vagy üresjáratban (pl. vezetés, várakozás közben) jön elő")
        sym_sleep = st.checkbox("Elalvás előtt vagy ébredéskor azonnal beindulnak ezek a gondolatok")
        sym_body = st.checkbox("Testi feszültséget érzek (gyomorgörcs, szapora pulzus, állkapocs-szorítás), ha rá gondolok")
        sym_talk = st.checkbox("A baráti/családi beszélgetéseim újra és újra erre a témára terelődnek")
        sym_prayer = st.checkbox("Az imádságomban vagy bibliaolvasásomban is megjelenik a feszültség / igazságérzeti vita")
        sym_joy = st.checkbox("Észrevettem, hogy cinikusabb, bizalmatlanabb vagy ingerlékenyebb lettem másokkal is")

    st.divider()

    if st.button("Rágódás-index kiszámítása 📊", type="primary", use_container_width=True):
        freq_scores = {
            "Havonta néhányszor, 1–5 percig (természetes emlékfelidézés)": 4,
            "Heti 1–2 alkalommal, 5–15 percig (egészséges feldolgozás / reflexió)": 10,
            "Naponta 1–2 alkalommal, 15–30 percig (kezdődő mentális körforgás)": 25,
            "Naponta többször, összesen 30–60 percig (aktív rágódás)": 38,
            "Szinte állandóan (napi 1+ óra), nehezen tudok másra figyelni": 48
        }
        score = freq_scores[frequency_choice]

        # Ha alacsony a gyakoriság (heti pár perc), az évek óta tartó téma nem számít súlyosbítónak
        is_low_freq = score <= 10
        duration_scores = {
            "Friss helyzet (1–3 napja történt)": 4,
            "Néhány hete tartó feldolgozás (1–4 hét)": 8,
            "Hónapok óta visszatérő téma (1–6 hónap)": 6 if is_low_freq else 15,
            "Évek óta tartó tapasztalat / múltbeli ügy (6+ hónap)": 5 if is_low_freq else 22
        }
        score += duration_scores[duration_days]

        direction_scores = {
            "🔍 Tisztánlátás és tanulság levonása (hogy legközelebb bölcsebb legyek)": 0,
            "🔄 Folyamatos visszajátszás ('Mit kellett volna mondanom, miért tette ezt?')": 12,
            "⚔️ Igazságszolgáltatás / Leleplezés vágya ('Bárcsak mindenki látná, milyen valójában')": 20
        }
        score += direction_scores[thought_direction]

        symptoms_count = sum([sym_sleep, sym_body, sym_talk, sym_prayer, sym_joy])
        score += symptoms_count * 3

        # Unalom / üresjárat korrekció: ha üresjáratban jön elő, az inkább dopamin-keresés, nem mély keserűség
        if is_boredom and score > 15:
            score -= 8

        score = max(0, min(score, 100))

        # Eredmény megjelenítése
        st.metric("Aktuális Rágódás & Keserűség Index", f"{score} / 100%")
        st.progress(score / 100)

        if is_boredom:
            st.info("💡 **Unalom / Üresjárat-jelzés:** Mivel a gondolat főleg tétlen pillanatokban bukkan fel, az agyad ilyenkor csak alacsony dopaminszint mellett keres egy intenzív emléket 'ingerként'. Ez nem lelki kudarc – egyszerűen válts át egy 2 perces aktív cselekvésre vagy hálaadásra!")

        if score <= 25:
            st.success("### 🟢 1. Zóna: Béreai tisztánlátás és egészséges feldolgozás (0–25%)")
            st.write("""
            **Diagnózis:** A heti 1–2 alkalommal jelentkező, néhány perces visszatekintés teljesen természetes emlékezeti és tanulási folyamat. Nem a sérelem irányít téged, hanem te kezeled a tapasztalatot, és utána könnyedén visszatérsz a jelen feladataihoz.
            - **🧬 Neurobiológia:** A prefrontális kéreg (racionális elemzés) aktív, nincs krónikus kortizol-terhelés.
            - **✝️ Bibliai iránytű:** *„Mindent vizsgáljatok meg, a jót tartsátok meg!”* (1Thesszalonika 5:21). Nincs okod bűntudatra emiatt – adj hálát a tisztánlátásodért, és lépj tovább!
            """)

        elif score <= 55:
            st.info("### 🟡 2. Zóna: Kezdődő mentális körforgás (26–55%)")
            st.write("""
            **Diagnózis:** A jogos vizsgálódás kezd átcsúszni ismétlődő visszajátszásba. Az agyad még megoldást keres, de már ugyanazokat a köröket futja új információ nélkül.
            - **🧬 Neurobiológia:** Enyhe, visszatérő amygdala-aktiváció; minden felidézés újra kivált egy kisebb stresszhormon-löketet.
            - **🛡️ Kilépési lépés:** Jelölj ki egy tudatos „gondolkodási keretet” (pl. írd le papírra egyszer és mindenkorra a tanulságokat), és amikor újra felbukkan a téma, tudatosan válts fókuszt.
            """)

        elif score <= 80:
            st.warning("### 🟠 3. Zóna: Aktív rágódás és Kortizol-csapda (56–80%)")
            st.write("""
            **Diagnózis:** A helyzet vagy személy már „bérel helyet a gondolataidban”. A jogos igazságérzetedet az idegrendszered folyamatos vészhelyzetként éli meg.
            - **🧬 Neurobiológia:** Krónikus kortizol- és adrenalin-hurok. Az agyad összekeveri az emlék felidézését a jelenlegi fizikai veszéllyel, ami alvászavarhoz és kimerüléshez vezet.
            - **⚔️ Szellemi & Gyakorlati reset:**
              1. **Beszélgetés-böjt:** Tarts 14 nap szünetet – ne beszélj erről a témáról senkivel.
              2. **Ítélet átadása:** Mondd ki imában: *„Uram, én megértettem a tanulságot, a végső igazságszolgáltatást most leteszem a Te kezedbe.”* (Róma 12:19).
            """)

        else:
            st.error("### 🔴 4. Zóna: A keserűség gyökere – Veszélyzóna (81–100%)")
            st.write("""
            **Diagnózis:** A Zsidókhoz írt levél 12:15 figyelmeztetése vált aktuálissá: *„...nehogy a keserűségnek bármely gyökere felnövekedve kárt okozzon, és sokakat megfertőzzön.”* Bár a sérelem vagy az igazságtalanság valós volt, a folyamatos rágódás most már téged és a kapcsolataidat mérgezi.
            - **🧬 Neurobiológia:** Tartós szimpatikus idegrendszeri túlpörgés, beszűkült figyelem és érzelmi kimerülés (kiégés).
            - **🛑 Azonnali szabadulási protokoll:**
              1. **Radikális elengedés (Megbocsátás mint döntés):** Nem a másik tettét mented fel, hanem saját magadat szabadítod ki a börtönből.
              2. **Külső bizalmi segítség:** Beszélj egy érett lelkigondozóval vagy keresztény szakemberrel, aki segít lezárni ezt a fejezetet.
              3. **Fókuszcsere (Filippi 4:8):** Tudatosan építs be új, alkotó célokat a napjaidba, hogy az agyad új idegpályákat építsen.
            """)

