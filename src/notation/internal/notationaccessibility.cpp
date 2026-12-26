/*
 * SPDX-License-Identifier: GPL-3.0-only
 * MuseScore-Studio-CLA-applies
 *
 * MuseScore Studio
 * Music Composition & Notation
 *
 * Copyright (C) 2021 MuseScore Limited and others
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
#include "notationaccessibility.h"
#include "notationcomposingbridge.h"

#include "translation.h"

#include "igetscore.h"
#include "notation.h"

#include "engraving/accessibility/accessibleroot.h"
#include "engraving/dom/note.h"
#include "engraving/dom/part.h"
#include "engraving/dom/segment.h"
#include "engraving/dom/staff.h"
#include "engraving/editing/undo.h"

using namespace muse::async;
using namespace mu::engraving;
using namespace mu::notation;
using namespace muse::accessibility;

NotationAccessibility::NotationAccessibility(const Notation* notation)
    : m_getScore(notation), m_interaction(notation->interaction())
{
    m_interaction->selectionChanged().onNotify(this, [this]() {
        updateAccessibilityInfo();
    });

    notation->notationChanged().onReceive(this, [this](const muse::RectF&) {
        updateAccessibilityInfo();
    });

    // Note input starts and ends, and text editing ends, without a signal above that is sure to follow; and some changes
    // send theirs while their command is still open.
    notation->undoStack()->stackChanged().onNotify(this, [this]() {
        updateAccessibilityInfo();
    });

    m_interaction->noteInput()->noteInputStarted().onReceive(this, [this](bool) {
        updateAccessibilityInfo();
    });

    m_interaction->noteInput()->noteInputEnded().onNotify(this, [this]() {
        updateAccessibilityInfo();
    });

    m_interaction->textEditingEnded().onReceive(this, [this](TextBase*) {
        updateAccessibilityInfo();
    });

    m_getScore->scoreInited().onNotify(this, [this]() {
        onScoreInited();
    });

    if (const auto filter = keyRepeatFilter()) {
        filter->repeatingEnded().onNotify(this, [this]() {
            updateAccessibilityInfo();
        });
    }

    // What harmonicAnnotation shows depends on these settings.
    if (const auto config = composingConfiguration()) {
        for (Notification changed : { config->showKeyModeInStatusBarChanged(), config->showChordSymbolsInStatusBarChanged(),
                                      config->showRomanNumeralsInStatusBarChanged(),
                                      config->showNashvilleNumbersInStatusBarChanged(),
                                      config->analyzeForChordSymbolsChanged(), config->analyzeForChordFunctionChanged(),
                                      config->analysisAlternativesChanged() }) {
            changed.onNotify(this, [this]() {
                m_harmonicNote = nullptr;
                updateAccessibilityInfo();
            });
        }
    }
}

void NotationAccessibility::onScoreInited()
{
    m_harmonicNote = nullptr;
    m_scoreChanges.disconnect(this);

    if (!score()) {
        return;
    }

    // Every finished edit, undo and redo is sent here before the notation's own signals (Score::endCmd, Score::undoRedo).
    m_scoreChanges = score()->changesChannel();
    m_scoreChanges.onReceive(this, [this](const ScoreChanges&) {
        m_harmonicNote = nullptr;
    });
}

const mu::engraving::Score* NotationAccessibility::score() const
{
    return m_getScore->score();
}

const mu::engraving::Selection* NotationAccessibility::selection() const
{
    return &score()->selection();
}

muse::ValCh<std::string> NotationAccessibility::accessibilityInfo() const
{
    return m_accessibilityInfo;
}

void NotationAccessibility::setMapToScreenFunc(const AccessibleMapToScreenFunc& func)
{
#ifndef ENGRAVING_NO_ACCESSIBILITY
    score()->rootItem()->accessible()->accessibleRoot()->setMapToScreenFunc(func);
    score()->dummy()->rootItem()->accessible()->accessibleRoot()->setMapToScreenFunc(func);
#else
    UNUSED(func)
#endif
}

void NotationAccessibility::setEnabled(bool enabled)
{
#ifndef ENGRAVING_NO_ACCESSIBILITY
    std::vector<AccessibleRoot*> roots {
        score()->rootItem()->accessible()->accessibleRoot(),
        score()->dummy()->rootItem()->accessible()->accessibleRoot()
    };

    EngravingItem* selectedElement = selection()->element();
    AccessibleItemPtr selectedElementAccItem = selectedElement ? selectedElement->accessible() : nullptr;

    for (AccessibleRoot* root : roots) {
        root->setEnabled(enabled);

        if (!enabled) {
            root->setFocusedElement(nullptr);
            continue;
        }

        if (!selectedElementAccItem) {
            continue;
        }

        if (selectedElementAccItem->accessibleRoot() == root) {
            root->setFocusedElement(selectedElementAccItem);
        }
    }
#else
    UNUSED(enabled)
#endif
}

void NotationAccessibility::updateAccessibilityInfo()
{
    if (!score()) {
        return;
    }

    if (selection()->element() != m_harmonicNote) {
        m_harmonicNote = nullptr;
    }

    QString newAccessibilityInfo;

    if (selection()->isSingle()) {
        newAccessibilityInfo = singleElementAccessibilityInfo();
    } else if (selection()->isRange()) {
        newAccessibilityInfo = rangeAccessibilityInfo();
    } else if (selection()->isList()) {
        newAccessibilityInfo = muse::qtrc("notation", "List selection");
    }

    // Simplify whitespace and remove newlines
    newAccessibilityInfo = newAccessibilityInfo.simplified();

    setAccessibilityInfo(newAccessibilityInfo);
}

void NotationAccessibility::setAccessibilityInfo(const QString& info)
{
    std::string infoStd = info.toStdString();

    if (m_accessibilityInfo.val == infoStd) {
        return;
    }

    m_accessibilityInfo.set(infoStd);
}

QString NotationAccessibility::rangeAccessibilityInfo() const
{
    const mu::engraving::Segment* endSegment = selection()->endSegment();

    if (!endSegment) {
        endSegment = score()->lastSegment();
    } else {
        endSegment = endSegment->prev1MM();
    }

    EngravingItem::BarBeat startBarbeat = selection()->startSegment()->barbeat();

    QString start = muse::qtrc("engraving", "Start measure: %1").arg(String::number(startBarbeat.bar));
    if (startBarbeat.displayedBar != startBarbeat.bar) {
        start += "; " + muse::qtrc("engraving", "Start displayed measure: %1").arg(startBarbeat.displayedBar);
    }
    start += "; " + muse::qtrc("engraving", "Start beat: %1").arg(startBarbeat.beat);

    EngravingItem::BarBeat endBarbeat = endSegment->barbeat();
    QString end = muse::qtrc("engraving", "End measure: %1").arg(String::number(endBarbeat.bar));
    if (endBarbeat.displayedBar != endBarbeat.bar) {
        end += "; " + muse::qtrc("engraving", "End displayed measure: %1").arg(endBarbeat.displayedBar);
    }
    end += "; " + muse::qtrc("engraving", "End beat: %1").arg(endBarbeat.beat);

    return muse::qtrc("notation", "Range selection; %1; %2")
           .arg(start)
           .arg(end);
}

// A change of the score that has begun and not ended: dragging (or any other open command), entering notes, editing
// text, moving a grip, holding down a key that repeats.
bool NotationAccessibility::isScoreChangeInProgress() const
{
    const UndoStack* undoStack = score()->undoStack();

    return m_interaction->isDragStarted()
           || (undoStack && undoStack->hasActiveCommand())
           || m_interaction->noteInput()->isNoteInputMode()
           || m_interaction->isTextEditingStarted()
           || m_interaction->isGripEditStarted()
           || (keyRepeatFilter() && keyRepeatFilter()->isRepeating());
}

// The harmonic part of a selected note's text. While the score is being changed nothing is analyzed and nothing is
// shown; when the change has ended, the note is read once, however many signals follow.
const std::string& NotationAccessibility::harmonicInfo(const Note* note)
{
    if (isScoreChangeInProgress()) {
        m_harmonicNote = nullptr;
        m_harmonicInfo.clear();
    } else if (note != m_harmonicNote) {
        m_harmonicInfo = harmonicAnnotation(note);
        m_harmonicNote = note;
    }

    return m_harmonicInfo;
}

QString NotationAccessibility::singleElementAccessibilityInfo()
{
    const EngravingItem* element = selection()->element();
    if (!element) {
        return QString();
    }

    QString accessibilityInfo = element->accessibleInfo();
    QString barsAndBeats = element->formatBarsAndBeats();

    if (!barsAndBeats.isEmpty()) {
        accessibilityInfo += "; " + barsAndBeats;
    }

    if (element->hasStaff()) {
        QString staff = muse::qtrc("notation", "Staff %1").arg(QString::number(element->staffIdx() + 1));

        QString staffName = element->staff()->part()->longName(element->tick());
        if (staffName.isEmpty()) {
            staffName = element->staff()->partName();
        }

        if (staffName.isEmpty()) {
            accessibilityInfo = QString("%1; %2").arg(accessibilityInfo).arg(staff);
        } else {
            accessibilityInfo = QString("%1; %2 (%3)").arg(accessibilityInfo).arg(staff).arg(staffName);
        }
    }

    // When a single note is selected, append harmonic analysis to the status bar.
    if (element->isNote()) {
        const std::string& annotation = harmonicInfo(toNote(element));
        if (!annotation.empty()) {
            accessibilityInfo += "; " + QString::fromStdString(annotation);
        }
    }

    return accessibilityInfo;
}
