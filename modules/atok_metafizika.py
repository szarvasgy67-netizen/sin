import streamlit as st

def render():
    st.subheader("⛓️ Átok, Áldás & Szellemi Törvényszerűségek (Metafizikai Iránytű)")
    st.markdown("*Tisztázd a bibliai alapelveket: mi a különbség a természeti ok-okozati törvény, a tekintélyek romboló szavai és a Krisztusban megnyert szabadság között? (Galata 3:13; 6:7; Példabeszédek 18:21)*")

    METAPHYSICAL_SCENARIOS = {
        "🗣️ Tekintélyszemély által kimondott negatív ítélet ('Belőled sosem lesz semmi')": {
            "situation": "Szülő, tanár, vezető vagy lelkipásztor kimondott rád egy megbélyegző, jövőt korlátozó mondatot vagy manipulatív 'próféciát'.",
            "biblical_law": "📜 **Bibliai törvényszerűség (Példabeszédek 18:21; Jakab 3:5–10):** A nyelv hatalmas erő, különösen a tekintélyszemélyek szájából. Az ilyen szavak nem 'mágikus varázsigék', hanem szellemi-lelki mérgek, amelyek belső egyetértés révén (ha elhiszed őket) önbeteljesítő erővé válnak.",
            "superstition_trap": "😨 **Babonás félelem csapdája:** Ha úgy gondolsz rá, mint egy elháríthatatlan sötét varázslatra, amely felett Istennek sincs hatalma, azzal éppen a félelem által adsz neki teret *(2Timóteus 1:7)*.",
            "freedom_key": "✝️ **Krisztusi szabadság (Ézsaiás 54:17; Kolossé 2:14):** Egyetlen emberi tekintély szava sem írhatja felül Isten kijelentését rólad. Amit Krisztus vére eltörölt, azon semmilyen emberi ítéletnek nincs jogalapja. Mondd ki hangosan: *'Ezt az ítéletet nem fogadom el, nem értek egyet vele, és Krisztus nevében visszautasítom!'*"
        },
        "🔄 Visszatérő családi kudarcok és 'generációs átok' érzése": {
            "situation": "A családban generációk óta ismétlődik ugyanaz a törés (pl. válások, függőségek, anyagi csődök, korai betegségek), és úgy érzed, te sem menekülhetsz előle.",
            "biblical_law": "📜 **Bibliai törvényszerűség (2Mózes 20:5 vs. Ezékiel 18:20):** Az Ószövetség leírja, hogy a bűn következményei átszállnak a következő nemzedékekre (tanult minták + szellemi örökség), de Ezékiel világossá teszi: mindenki a saját döntéseiért felel, és megszakíthatja a láncot!",
            "superstition_trap": "😨 **Fatalista áldozatszerep:** 'Nálunk mindenki így járt, ez a sorsom' – ez a gondolkodás megbénítja az akaratot, és felmentést ad a tudatos változtatás alól.",
            "freedom_key": "✝️ **Krisztusi szabadság (Galata 3:13; 1Péter 1:18–19):** Krisztus megváltott minket az *'atyáktól örökölt hiábavaló életmódból'*. Az újjászületéssel új szellemi vérvonalba kerültél. Nem vagy rabja a felmenőid döntéseinek!"
        },
        "⚖️ Saját rossz döntések következménye vs. Szellemi támadás": {
            "situation": "Sorozatos nehézségek, veszteségek vagy elakadások érnek, és nem tudod eldönteni, hogy 'átok ül-e rajtad', vagy egyszerűen a döntéseid aratását éled meg.",
            "biblical_law": "📜 **Bibliai törvényszerűség (Galata 6:7; Példabeszédek 26:2):** *'Ne tévelyegjetek: Istent nem lehet megcsúfolni. Mert amit vet az ember, azt aratja is.'* Az ok nélküli átok nem száll meg az emberen – gyakran a bölcsesség hiánya, a kevélység vagy a rendezetlen kapcsolatok okozzák a blokkot.",
            "superstition_trap": "😨 **Minden mögött démont keresni:** Ha a pénzügyi felelőtlenséget vagy a makacsságot 'átoknak' nevezzük, azzal elkerüljük a józan önvizsgálatot és a tanulást.",
            "freedom_key": "✝️ **Krisztusi szabadság (1János 1:9; Példabeszédek 3:5–6):** Ha van rendezetlen bűn vagy bölcstelen szokás, valld meg és változtass rajta. Ha tiszta a lelkiismereted, akkor a nehézség nem átok, hanem hitpróba vagy szellemi ellenszél, amiben Isten megtart *(Róma 8:28)*."
        },
        "⛪ Spirituális manipuláció és félelemkeltés a közösségben": {
            "situation": "Egy lelki vezető azzal fenyeget, hogy ha elhagyod a közösséget, nem engedelmeskedsz kritikátlanul, vagy nem adakozol eleget, 'elveszíted Isten védelmét és átok alá kerülsz'.",
            "biblical_law": "📜 **Bibliai törvényszerűség (1Péter 5:2–3; Galata 5:1):** A bibliai vezetés soha nem félelemmel, zsarolással vagy átok-fenyegetéssel irányít. Ahol a félelem az eszköz, ott nem Krisztus Szelleme működik, hanem vallásos kontroll.",
            "superstition_trap": "😨 **Hamis engedelmesség:** Félelemből alárendelni magad egy manipulatív rendszernek azért, hogy 'nehogy baj érjen'.",
            "freedom_key": "✝️ **Krisztusi szabadság (Róma 8:1; 4Mózes 23:23):** *'Nincs semmiféle kárhoztató ítélet azok ellen, akik Krisztus Jézusban vannak.'* Senki nem tud megátkozni téged, akit Isten megáldott. Állj meg szilárdan a szabadságodban!"
        }
    }

    tab_m1, tab_m2 = st.tabs([
        "🧭 Átok, Következmény vagy Téves Tanítás? (Szűrő)",
        "🤖 AI Szellemi & Teológiai Mérleg"
    ])

    with tab_m1:
        selected_m = st.selectbox("Válassz egy vizsgálandó helyzetet:", list(METAPHYSICAL_SCENARIOS.keys()))
        m_data = METAPHYSICAL_SCENARIOS[selected_m]

        st.info(f"**📌 A helyzet:** {m_data['situation']}")
        col_m1, col_m2 = st.columns(2)
        with col_m1:
            st.warning(m_data["biblical_law"])
        with col_m2:
            st.error(m_data["superstition_trap"])

        st.success(m_data["freedom_key"])

    with tab_m2:
        st.write("Írj le egy **rád kimondott mondatot, visszatérő élethelyzetet vagy szellemi félelmet**, és az AI megvizsgálja a Szentírás mérlegén, szétválasztva a babonás félelmet, a természetes következményt és a szellemi valóságot!")

        api_key = st.secrets.get("GEMINI_API_KEY", "")
        if not api_key:
            api_key = st.sidebar.text_input("🔑 Gemini API kulcs:", type="password", placeholder="AIzaSy...", key="meta_api_key")

        if not api_key:
            st.warning("⚠️ Add meg a `GEMINI_API_KEY` kulcsot a Streamlit Secrets-ben, vagy írd be a bal oldalsávon!")
        else:
            from google import genai
            client = genai.Client(api_key=api_key)

            user_meta_input = st.text_area(
                "Írd le a helyzetet, kimondott mondatot vagy visszatérő elakadást:",
                placeholder="pl. Gyerekkoromban azt mondták rám, hogy sosem leszek képes megtartani egy kapcsolatot, és tényleg mindig ugyanúgy ér véget..."
            )

            if st.button("Szellemi & Bibliai mérlegelés ⛓️✝️", type="primary") and user_meta_input:
                with st.spinner("Bibliai törvényszerűségek és szabadság-alapelvek elemzése..."):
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
                    Te egy józan, mélyen bibliahű keresztény teológus és lelkigondozó vagy.
                    A felhasználó az átok, az áldás, a tekintélyszemélyek szavai és a szellemi törvényszerűségek témájában kért tisztánlátást.

                    ALAPELVEK:
                    - Kerüld a babonás, misztikus félelemkeltést (Galata 3:13; 2Timóteus 1:7).
                    - Vedd komolyan a szavak súlyát (Példabeszédek 18:21) és az ok-okozati törvényt (Galata 6:7).
                    - Mindig a Krisztusban való szabadságra és a személyes felelősségre mutass rá.

                    Felhasználó helyzete: {user_meta_input}

                    Add meg a választ ebben a struktúrában:
                    ### 1. 🔍 Diagnózis: Ok-okozat, Pszichés kötés vagy Szellemi támadás?
                    (Tárgyilagosan válaszd szét, mi ebben a természetes következmény, mi a kimondott szavak hatása, és mi az ellenség megtévesztése.)
                    ### 2. 📜 Bibliai mérleg (Írás az írás ellen)
                    (Adj 2–3 pontos, kontextusában értelmezett bibliai igét, amelyek lerombolják a félelmet.)
                    ### 3. 🛡️ Megszakítás és Szabadság-deklaráció
                    (Adj egy konkrét, józan imádságot / kijelentést, amellyel a felhasználó visszautasítja a hamis ítéletet, és egy gyakorlati lépést a jelenben.)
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
