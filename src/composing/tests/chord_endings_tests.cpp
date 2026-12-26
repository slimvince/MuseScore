/*
 * SPDX-License-Identifier: GPL-3.0-only
 * MuseScore-Studio-CLA-applies
 *
 * MuseScore Studio
 * Music Composition & Notation
 *
 * Copyright (C) 2026 MuseScore Limited
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License version 3 as
 * published by the Free Software Foundation.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program.  If not, see <https://www.gnu.org/licenses/>.
 */

// The endings of chord names (the "7#5" of "C7#5").
//
// 1. The catalogue data/chordanalyzer_catalog_jazz.musicxml has an example of every ending in MuseScore's chord list.
// 2. The writer (ChordSymbolFormatter::formatSymbol) writes the name the catalogues give each of their chords.
//
// Both checks come from chordanalyzer_musicxml_tests.cpp (fix plan run 14, piece M; loss check of 2026-12-25, section
// C3). There the old chord analyzer read each chord from its notes before the writer named it. Here the chords are read
// from data/chord_catalog_identities.tsv, so that the writer is tested without it: the root, the bass, their spellings,
// the quality and the added or altered tones of each catalogue chord, as the old analyzer gave them on 2026-12-26
// (commit 2c4a93dc01). It gave C5 no reading, so the C5 rows are written by hand. The expected name is the catalogue's
// own, and the test checks that the file holds it.

#include <gtest/gtest.h>

#include <QFile>
#include <QTextStream>
#include <QXmlStreamReader>

#include <map>
#include <set>
#include <string>
#include <utility>
#include <vector>

#include "composing/analysis/chord/chordanalyzer.h"
#include "composing/analysis/chord/chordsymbolformatter.h"
#include "engraving/dom/chordlist.h"

using namespace mu::composing::analysis;

namespace {
struct SplitChordSymbol {
    std::string root;
    std::string body;
    std::string bass;
    bool valid = false;
};

SplitChordSymbol splitChordSymbol(const std::string& symbol)
{
    SplitChordSymbol out;
    if (symbol.empty()) {
        return out;
    }

    const unsigned char first = static_cast<unsigned char>(symbol[0]);
    if (first < 'A' || first > 'G') {
        return out;
    }

    size_t pos = 1;
    while (pos < symbol.size() && (symbol[pos] == '#' || symbol[pos] == 'b')) {
        ++pos;
    }

    out.root = symbol.substr(0, pos);

    const std::string remainder = symbol.substr(pos);
    const size_t slash = remainder.find('/');
    if (slash == std::string::npos) {
        out.body = remainder;
    } else {
        out.body = remainder.substr(0, slash);
        out.bass = remainder.substr(slash + 1);
    }

    out.valid = true;
    return out;
}

bool equivalentParsedBodies(const std::string& lhsBody, const std::string& rhsBody)
{
    if (lhsBody == rhsBody) {
        return true;
    }

    static mu::engraving::ChordList chordList;
    mu::engraving::ParsedChord lhsParsed;
    mu::engraving::ParsedChord rhsParsed;

    const bool lhsOk = lhsParsed.parse(muse::String::fromUtf8(lhsBody.c_str()), &chordList, true, false)
                       && lhsParsed.parseable();
    const bool rhsOk = rhsParsed.parse(muse::String::fromUtf8(rhsBody.c_str()), &chordList, true, false)
                       && rhsParsed.parseable();

    return lhsOk && rhsOk && lhsParsed == rhsParsed;
}

bool equivalentSymbolSpelling(const std::string& lhs, const std::string& rhs)
{
    if (lhs == rhs) {
        return true;
    }

    const SplitChordSymbol lhsParts = splitChordSymbol(lhs);
    const SplitChordSymbol rhsParts = splitChordSymbol(rhs);
    if (!lhsParts.valid || !rhsParts.valid) {
        return false;
    }

    if (lhsParts.root != rhsParts.root || lhsParts.bass != rhsParts.bass) {
        return false;
    }

    return equivalentParsedBodies(lhsParts.body, rhsParts.body);
}

std::set<std::string> loadMusicXmlCatalogSuffixes(const QString& filePath)
{
    QFile file(filePath);
    if (!file.open(QIODevice::ReadOnly | QIODevice::Text)) {
        return {};
    }

    QXmlStreamReader xml(&file);
    std::set<std::string> suffixes;

    while (!xml.atEnd()) {
        xml.readNext();
        if (!xml.isStartElement() || xml.name() != "harmony") {
            continue;
        }

        QString symbolText;
        bool isVisibleChord = false;
        while (!(xml.isEndElement() && xml.name() == "harmony") && !xml.atEnd()) {
            xml.readNext();
            if (xml.isStartElement() && xml.name() == "kind") {
                symbolText = xml.attributes().value("text").toString().trimmed();
                const QString kindVal = xml.readElementText().trimmed();
                isVisibleChord = (kindVal == "none");
                break;
            }
        }

        if (!isVisibleChord) {
            continue;
        }

        if (symbolText.startsWith("C")) {
            symbolText = symbolText.mid(1);
        }
        if (!symbolText.isEmpty()) {
            suffixes.insert(symbolText.toStdString());
        }
    }

    return suffixes;
}

std::set<std::string> loadMuseScoreCatalogSuffixes(const QString& filePath)
{
    QFile file(filePath);
    if (!file.open(QIODevice::ReadOnly | QIODevice::Text)) {
        return {};
    }

    QXmlStreamReader xml(&file);
    std::set<std::string> suffixes;

    while (!xml.atEnd()) {
        xml.readNext();
        if (!xml.isStartElement() || xml.name() != "chord") {
            continue;
        }

        while (!(xml.isEndElement() && xml.name() == "chord") && !xml.atEnd()) {
            xml.readNext();
            if (xml.isStartElement() && xml.name() == "name") {
                const QString suffix = xml.readElementText().trimmed();
                if (!suffix.isEmpty()) {
                    suffixes.insert(suffix.toStdString());
                }
                break;
            }
        }
    }

    return suffixes;
}

QString dataFile(const char* name)
{
    return QString::fromUtf8(composing_tests_DATA_ROOT) + "/data/" + name;
}

// The name a catalogue gives the chord of each measure that has one and has notes, by measure number.
std::map<int, std::string> catalogueNames(const QString& filePath)
{
    QFile file(filePath);
    if (!file.open(QIODevice::ReadOnly | QIODevice::Text)) {
        return {};
    }
    std::map<int, std::string> names;
    QXmlStreamReader xml(&file);
    int measure = -1;
    std::string name;
    bool hasNote = false;
    bool named = false;   // inside a harmony that names the measure's chord
    while (!xml.atEnd()) {
        xml.readNext();
        if (xml.isStartElement()) {
            if (xml.name() == "measure") {
                measure = xml.attributes().value("number").toInt();
                name.clear();
                hasNote = false;
            } else if (xml.name() == "harmony") {
                const QString kind = xml.attributes().value("analysisKind").toString().trimmed();
                named = xml.attributes().hasAttribute("analysisKind") && kind != "other";   // "other": an ending only
            } else if (xml.name() == "kind" && named) {
                name = xml.attributes().value("text").toString().trimmed().toStdString();
            } else if (xml.name() == "pitch") {
                hasNote = true;
            }
        } else if (xml.isEndElement() && xml.name() == "measure" && hasNote && !name.empty()) {
            names[measure] = name;
        }
    }
    return names;
}

struct CatalogueChord {
    int measure = 0;
    int keyFifths = 0;
    ChordAnalysisResult chord;
    std::string name;
};

// The rows of chord_catalog_identities.tsv for one catalogue ("jazz" or "standard").
std::vector<CatalogueChord> catalogueChords(const QString& catalogue)
{
    static const std::map<QString, ChordQuality> kQualities {
        { "Major", ChordQuality::Major }, { "Minor", ChordQuality::Minor }, { "Diminished", ChordQuality::Diminished },
        { "Augmented", ChordQuality::Augmented }, { "HalfDiminished", ChordQuality::HalfDiminished },
        { "Suspended2", ChordQuality::Suspended2 }, { "Suspended4", ChordQuality::Suspended4 },
        { "Power", ChordQuality::Power }, { "Unknown", ChordQuality::Unknown },
    };
    static const std::map<QString, Extension> kExtensions {
        { "MinorSeventh", Extension::MinorSeventh }, { "MajorSeventh", Extension::MajorSeventh },
        { "DiminishedSeventh", Extension::DiminishedSeventh }, { "AddedSixth", Extension::AddedSixth },
        { "FlatNinth", Extension::FlatNinth }, { "NaturalNinth", Extension::NaturalNinth },
        { "SharpNinth", Extension::SharpNinth }, { "NaturalEleventh", Extension::NaturalEleventh },
        { "SharpEleventh", Extension::SharpEleventh }, { "FlatThirteenth", Extension::FlatThirteenth },
        { "NaturalThirteenth", Extension::NaturalThirteenth }, { "SharpThirteenth", Extension::SharpThirteenth },
        { "FlatFifth", Extension::FlatFifth }, { "SharpFifth", Extension::SharpFifth },
        { "OmitsThird", Extension::OmitsThird }, { "SixNine", Extension::SixNine },
    };
    std::vector<CatalogueChord> out;
    QFile file(dataFile("chord_catalog_identities.tsv"));
    if (!file.open(QIODevice::ReadOnly | QIODevice::Text)) {
        return out;
    }
    QTextStream in(&file);
    while (!in.atEnd()) {
        const QString line = in.readLine();
        if (line.startsWith('#')) {
            continue;
        }
        const QStringList cells = line.split('\t');
        if (cells.size() != 10) {
            ADD_FAILURE() << "not ten cells: " << line.toStdString();
            continue;
        }
        if (cells[0] != catalogue) {
            continue;
        }
        CatalogueChord c;
        c.measure = cells[1].toInt();
        c.keyFifths = cells[2].toInt();
        c.chord.identity.rootPc = cells[3].toInt();
        c.chord.identity.rootTpc = cells[4].toInt();
        c.chord.identity.bassPc = cells[5].toInt();
        c.chord.identity.bassTpc = cells[6].toInt();
        EXPECT_TRUE(kQualities.count(cells[7])) << line.toStdString();
        c.chord.identity.quality = kQualities.count(cells[7]) ? kQualities.at(cells[7]) : ChordQuality::Unknown;
        if (cells[8] != "-") {
            for (const QString& extension : cells[8].split('+')) {
                EXPECT_TRUE(kExtensions.count(extension)) << line.toStdString();
                if (kExtensions.count(extension)) {
                    setExtension(c.chord.identity.extensions, kExtensions.at(extension));
                }
            }
        }
        c.name = cells[9].toStdString();
        out.push_back(c);
    }
    return out;
}

void checkCatalogue(const char* catalogue, const char* catalogueFile, const std::set<int>& exceptions)
{
    const std::vector<CatalogueChord> chords = catalogueChords(catalogue);
    ASSERT_FALSE(chords.empty()) << catalogue;
    std::map<int, std::string> namesInFile;
    for (const CatalogueChord& c : chords) {
        namesInFile[c.measure] = c.name;
        if (!exceptions.count(c.measure)) {
            const std::string written = ChordSymbolFormatter::formatSymbol(c.chord, c.keyFifths);
            EXPECT_TRUE(equivalentSymbolSpelling(written, c.name))
                << catalogue << " measure " << c.measure << ": the catalogue has " << c.name << ", the writer writes " << written;
        }
    }
    EXPECT_EQ(namesInFile.size(), chords.size()) << catalogue << ": a measure twice";
    EXPECT_EQ(namesInFile, catalogueNames(dataFile(catalogueFile)))
        << catalogue << ": the chords of chord_catalog_identities.tsv are not the catalogue's";
}
} // namespace

TEST(Composing_ChordEndingsTests, CatalogueCoversMuseScoresEndings)
{
    const QString fixturePath = QString::fromUtf8(composing_tests_DATA_ROOT) + "/data/chordanalyzer_catalog_jazz.musicxml";
    const QString museScoreCatalogPath = QString::fromUtf8(composing_tests_DATA_ROOT)
                                         + "/../../engraving/data/chords/chords.xml";

    const std::set<std::string> fixtureSuffixes = loadMusicXmlCatalogSuffixes(fixturePath);
    const std::set<std::string> museScoreSuffixes = loadMuseScoreCatalogSuffixes(museScoreCatalogPath);

    // Rule 16: chords.xml is the legacy chord list; chords_std.xml is authoritative.
    // The "9sus" family exists only in chords.xml and triggers generateDescription() corruption
    // when used under chords_std.xml.  Our analyzer produces "sus(add9)" instead, which is
    // correctly parsed by the chords_std.xml token grammar.  Skip these deprecated suffixes.
    const std::set<std::string> deprecated = {
        "9sus", "9susb13", "9sus#11", "9sus#11b13",
        "9susb5", "9susb5b13", "9sus#5", "9sus#5#11",
    };

    ASSERT_FALSE(fixtureSuffixes.empty());
    ASSERT_FALSE(museScoreSuffixes.empty());

    std::vector<std::string> missing;
    for (const std::string& suffix : museScoreSuffixes) {
        if (deprecated.count(suffix)) {
            continue;
        }
        if (fixtureSuffixes.find(suffix) == fixtureSuffixes.end()) {
            missing.push_back(suffix);
        }
    }

    if (!missing.empty()) {
        std::string message = "Missing suffixes in MusicXML fixture:";
        for (const std::string& suffix : missing) {
            message += " ";
            message += suffix;
        }
        FAIL() << message;
    }
}

TEST(Composing_ChordEndingsTests, TheWriterWritesTheCataloguesNames)
{
    // Two names say more than the chord's notes do: C7alt (written C7b9b5) and CPhryg (written Cm11).
    checkCatalogue("jazz", "chordanalyzer_catalog_jazz.musicxml", { 164, 333 });
    checkCatalogue("standard", "chordanalyzer_catalog_standard.musicxml", {});
}
