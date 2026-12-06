# Research evidence export for Codex

This archive contains the evidence reviews for questions 1–8, supporting Markdown notes and audits, all PDF papers currently saved under co-scientist-outputs/ and uploads/, four Excel workbooks, and supporting charts/data/web report files. Originals were copied without content changes. No new literature search or paper download was performed for this export.

## Windows extraction

Download research-evidence-for-codex.zip. In PowerShell run (adjust the download path if needed):

    New-Item -ItemType Directory -Force 'C:\temp\codex' | Out-Null
    Expand-Archive -LiteralPath "$env:USERPROFILE\Downloads\research-evidence-for-codex.zip" -DestinationPath 'C:\temp\codex' -Force

Folder structure is preserved so relative links among the reports and saved sources continue to work. Begin with co-scientist-outputs/<topic>/question-N-evidence.md.

## Scope and provenance

- All 14 current Markdown documents are included, not just the eight consolidated evidence reviews.
- All 96 current PDF file copies are included (75 in the output folders and 21 in uploads/). Some are byte-identical copies of the same work; these are retained to preserve names and links. PDF count is not a unique-publication count.
- uploads/ may include user-supplied material as well as Academia downloads. Inclusion does not assert Co-scientist downloaded every file there or that the user authored any of them.
- The archive includes supporting workbooks, charts, exported tables, and the existing landscape HTML report. Transient scratch files, code repositories, analysis scripts, caches and profile files are excluded.
- Papers linked in reports but never saved are not silently represented as downloaded. No claim is made that missing, inaccessible, or expired temporary files have been recovered.
- FILE-MANIFEST.tsv records the original relative path, byte size, and SHA-256 hash of every included workspace file. Files inside this export are snapshots, not live links to the workspace.
- This export was created in the Linux workspace. It has NOT been written to your Windows C: drive; downloading and extracting it is required.
