Every verdict below is Codex's own draft; none is established. The verdicts are the owner's to rule.

## `gen_l0_l1_outgoing_population.py` — POINT

Evidence `gen_l0_l1_outgoing_population.py:431-435`

```python
    def with_hit_rows(rows, records, why):
        for record in records:
            rows.append({
                "position": len(rows) + 1,
                "path": record["path"],
```

**Reason.** `--check` rereads the current artifact inventory, specification document set, and named and searched text. It rederives both numbered orders, hit lines, and counts, then compares the rendered JSON with the saved artifact. Proper edits can change hit counts or membership and make the saved comparison fail to rederive. The L2 positional reason applies. The finished L0/L1 handoff records numbered documents 12 through 29 against paths (`cowork_away_returns.md:19983-20000`), and the searched members are assigned positions by hit count before publication.

**Strongest case for LIVE.** The named-member and heading stops, inventory cut, and continuing residue for the mining map all have present-tense uses. If a reader requires a fresh residue against the current tree, the same check would also detect stale input to that reader.

## `gen_l2_withheld_documents.py` — POINT

Evidence `gen_l2_withheld_documents.py:46-47`

```python
     133 OUT, 0 UNPLACED.  A different count means the verdict table has moved since the user
     ruled it, and this derivation must not run over a family he did not rule.
```

**Reason.** For each subject, `--check` reads the current boot-pack verdict table and decision backbone, including retired entries, and compares a newly rendered document-to-IN-ID map with saved JSON. A valid rehoming can change that map and fail the comparison. A changed IN count stops at the fixed 111 or 22. L2's positional reason does not apply because documents and entries are identified by path and ID. The artifact records the set produced for a particular confirmation. The L2 ruling explicitly confirms the saved `documents` field (`cowork_rulings_2026_09_21_l2_withheld_documents_sitting.md:54-62`).

**Strongest case for LIVE.** The four stops test coverage, home validity, reconciliation, and the ruled count on current inputs. If the current pack is required to maintain precisely that family and those homes, the derivation can guard it indefinitely, and a mismatch points to a violated obligation.

## `gen_l3_outgoing_population.py` — POINT

Evidence `gen_l3_outgoing_population.py:642-645`

```python
    for position, member in enumerate(members, 1):
        member["position"] = position
        member["item_3_hit_lines_inside"] = 0
        member["item_4_identities_inside"] = []
```

**Reason.** `--check` rereads the inventory, specification set, architecture, keyword-search files, the confirmed L3 withheld list, homes and their text, and the two earlier transfer sections. It rebuilds and compares the entire saved JSON. Correct edits can alter hits, boundaries, or byte counts and break that equality. The L2 positional reason applies directly. The L3 reading assigns named material to numbered positions and cites it by those positions (`cowork_comparison_l3_reading.md:145`), while ordering partly depends on current hit counts.

**Strongest case for LIVE.** It verifies that each current hit or withheld passage lands in exactly one member and tests named-document coverage. If an active comparison needs up-to-date population coverage, those stops and the freshness check would serve a live obligation.

## `gen_per_session_reading.py` — POINT

Evidence `gen_per_session_reading.py:967-972`

```python
    art = build()
    text = json.dumps(art, indent=1, ensure_ascii=False) + "\n"
    if "--check" in argv:
        rel = os.path.relpath(OUT, ROOT).replace("\\", "/")
        have = ssr.at_tree(rel) if os.path.exists(OUT) else ""
        if have != text:
```

**Reason.** `--check` rebuilds the reading-size measurement from current governing text, dispatches, reports and appendices, handoff files and their addition history, plus the ordinary reading, defense-share and settled-span inputs. It compares all rendered JSON with the saved measurement. An ordinary handoff addition or a successful pruning edit can make it fail simply because the measured text changed. The L2 positional reason does not apply. Records are keyed by file names, span names or text hashes. The time dependence comes from measuring the pruning iteration's reading load and rolling populations.

**Strongest case for LIVE.** The ordinary reading total must match its own artifact, the defense denominator must agree with the six-span total, and every appendix must have a report. Those are current consistency checks. If this JSON served as a maintained dashboard, its equality check could also test that dashboard's freshness.

## `gen_withheld_family_reading.py` — POINT

Evidence `gen_withheld_family_reading.py:507-510`

```python
    ruling = spec.get("ruling")
    if ruling:
        w(f"> **STATUS: RULED {ruling['date']} — the lists below are the RULED lists.** The ruling record is")
        w(f"> `{ruling['record']}`, three rulings, one per list.  Every verdict below is carried in")
```

**Reason.** Both registered `--subject` checks read the current boot-pack verdicts and criteria, the subject's candidate JSON, and the charter in `FRAMEWORK.md`. They compare the entire rendered Markdown with the saved ruled surface. A valid change to a candidate title, a verdict under a later ruling, or the charter can fail equality or stop on the old anchor. Both surfaces served particular rulings, as the L2 and L3 withheld-family sitting records attest. The L2 outgoing positional reason does not apply. Rows are identified by decision ID and grouped by named verdict.

**Strongest case for LIVE.** Before a sitting, exact rendering protects the user from a stale proposal, and the candidate coverage, verdict vocabulary, and unique charter anchor are genuine consistency checks. If the file's purpose were to present today's verdicts indefinitely, a synchronized change could keep it passing.
