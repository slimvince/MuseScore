# MTH som möjlig utökning av Chemilliers metod

## Samlad bedömning

**Ja: Mapping Tonal Harmony Pros dokumenterade reharmoniseringstekniker är en rimlig källa till utökade omskrivningsregler. Men en rikare grammatik är inte automatiskt en utökning som bevarar Chemilliers formella resultat eller möjliggör lika effektiv stegvis generering.** Mest lovande är en skiktad modell: behåll den studerade kadensgrammatiken som kärna och lägg till uttryckligen villkorade regler för exempelvis modalt lån, förminskade genomgångsackord och baslinjer.

Båda systemen används för att hitta alternativa ackordföljder. Skillnaden är inte ”analys kontra generering”. Chemillier studerar en avgränsad regeluppsättnings formella struktur; MTH erbjuder en bredare dokumenterad verktygslåda för reharmonisering. Få regler kan genom upprepad tillämpning ge mycket många resultat — just detta är ett beräkningsproblem i artikeln. [C, §3; M, ”Reharmonizer”; P, ”Reharmonization”]

## Underlag och avgränsning

Hela den uppladdade sexsidiga artikeln har lästs, inklusive bevis och slutsats. MTH har kontrollerats mot mDecks officiella produktsida och den webbaserade macOS-manual som nu är rubricerad för version 10, trots sin äldre URL. Dokumentationen belägger funktioner, men specificerar inte en fullständig substitutionsgrammatik. Ingen appkörning eller prestandamätning har gjorts. Steedmans originalgrammatik beskrivs här **såsom den återges av Chemillier**; originalartikeln har inte granskats separat. [C; M; P]

### Tre nivåer som inte får blandas ihop

1. **Steedman 1984:** sex huvudregler, framtagna för variationer av tolv­taktersblues. Enligt Chemillier omfattar de bland annat subdominantutbyte (regel 2), en särskild elaborering utanför dominantkadensen (5) och förminskade genomgångsackord (6). Steedman har även valfria regler för färgningar såsom sexter och nonor vid terminalisering. [C, §4.1]
2. **Chemilliers implementerade delmängd:** regler **1, 3 och 4 med varianter**. Här ingår dur-, mollseptim- och dominantseptimackord. Regel 1 delar tidsutrymmet; regel 3 bygger ut dominant-/ii–V-samband; regel 4 ger tritonusrelaterade substitutioner i specificerade tvåackordskontexter. Regel 3:s föregångare `w` får varken vara ett dominantseptimackord eller ha fått grundtonen ändrad av en tidigare substitution. Detta är alltså inte fritt ackordutbyte. [C, §§4.1–4.2]
3. **Den bevisade delmängden i §5:** endast dur- och dominantseptimackord, med de där angivna varianterna av 1, 3a och 4. **Mollseptimackord är uttryckligen uteslutna ur beviset, inte ur implementationen.** [C, §5]

## Källbelagd jämförelse

| Teknik eller egenskap | Chemillier / förhållande till Steedman | Vad som faktiskt dokumenteras för MTH | Betydelse för en utökning |
|---|---|---|---|
| Dominantkedjor och ii–V | Regel 3 utvecklar samband bakåt mot ett mål; mollseptimvarianter ingår i implementationen men inte i beviset. [C, §§4–5] | Reharmonizern omfattar sekundärdominanter och *extended dominants*. Kartan visar också relaterade ii–V-funktioner. [P; M, ”The Map”, ”Map Color Themes”] | Stor överlappning. Dessa rubriker belägger inte i sig ett nytt regelinnehåll jämfört med Chemillier. |
| Tritonussubstitution | Regel 4 har särskilda tvåackordsvarianter; den är inte ett generellt tillstånd att ersätta varje dominant. [C, §4.1] | Tritonussubstitution anges uttryckligen som reharmoniseringsteknik. [P] | Överlappning, men exakt skillnad i tillämpningsvillkor är okänd. |
| Förminskad harmonik | Chemillier utelämnar regel 6 därför att systemets voicingtabell saknar dessa ackord. Teknikfamiljen finns alltså redan hos Steedman. [C, §4.1] | *Diminished harmony* anges för Reharmonizern. [P] | Ett tydligt tillägg till implementationen, inte en nyhet i förhållande till hela Steedmangrammatiken. Exakt regelmotsvarighet är inte belagd. |
| Modalt lån | Ingen uttrycklig generell regel för modalt lån i den implementerade listan eller beviset. [C, §§4–5] | *Modal interchange* anges för Reharmonizern; manualen beskriver lån mellan parallell dur och moll och visar båda i kartan. [P; M, ”The Map”] | Lovande utvidgning av funktioner och ackordtyper, med tonarts- och modusvillkor. |
| Dominantvarianter och färgningar | Steedmans valfria terminala färgningar återges; det betyder inte att de ingår i Chemilliers formella sats. [C, §4.1] | *Dominant variations* anges; manualen visar val av ackord-/skalpar för samma funktion. [P; M, ”Inserting Non-default Chords”] | Kan delvis vara ett separat realisationsskikt snarare än en förändring av grundtonsgrammatiken. |
| Bas- och melodilinjeklichéer | Det studerade alfabetet kodar grundton och ackordtyp, inte en separat bas- eller melodilinje. [C, §§4–5] | Båda klichétyperna anges för Reharmonizern. Manualen visar dessutom manuell användning av omvändningar, pedal och slashackord. [P; M, ”Using Inversions”, ”Pedal Point and Slash Chords”] | Kräver ofta rikare representation och flerstegsregler; en annan sorts utvidgning än fler grundtonssubstitutioner. |
| Användarstyrd variation | Användaren kan ändra substitutionsdjup. Förberäkning av hela följder blir för stor; kadenssekvenser föreslås som alternativ. [C, §§3, 5–6] | Manualen beskriver val av teknik, andel tillämpningsställen (0/25/50/75/100 %), teknikordning och upprepad reharmonisering av föregående resultat. [M, ”Reharmonizer”] | Teknikspecifik styrning är ett användbart utvecklingsspår. Detta belägger däremot inte inkrementell realtidsgenerering i MTH. |

**Viktig begränsning:** manualen säger uttryckligen att Reharmonizern inte beaktar melodin. ”Melodic-line clichés” får därför inte tolkas som att verktyget kontrollerar substitutionerna mot en given låtmelodi. Manualens uppgifter om Analyzer beskriver en annan komponent och används inte här som belägg för Reharmonizerns interna algoritm. [M, ”Reharmonizer”]

## Tre konkreta kandidater till nya regler

**Alla följande följder och omskrivningar är egna rekonstruerade exempel, inte verifierade utdata från MTH.** MTH-källorna belägger teknikfamiljerna, inte dessa specifika förslag eller deras tillämpningsvillkor. Varje takt är 4/4; siffran inom parentes anger antal slag. Total tid bevaras.

### 1. Modalt lån: mollsubdominant före tonika

- Före: `| Fmaj7(4) | Cmaj7(4) |`
- Efter: `| Fmaj7(2) Fm6(2) | Cmaj7(4) |`

I C-dur: `IVmaj7 → IVmaj7–iv6`, med efterföljande `Imaj7` som villkor. Detta är en lokal, kontextvillkorad omskrivning inspirerad av dokumenterat modalt lån. [P; M, ”The Map”]

**Formell konsekvens:** här kan ett område utan dominantseptimackord utvecklas på annat sätt än genom regel 1. Det centrala steget i Chemilliers bevis — att endast regel 1 kan verka i det kvarvarande dominantfria prefixet — kan därför inte återanvändas oförändrat. Även en rent terminal efterbearbetning måste kontrolleras om den förändrar gränsackord eller framtida regelmatchningar.

### 2. Förminskat genomgångsackord mot ii

- Före: `| Cmaj7(4) | Dm7(4) | G7(4) |`
- Efter: `| Cmaj7(2) C#dim7(2) | Dm7(4) | G7(4) |`

En kandidatregel delar tonikans tidsutrymme och placerar ett kromatiskt genomgångsackord före ii. Förminskad harmonik är dokumenterad i MTH, medan just denna följd är vår konstruktion. Teknikfamiljen motsvarar ett område som Chemillier uttryckligen utelämnar men Steedman redan behandlar. [P; C, §4.1]

**Formell konsekvens:** utöka ackordalfabet och voicingresurser samt ange målackord, metriskt läge och regelordning. Eftersom exemplet även innehåller mollseptimackord ligger det redan av det skälet utanför §5:s sats. En utökad kadenskarakterisering kräver ett nytt argument; närliggande teori räcker inte som bevis.

### 3. Baslinje genom omvändningar

- Före: `| Cmaj7(4) | Am7(4) | Fmaj7(4) |`
- Efter: `| Cmaj7(2) Cmaj7/B(2) | Am7(2) Am7/G(2) | Fmaj7(4) |`

Basen blir C–B–A–G–F utan att varje basnot måste ges en ny ackordgrundton. Detta illustrerar dokumenterade baslinjeklichéer och MTH:s stöd för omvändningar/slashackord, men är inte ett dokumenterat automatiskt MTH-resultat. [P; M, ”Using Inversions”]

**Formell konsekvens:** skilj ackordgrundton från basnot. Regeln behöver se över flera ackord och bör kontrollera basregister och anslutningar. Som efterbearbetning kan den lämna den underliggande ackordföljden intakt; då kan en egenskap hos denna projektion eventuellt behållas, men det är inte ett bevis för hela den basförsedda modellen.

## Vad kan bevaras — och vad behöver bevisas?

### Omskrivningsregler: ja, med specificerade villkor

Teknikerna ovan kan beskrivas som lokala eller kontextvillkorade regler över ackord med attribut, exempelvis `(grundton, typ, funktion, lokalt tonalt centrum, basnot, duration, metriskt läge)`. Historikmarkering behövs också om Steedmans begränsning av tidigare grundtonsändringar ska upprätthållas. Detta är ett **modellförslag**, inte en beskrivning av MTH:s implementation.

### Kadenssekvenser och förberäkning: inte automatiskt

Chemilliers proposition 3 säger i den snäva modellen: om `d` är ett dominantseptimackord och `u` saknar sådana ackord, kan varje härledd följd ur `ud` faktoriseras som en del härledd med regel 1 ur ett prefix av `u`, följd av en **kadenssekvens härledd ur enbart `d`**. Det är kadenssuffixet — inte hela resultatet — som är oberoende av den ursprungliga, ersatta delen av `u`. [C, §5]

Detta motiverar förberäkning av kadenssekvenser för tolv dominantgrundtoner. Men satsen är en karakterisering av symbolföljder, inte en färdig komplexitets- eller latenstidsanalys. Ett praktiskt bibliotek måste dessutom begränsas av exempelvis duration och substitutionsdjup. Nya regler som beror på modus, baslinje eller prefixets innehåll kan kräva fler cacheparametrar, en generaliserad sats eller att egenskapen överges. Att en tabell kan förberäknas under valda gränser bevisar inte att den blir liten eller effektiv. [C, §§3–6]

### Harmonisk rytm, räckvidd och segmentgränser

- **Tid:** hos Chemillier halverar regel 1 ett ackords duration; reglerna 3 och 4 behåller motsvarande positioners längder. Total tid bevaras. Artikeln anger en fjärdedels takt som normal nedre gräns, inte som ett separat bevisat effektivitetsresultat. MTH-källorna ger ingen lika exakt generell tidssemantik för varje reharmoniseringsteknik. Exemplens tidsfördelningar ovan är därför egna designval. [C, §4.1; M]
- **Räckvidd:** ju fler ackord, basnoter och metriska villkor en regel beror på, desto mer måste en realtidsgenerator hålla öppet innan nästa val låses. Även tvåackordsregler kan ge längre beroenden genom upprepad tillämpning; kort vänsterled garanterar inte oberoende segment. [C, §3]
- **Redan öppet problem:** Chemillier påpekar uttryckligen att regel 4 kan tillämpas över en föreslagen segmentgräns, vid början av `dᵢuᵢ₊₁`. Oberoende bearbetning av segmenten missar då härledbara alternativ. Frågorna om när segment kan slås samman och verkligen behandlas oberoende lämnas olösta. Utökningen får inte presenteras som om detta redan vore löst. [C, §6]

En försiktig första konstruktion vore därför att använda kadensgrammatiken som kärna och tillämpa ett begränsat extra regelskikt **inom** ännu olåsta tidsfönster, med uttryckliga gränsvillkor. Att förbjuda gränsöverskridande regler förenklar genereringen men begränsar repertoaren; det ger inte samma språk som den obegränsade grammatiken. Alternativt behövs gränstillstånd eller sammanslagna segment, vars korrekthet och kostnad återstår att undersöka.

**Slutsats:** MTH ger ett källbelagt musikaliskt underlag för att utveckla Chemilliers regelrepertoar. Den starkaste försvarbara slutsatsen är en möjlig **rikare, kontextkänsligare modell för reharmonisering**, inte ett redan visat bevarande av kadenssatsen eller en bevisat effektiv realtidsutökning.

## Källor

**[C]** Marc Chemillier (2004), *Toward a formal study of jazz chord sequences generated by Steedman’s grammar*. DOI: [10.1007/s00500-004-0386-3](https://doi.org/10.1007/s00500-004-0386-3). Granskad källa: den uppladdade sexsidiga PDF-versionen, med sidor numrerade 1–6; avsnittshänvisningar ovan avser denna. Fil: `uploads/Toward a formal study of jazz chord sequences generated by Steedman_s grammar (3882653).pdf`.

**[M]** mDecks Music, [*Mapping Tonal Harmony Pro 10 User Manual MacOS Version*](https://mdecksmusic.com/2022/04/05/mapping-tonal-harmony-pro-9-user-manual-macos-version/). Särskilt ”The Map”, ”Reharmonizer”, ”Using Inversions” och ”Pedal Point and Slash Chords”. Sidan har äldre publiceringsdatum och versionsnummer i URL men är nu rubricerad för version 10. Läst 3 december 2026.

**[P]** mDecks, [*Mapping Tonal Harmony Pro* — officiell produktsida](https://mdecks.com/mapharmony.phtml), särskilt ”Reharmonization” och ”One Harmonic Workflow”. Läst 3 december 2026.
