# Metod, söklogg och täckningsluckor

## Omfång och avsikt
Sökningen fokuserar på **Mapping Tonal Harmony**, med Chemilliers artikel som metodisk jämförelsepunkt. Avläsning: 2026-12-03. Datumfilter i OpenAlex: `from_publication_date:2016-12-03,to_publication_date:2026-12-03`. Utgångsartikeln från 2004 används som ankare och räknas inte in i tidsfönstrets statistik. Det är Marc Chemilliers artikel, som forskaren har läst, inte författat.

## Från artikel till frågor
- Artikelns fråga: inkrementell generering under realtidskrav → `jazz harmony grammar`, citerande verk och improvisationssystem.
- Artikelns system: Steedmans substitutionsregler, dominantsjuackord, kadenssekvenser → hierarkisk funktionsharmonik, substitution och grammatikinlärning.
- Användarens fokus: Mapping Tonal Harmony → exakt produktnamn, direkt pedagogisk litteratur och tillverkarens egen beskrivning.
- Metodiska grannar: visualisering, undervisning och återanvändbara harmoniska mönster. Att vara granne är inte belägg för en teknisk koppling till appen.

## Genomförda OpenAlex-frågor
Alla anrop gick genom OpenAlex-verktyget, inte genom egen API-hämtning. `search` är en relevanssökning i indexet, inte en strikt boolesk ämnesdefinition.

| Fråga/filter utöver datumfönstret | Returnerat totalantal | Begärd sida | Användning |
|---|---:|---:|---|
| `works/doi:10.1007/s00500-004-0386-3` | 1 | ankare | W2075293816; 50 citeringar totalt, ej medräknade |
| `search="Mapping Tonal Harmony"` | 13 | 50 | Alla träffars metadata synliga; två direkt om programmet, övriga framför allt kursplaner, omnämnanden och bredare pedagogik |
| `search=jazz harmony grammar` | 2 119 | 40 | Närliggande forskning; verktygssvaret trunkerades, endast synliga poster användes |
| `filter=cites:W2075293816` | 19 | 50 | Direkt citeringsspår; svaret trunkerades i slutet, synliga relevanta verk valdes |
| `search="jazz" "grammar"` | 6 528 | 25 | Kontroll av bredare sökning; mycket brus, ingen separat skattning av fältets storlek |
| `search="tonal harmony" "visualization"` | 341 | 12 | Pedagogiska och kunskapsgrafbaserade grannar; även ovidkommande träffar |
| `search=jazz harmonic grammar`, `type:preprint`, 2025-01-01–2026-12-03, `sort=publication_date:desc` | 48 | 6 | Nyhetskontroll; de sex nyaste var inte nära nog för huvudurvalet |

Två avslutande kompletteringar (`The Jazz Harmony Treebank`, respektive en relevanssorterad preprintsökning) misslyckades genom API-begränsning. De tillför inga räknade data. Treebank omnämns därför som metodresurs via de lästa arbetena, men har ingen egen rad och inga egna citeringar i urvalet. Ingen Crossref-sökning genomfördes. Totala träffantal överlappar och får inte summeras.

## Urval och kontroller
19 verk valdes manuellt med direkt relevans för appen eller minst ett av spåren funktionsharmonik, hierarkisk jazzgrammatik, grammatikinlärning, substitution, interaktiv improvisation och harmonipedagogik. Breda översikter, hela proceedingsvolymer, dubbla tidskriftsnummer och kursplaner uteslöts från räkningsurvalet. En kandidatuppsats om rekursiva strukturella modus samt ett 2026-supplement om reharmoniseringsregler noterades men togs inte med: ingen tillräcklig innehålls-/versionskontroll gjordes inom snabbkartläggningen.

Fulltexten i användarens uppladdade sexsidiga Chemillier-PDF lästes, liksom HTML-fulltexten till 2026-preprinten. För övriga arbeten användes huvudsakligen OpenAlex-metadata och abstract; recensionernas förlagssidor verifierades. Produktfunktioner kommer från en kommersiell källa och ska inte läsas som oberoende validering. UK Jazz News-intervjun är märkt som marknadsföringsmaterial och används för utvecklarnas egen beskrivning, inte som effektstudie.

### Viktiga primärkällor och kontrollänkar
- Produkt: https://mdecks.com/mapharmony.phtml
- Ramos om mDecks, Berklee-alumner och funktionsbaserad inmatning (2019): https://ukjazznews.com/interview-ariel-j-ramos-the-jazz-standards-progressions-book-and-mdecks-com/
- Pinta Escribano, förlagssida och affiliering: https://turia.uv.es/index.php/LEEME/article/view/9879
- Peris Aviñó, förlagssida och affilieringar: https://turia.uv.es/index.php/LEEME/article/view/27495
- Ren m.fl., fulltext med EPFL/MIT-affilieringar och försök på tre stycken: https://arxiv.org/html/2605.04622v1
- IRCAM/Inria, grupp och 2017-papper: https://inria.hal.science/hal-01528559/document
- Chemillier/CAMS–EHESS, aktuell verksamhetsbeskrivning: https://ehess.modelisationsavoirs.fr/marc/bioenglish.html
- Harasim, O’Donnell, Rohrmeier, EPFL/McGill-affilieringar: https://archives.ismir.net/ismir2019/paper/000039.pdf
- Cartuyvels m.fl.: https://transactions.ismir.net/articles/10.5334/tismir.217
- Milano/Brescia-affilieringar, 2021: https://air.unimi.it/bitstream/2434/832010/3/CSEDU2021.pdf
- Harmory och KCL/Bologna: https://cris.unibo.it/retrieve/a059ae0e-34c1-4564-9265-06ec8d003e30/3543507.3587428.pdf

## Beräkningar och nätverk
**Grupprangordning:** fallande antal utvalda verk; vid lika antal fallande summa `cited_by_count`. Detta är en urvalsrangordning, inte total produktion eller en kvalitetsranking. Metodisk närhet till MTH bedöms separat i översikten. En produktaktör (mDecks), en ensam recensent och ett universitetsnätverk är inte direkt jämförbara; mDecks ges därför ingen vetenskaplig produktionsrang.

**Författare:** full räkning; varje författare får ett verk och alla verkets citeringar. Summor över författare dubbelräknar följaktligen gemensamma verk. Namnnormalisering gjordes manuellt, bland annat Peris → Peris Aviñó och Rodà/Rodá. Ingen komplett författardisambiguering utfördes.

**Institutioner:** endast de institutionskopplingar som dokumenterats för respektive inkluderat verk räknas i `institutioner`. Ingen institutionsinformation antogs enbart från arkivets värduniversitet. Tabellen är avsiktligt ofullständig: en tom cell betyder saknad kontroll, inte avsaknad av affiliering. För EPFL-nätverkets kompletterande verk har miljötillhörighet använts där varje enskild författares samtida affiliering inte kunde kontrolleras; dessa institutionstal är därför indikativa miljötal, inte en författarfraktionerad bibliometrisk ranking. IRCAM, EHESS och Inria hålls åtskilda i institutionslistan. KCL-kopplingen för Harmory ska inte tolkas som identisk med tidigare algoritmforskning från samma universitet.

**Samförfattarnät:** en odirigerad kant för varje par som delar minst ett urvalsverk; vikt = antal gemensamma urvalsverk. Fyra ämnesnära delnät visas i bilden. Samtliga kanter, även dem som inte visas, finns i `network_edges.csv`. Nodstorlek = antal urvalsverk för författaren. Layouten är manuellt grupperad för läsbarhet och ger ingen avståndsmetrik. Gruppen IRCAM–EHESS–Inria rymmer en verklig kedja av samförfattarskap; grupprubriken innebär inte att alla institutioner deltog i varje arbete.

**Temanät:** sju kontrollerade svenska temakoder satta manuellt utifrån titel, abstract och där tillgängligt fulltext. Kant = samförekomst i samma verk, vikt = antal sådana verk. Detta är inte en automatisk klustring av OpenAlex-nyckelord eller en statistiskt validerad communityanalys. Koderna gör den lilla, heterogena litteraturen jämförbar men innebär en analytikerbedömning.

**Trend:** publiceringsår i det kuraterade urvalet. 2016 och 2026 är ofullständiga kalenderår. Avsaknad av valt verk ett år betyder inte att inget publicerades. Citeringarna är kumulativa avläsningar vid söktillfället, inte citeringar mottagna enbart under tioårsperioden. Äldre verk gynnas; avhandlingar och preprints är med och har inte typnormaliserats.

## Täckningsluckor
- Exakt produktsökning kan missa förkortningarna MTH/MTH Pro, stavningsvarianter och icke-indexerat material. Två direkta recensioner betyder inte två publikationer i hela världen.
- Ingen systematisk genomgång av alla 2 119 breda träffar, ingen uttömmande arXiv-/Crossref-/ISMIR-/SMC-sökning och ingen oberoende citeringsdatabas.
- De två direkta recensionerna är beskrivande. Ingen kontrollerad effektstudie eller teknisk publikation som belägger en MTH–Steedman-implementation identifierades i de granskade träffarna. Detta är inte ett bevis för att sådana saknas.
- Kommersiell programkod, faktiska interna regler, aktuella exportformat och API kontrollerades inte. Historiska funktionsbeskrivningar från 2019 får inte automatiskt tillskrivas 2026-versionens analysmotor.
- Institutionshistorik och personidentifiering är partiellt kontrollerade. Gruppnamn är denna kartläggnings etiketter, inte alltid officiella labbnamn.
- Nyaste ämnesnära verifierade preprint är från 2026-05-06. Nyare breda träffar fanns men svarade inte direkt på frågan; databasbegränsningen gör nyhetskontrollen ofullständig.

## Filer
`landscape.html` är huvudöversikten med klickbara representativa verk och figurer. `landscape_memo.md` är den komprimerade lägesbilden. `papers.csv` innehåller 19 källposter; `groups.csv` grupprankningen; `rankings.csv` författar- och institutionslistor; `network_edges.csv` nätens fullständiga kantlistor; `trends.csv` diagramunderlaget. `network.png` och `trends.png` är fristående figurer.
