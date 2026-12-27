import streamlit as st

def render():
    st.subheader("🧬 Generációs Sémák & A Szavak Neurobiológiája")
    st.markdown("*Hogyan válnak a gyerekkori tekintélymondatok és családi minták idegrendszeri 'programkódokká' (introjekció, sémák, önbeteljesítő jóslatok) – és hogyan írhatod át őket? (Róma 12:2)*")

    SCHEMA_CATALOG = {
        "🚫 Csökkentértékűség / Szégyen séma ('Te mindig elrontod / Belőled nem lesz semmi')": {
            "origin": "Kritikus, megszégyenítő vagy elérhetetlen elvárásokat támasztó szülők, tanárok, tekintélyek mondatai.",
            "neurobiology": "🧠 **Idegrendszeri lenyomat:** Gyermekkorban a prefrontális kéreg (kritikus szűrő) még éretlen, ezért a tekintély szavai közvetlenül az érzelmi memóriába (amygdala) íródnak. Felnőttkorban minden apró hiba azonnal aktiválja a szégyen- és kortizol-választ, mintha újra életveszélyes elutasítás történne.",
            "self_fulfilling": "🔄 **Önbeteljesítő kör (A pszichológiai 'átok'):** Mivel tudat alatt elhiszed, hogy 'úgyis elrontod', túlzott szorongással vágsz bele a feladatokba (ami tényleg rontja a teljesítményt), vagy el sem indulsz – így a jóslat újra és újra igazolja önmagát.",
            "rewiring": "🛠️ **Kognitív & Bibliai újrahuzalozás:** Különítsd el a *tettet* az *identitásodtól*! Az, hogy hibáztál, egy esemény, nem pedig a lényeged. *(Efézus 2:10 – 'Mert az ő alkotása vagyunk...')*"
        },
        "⛓️ Kudarcra ítéltség / Szűkösség séma ('Nekünk sosem sikerülhet / Mi ilyen sorsra születtünk')": {
            "origin": "Generációkon átívelő családi narratívák, kilátástalanság, szegénységi vagy áldozati mentalitás átörökítése.",
            "neurobiology": "🧠 **Idegrendszeri lenyomat:** A tükörneuronok és a korai kötődés révén az agy megtanulja, hogy a biztonság a 'láthatatlanságban' és a kockázatkerülésben van. A siker vagy az előrelépés paradox módon szorongást kelt, mert ismeretlen terep az idegrendszernek.",
            "self_fulfilling": "🔄 **Önbeteljesítő kör:** Tudat alatti önszabotázs: amikor közel kerülsz egy áttöréshez, az idegrendszered 'vészféket' húz, hogy visszatérjen az ismerős, bár fájdalmas családi egyensúlyhoz.",
            "rewiring": "🛠️ **Kognitív & Bibliai újrahuzalozás:** Tudatosítsd a családi 'szabályt', és engedd meg magadnak, hogy másképp dönts, mint a felmenőid – ez nem hűtlenség a családodhoz, hanem felnőtt felelősségvállalás. *(Róma 12:2)*"
        },
        "🛡️ Bizalmatlanság / Elhagyatottság séma ('Senkiben sem bízhatsz / Mindenki elhagy vagy kihasznál')": {
            "origin": "Kiszámíthatatlan családi légkör, árulás, érzelmi elhanyagolás vagy spirituális visszaélés.",
            "neurobiology": "🧠 **Idegrendszeri lenyomat:** Krónikusan túlpörgő vészjelző rendszer (hipervigilancia). Az agy folyamatosan veszélyjeleket pásztáz mások arcán és hanghordozásában, és a semleges jelzéseket is támadásként értelmezi.",
            "self_fulfilling": "🔄 **Önbeteljesítő kör:** A megelőző elutasítás vagy hideg távolságtartás miatt a környezeted tényleg visszahúzódik, ami megerősíti az alapfeltevést: *'Látod, tényleg nem lehet senkiben megbízni!'*",
            "rewiring": "🛠️ **Kognitív & Bibliai újrahuzalozás:** Gyakorold a fokozatos, bizonyítékokon alapuló bizalmat (béreai józanság), és ne vetítsd rá a múltbeli bántalmazók arcát a jelenlegi kapcsolataidra. *(2Timóteus 1:7)*"
        },
        "🏆 Teljesítménykényszer / Önfeláldozás séma ('Csak akkor vagy szerethető, ha hasznos vagy')": {
            "origin": "Feltételekhez kötött szülői vagy gyülekezeti elismerés, ahol a pihenés bűntudattal járt.",
            "neurobiology": "🧠 **Idegrendszeri lenyomat:** Dopamin-függőség a külső visszajelzésektől. Amikor nem dolgozol vagy szolgálsz, az idegrendszered nem megnyugszik, hanem belső ürességet és szorongást él át.",
            "self_fulfilling": "🔄 **Önbeteljesítő kör:** Olyan embereket és közösségeket vonzol be, akik kihasználják a határtalanságodat, miközben belül kiégsz és megkeseredsz.",
            "rewiring": "🛠️ **Kognitív & Bibliai újrahuzalozás:** Gyakorold a bűntudat nélküli nemet mondást. Az értéked Isten gyermekeként adott, nem a teljesítményedből fakad. *(Lukács 10:41–42)*"
        }
    }
    tab_s1, tab_s2, tab_s3, tab_s4 = st.tabs([
        "📚 Séma & Introjekció Katalógus",
        "✍️ AI Mondat-Átkeretező",
        "🎭 B-Klaszter Dinamikák",
        "💬 Mélyelemző Chat (AI)"
    ])



    with tab_s1:
        selected_schema = st.selectbox("Válassz egy vizsgálandó generációs vagy gyerekkori sémát:", list(SCHEMA_CATALOG.keys()))
        sc = SCHEMA_CATALOG[selected_schema]

        st.info(f"**🌱 Eredet (Tekintélyek és környezet):** {sc['origin']}")
        col_s1, col_s2 = st.columns(2)
        with col_s1:
            st.warning(sc["neurobiology"])
        with col_s2:
            st.error(sc["self_fulfilling"])

        st.success(sc["rewiring"])

        st.divider()
        st.markdown("### 🎚️ Múlt & Identitás Egyensúly-Csúszka")
        st.write("Hogyan viszonyulsz a családi örökségedhez és a múltbeli sebekhez? Mozgasd a csúszkát:")

        c1, c2, c3 = st.columns([2, 1, 2])
        with c1:
            st.caption("⬅️ **-50:** Sors-fatalizmus ('Ez a végzetem, tehetetlen vagyok')")
        with c2:
            st.caption("🎯 **0:** Krisztusi Újjáteremtés")
        with c3:
            st.caption("**+50:** Múlt-tagadó gőg ('Rám semmi nem hat, önerőből megoldom') ➡️")

        id_val = st.slider("Aktuális hozzáállásod:", -50, 50, 0, step=5, key="schema_identity_slider")

        if id_val <= -20:
            st.error(f"📊 **Pozíció: {id_val} (Áldozati fatalizmus):** A múltbeli sérelmeket és sémákat megváltoztathatatlan sorsként éled meg. Ez átadja a kormányt a félelemnek és a tehetetlenségnek.")
        elif id_val >= 20:
            st.warning(f"📊 **Pozíció: +{id_val} (Múlt-tagadó önerejűség):** Elfojtod a valós sebeket és idegrendszeri mintákat. Amit nem ismersz fel és nem dolgozol fel, az a tudattalanból fog irányítani.")
        else:
            st.success(f"📊 **Pozíció: {id_val} (Krisztusi szintézis – 2Korinthus 5:17):** Őszintén szembenézel a hozott mintákkal és az idegrendszeri reakcióiddal, de tudod, hogy Krisztusban új teremtmény vagy, és képes vagy új utat építeni!")

    with tab_s2:
        st.write("Írj be egy **gyerekkorban hallott romboló mondatot**, egy **visszatérő belső hangot** vagy egy **családi hiedelmet**, és az AI megmutatja a mögötte lévő pszichológiai sémát, az idegrendszeri mechanizmust és a bibliai átkeretezést!")

        api_key = st.secrets.get("GEMINI_API_KEY", "")
        if not api_key:
            api_key = st.sidebar.text_input("🔑 Gemini API kulcs:", type="password", placeholder="AIzaSy...", key="schema_api_key")

        if not api_key:
            st.warning("⚠️ Add meg a `GEMINI_API_KEY` kulcsot a Streamlit Secrets-ben, vagy írd be a bal oldalsávon!")
        else:
            from google import genai
            client = genai.Client(api_key=api_key)

            childhood_sentence = st.text_area(
                "Írd le a mondatot vagy visszatérő családi mintát:",
                placeholder="pl. Apám mindig azt mondta: 'Nálunk a családban senki nem vitte sokra, ne is álmodozz nagy dolgokról!'"
            )

            if st.button("Séma feltárása & Átkeretezés 🧬✍️", type="primary") and childhood_sentence:
                with st.spinner("Neurobiológiai minta és kognitív-bibliai átkeretezés készítése..."):
                    models_to_try = [
                        "gemini-3.1-flash-lite",
                        "gemini-3.1-flash-lite-preview",
                        "gemini-3-flash",
                        "gemini-3-flash-preview",
                        "gemini-3.1-pro",
                        "gemini-3.1-pro-preview",
                        "gemini-3-pro-preview"
                    ]
                    prompt = f"""
                    Te egy keresztény szemléletű sématerápiás szakértő, neurobiológus és lelkigondozó vagy.
                    A felhasználó megadott egy tekintélyszemélytől hallott mondatot vagy egy családi/generációs mintát.

                    Vizsgált mondat / minta: {childhood_sentence}

                    Elemezd pontosan ebben a struktúrában:
                    ### 1. 🧩 Azonosított Séma és Introjekció
                    (Milyen pszichológiai séma vagy korlátozó hiedelem épült be ebből a mondatból?)
                    ### 2. 🧠 Neurobiológiai hatás és Önbeteljesítő mechanizmus
                    (Hogyan reagál erre az idegrendszer felnőttkorban, és hogyan hoz létre önbeteljesítő jóslatot?)
                    ### 3. 🔄 Kognitív & Bibliai Átkeretezés (Új 'programkód')
                    (Fogalmazz meg egy józan, felnőtt, realitáson alapuló ellenmondatot ÉS egy pontos bibliai igazságot, amellyel a felhasználó felülírhatja a régi programot!)
                    ### 4. 👣 1 konkrét gyakorlati lépés mára
                    (Egy apró, azonnal kivitelezhető viselkedésbeli lépés, amivel megtöri a régi mintát.)
                    """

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
                        st.caption(f"🤖 Felhasznált modell: `{used_m}`")
                        st.markdown(res_text)
                    else:
                        st.error(f"❌ Egyik modell sem válaszolt: {last_err}")
    with tab_s3:
        st.markdown("### 🎭 Személyiség-dinamikák (B-klaszter) és a Generációs Sémák kapcsolata")
        st.info("💡 **Fontos alapelv:** Ez az áttekintés nem klinikai diagnózisra vagy mások megbélyegzésére szolgál, hanem segít megérteni, hogyan alakulnak ki a mély gyermekkori túlélési páncélok, hogyan öröklődnek tovább a családban, és hogyan viszonyul mindehhez a bibliai felelősség és kegyelem *(Ezékiel 18:20; Efézus 4:22–24)*.")

        PERSONALITY_DYNAMICS = {
            "👑 Nárcisztikus dinamika (Grandiozitás és Szégyen-páncél)": {
                "generational_root": "🌱 **Generációs gyökér:** Feltételekhez kötött szülői szeretet, megszégyenítés vagy éppen bálványozás. A kimondatlan családi szabály: *'Csak akkor vagy szerethető, ha különleges, erős és hibátlan vagy; a sebezhetőség megalázó.'*",
                "neuro_defense": "🧠 **Idegrendszeri & Pszichés védekezés:** A mélyben húzódó elviselhetetlen szégyent egy grandiózus 'hamis én' takarja el. Az agy az empátiáért felelős területek (pl. elülső insula) csökkent aktivitásával és azonnali hárítással (projekció, gaslighting) védi magát a kritikától.",
                "generational_transfer": "🔄 **Hogyan adódik tovább?** A nárcisztikus szülő a gyermekeit saját maga kiterjesztéseként kezeli. A gyermekből vagy ugyanilyen páncélt viselő nárcisztikus felnőtt lesz, vagy önfeladó, szorongó kódependens / borderline.",
                "biblical_perspective": "✝️ **Bibliai tükör & Kiút:** A kevélység páncélja elszigetel a kegyelemtől *(Jakab 4:6)*. A gyógyulás első lépése a 'hamis én' halála és annak elfogadása, hogy Krisztusban nem kell tökéletesnek látszanunk ahhoz, hogy szeretve legyünk. *(Hozzátartozóknak: határozott határhúzás, nem szabad asszisztálni a manipulációhoz!)*"
            },
            "🌊 Borderline / Érzelmileg labilis dinamika (Elhagyatottság-pánik)": {
                "generational_root": "🌱 **Generációs gyökér:** Érzelmileg érvénytelenítő, kiszámíthatatlan vagy bántalmazó családi közeg. A kimondatlan üzenet: *'A szeretet bizonytalan; bármikor elhagyhatnak, az érzéseid pedig túl sokak vagy rosszak.'*",
                "neuro_defense": "🧠 **Idegrendszeri & Pszichés védekezés:** Túlpörgő amygdala (félelemközpont) és gyengébb prefrontális fék. Az idegrendszer az apró távolságtartást is életveszélyes elhagyásként éli meg, ami szélsőséges érzelmi viharokhoz és 'fekete-fehér' látásmódhoz (idealizálás vs. leértékelés) vezet.",
                "generational_transfer": "🔄 **Hogyan adódik tovább?** A szülő érzelmi hullámvasútja miatt a gyermek koraérett 'gondozóvá' válik (parentifikáció), és megtanulja, hogy a kapcsolatok instabilak és fájdalmasak.",
                "biblical_perspective": "✝️ **Bibliai tükör & Kiút:** A változás alapja az érzelemszabályozás tanulása (idegrendszeri megnyugtatás) és az identitás lehorgonyzása Isten változhatatlan hűségében, amely nem függ a pillanatnyi érzelmi viharoktól *(Zsidók 13:5; Zsoltárok 46:2–3)*."
            },
            "🎭 Hisztrionikus dinamika (Figyelem- és Megerősítés-kényszer)": {
                "generational_root": "🌱 **Generációs gyökér:** Olyan család, ahol a gyermek csak akkor kapott figyelmet, ha látványosan viselkedett, produkálta magát, vagy ha krízis/dráma történt. Üzenet: *'Ha csendben vagy és önmagad vagy, láthatatlan és jelentéktelen maradsz.'*",
                "neuro_defense": "🧠 **Idegrendszeri & Pszichés védekezés:** Folyamatos külső dopamin-keresés a környezet reakcióiból (teátrális érzelmek, drámázás, csábítás vagy állandó középpontba kerülés), mert a belső önértékelés üres.",
                "generational_transfer": "🔄 **Hogyan adódik tovább?** A felszínes, érzelmileg túlfűtött kommunikáció miatt a következő generáció sem tanulja meg az őszinte, mély és csendes intimitást.",
                "biblical_perspective": "✝️ **Bibliai tükör & Kiút:** Isten nem a külső látványt, hanem a szív rejtett emberét nézi *(1Péter 3:3–4; Máté 6:6)*. A szabadság ott kezdődik, amikor a felhasználó megtapasztalja, hogy a 'színfalak mögött', szereplés nélkül is teljes mértékben értékes."
            },
            "🧊 Antiszociális / Pszichopátiás dinamika (Érzelemmentes Kontroll)": {
                "generational_root": "🌱 **Generációs gyökér:** Súlyos érzelmi elhanyagolás, kegyetlenség vagy olyan közeg, ahol a gyengeség azonnal büntetéssel járt (kiegészülve genetikai/temperamentumbeli hajlammal). Üzenet: *'A világ ragadozók és áldozatok harca; ne érezz semmit, használj ki másokat, mielőtt ők használnak ki téged!'*",
                "neuro_defense": "🧠 **Idegrendszeri & Pszichés védekezés:** Az érzelmi empátiáért és a félelem-kondicionálásért felelős agyi hálózatok (amygdala, ventromediális prefrontális kéreg) alulműködése. A lelkiismeret elnémul, mások csupán eszközök a cél eléréséhez.",
                "generational_transfer": "🔄 **Hogyan adódik tovább?** A hideg, manipuláló vagy erőszakos közeg mély traumákat és bizalmatlanságot hagy a gyermekekben, gyakran újratermelve az áldozat–elkövető dinamikát.",
                "biblical_perspective": "✝️ **Bibliai tükör & Kiút:** A Biblia a 'megkeményedett, megbélyegzett lelkiismeret' állapotaként írja le *(1Timóteus 4:2; Efézus 4:19)*. Emberi erővel ez a legnehezebben áttörhető fal – csak Isten szuverén beavatkozása adhat új, érző szívet *(Ezékiel 36:26)*. Hozzátartozóként a legfontosabb a **zéró tolerancia és a biztonságos távolság**!"
            }
        }

        selected_pd = st.selectbox("Válassz egy személyiség-dinamikát a generációs elemzéshez:", list(PERSONALITY_DYNAMICS.keys()))
        pd_data = PERSONALITY_DYNAMICS[selected_pd]

        st.warning(pd_data["generational_root"])

        col_pd1, col_pd2 = st.columns(2)
        with col_pd1:
            st.info(pd_data["neuro_defense"])
        with col_pd2:
            st.error(pd_data["generational_transfer"])

        st.success(pd_data["biblical_perspective"])
    with tab_s4:
        st.markdown("### 💬 Generációs Sémák, Kapcsolati Dinamikák & Lelkigondozói Chat")
        st.caption("Beszélgess az AI-val egy családi mintáról, gyerekkori mondatról, vagy egy nehéz kapcsolati helyzetről (pl. nárcisztikus, borderline vagy manipulatív dinamika kezelése, határhúzás, bibliai perspektíva).")

        api_key = st.secrets.get("GEMINI_API_KEY", "")
        if not api_key:
            api_key = st.sidebar.text_input("🔑 Gemini API kulcs:", type="password", placeholder="AIzaSy...", key="chat_schema_api_key")

        if not api_key:
            st.warning("⚠️ Add meg a `GEMINI_API_KEY` kulcsot a Streamlit Secrets-ben, vagy írd be a bal oldalsávon!")
        else:
            from google import genai
            client = genai.Client(api_key=api_key)

            # Beszélgetési előzmények inicializálása
            if "schema_chat_history" not in st.session_state:
                st.session_state.schema_chat_history = [
                    {
                        "role": "assistant",
                        "content": "Szia! Itt nyugodtan kérdezhetsz bármilyen családi sémáról, gyerekkorban hallott mondatról, vagy akár egy nehéz (pl. nárcisztikus, borderline, manipulatív) kapcsolati helyzetről. Miről beszélgessünk?"
                    }
                ]

            # Felső vezérlősáv: Kontextus jelzése + Beszélgetés törlése gomb
            col_c1, col_c2 = st.columns([4, 1])
            with col_c1:
                active_schema = st.session_state.get("selected_schema_key", "")
                active_pd = st.session_state.get("selected_pd_key", "")
                st.caption("🧠 *Az asszisztens figyelembe veszi a sématerápia, a neurobiológia és a Szentírás alapelveit is.*")
            with col_c2:
                if st.button("🗑️ Új chat", use_container_width=True):
                    st.session_state.schema_chat_history = [
                        {
                            "role": "assistant",
                            "content": "Tiszta lappal indulunk! Milyen helyzetet, sémát vagy kérdést szeretnél átbeszélni?"
                        }
                    ]
                    st.rerun()

            # Görgethető chat-ablak
            chat_container = st.container(height=420, border=True)
            with chat_container:
                for msg in st.session_state.schema_chat_history:
                    with st.chat_message(msg["role"]):
                        st.markdown(msg["content"])

            # Üzenet beküldése (form-ot használunk, hogy szépen a fülön belül maradjon)
            with st.form("schema_chat_form", clear_on_submit=True):
                col_in1, col_in2 = st.columns([5, 1])
                with col_in1:
                    user_msg = st.text_input(
                        "Üzenet:",
                        placeholder="Írd ide a kérdésed vagy a helyzetet...",
                        label_visibility="collapsed"
                    )
                with col_in2:
                    send_btn = st.form_submit_button("Küldés ➤", type="primary", use_container_width=True)

            if send_btn and user_msg.strip():
                # Felhasználó üzenetének mentése
                st.session_state.schema_chat_history.append({"role": "user", "content": user_msg.strip()})

                # Beszélgetési előzmények összeállítása a promptba
                history_text = "\n".join(
                    [f"{'Felhasználó' if m['role'] == 'user' else 'Szakértő'}: {m['content']}" for m in st.session_state.schema_chat_history[-30:]]
                )

                system_prompt = f"""
                Te egy empatikus, bölcs keresztény lelkigondozó, sématerápiás szemléletű szakértő és neurobiológiai tanácsadó vagy.
                A felhasználóval a generációs sémák, a tekintélyszemélyek szavai, valamint a személyiség-dinamikák (nárcisztikus, borderline, hisztrionikus, antiszociális működés) és a bibliai szabadság témájában beszélgetsz.

                IRÁNYELVEK:
                1. Legyél közvetlen, meleg, támogató, de józan és tárgyilagos.
                2. Ne diagnosztizálj senkit klinikai értelemben ('ő biztosan nárcisztikus'), hanem elemezd a **viselkedésmintákat és dinamikákat**.
                3. Mindig védd a felhasználó méltóságát és bátorítsd az egészséges, bibliai határhúzásra (a keresztény megbocsátás nem egyenlő a bántalmazás eltűrésével!).
                4. Válaszaid legyenek jól tagoltak, lényegretörőek (ne kisregény hosszúságúak, hiszen ez egy párbeszéd), és a végén tegyél fel 1 segítő, továbblendítő kérdést.

                Eddigi beszélgetés:
                {history_text}

                Válaszolj a Felhasználó utolsó üzenetére!
                """

                models_to_try = [
                    "gemini-3.1-flash-lite",
                    "gemini-3.1-flash-lite-preview",
                    "gemini-3-flash",
                    "gemini-3-flash-preview",
                    "gemini-3.1-pro",
                    "gemini-3.1-pro-preview",
                    "gemini-3-pro-preview"
                ]

                with st.spinner("Gondolkodom..."):
                    res_text, last_err = None, None
                    for m_name in models_to_try:
                        try:
                            resp = client.models.generate_content(model=m_name, contents=system_prompt)
                            res_text = resp.text
                            break
                        except Exception as e:
                            last_err = e
                            continue

                    if res_text:
                        st.session_state.schema_chat_history.append({"role": "assistant", "content": res_text})
                        st.rerun()
                    else:
                        st.error(f"❌ Egyik modell sem válaszolt: {last_err}")

