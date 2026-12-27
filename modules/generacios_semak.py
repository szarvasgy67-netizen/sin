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

    tab_s1, tab_s2 = st.tabs([
        "📚 Séma & Introjekció Katalógus + Identitás-Csúszka",
        "✍️ AI Mondat- & Séma-Átkeretező Műhely"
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
