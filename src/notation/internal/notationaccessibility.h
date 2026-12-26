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

#ifndef MU_NOTATION_NOTATIONACCESSIBILITY_H
#define MU_NOTATION_NOTATIONACCESSIBILITY_H

#include "inotationaccessibility.h"
#include "inotationinteraction.h"
#include "keyrepeatfilter.h"
#include "notationtypes.h"

#include "async/asyncable.h"
#include "async/channel.h"
#include "async/notification.h"
#include "modularity/ioc.h"

#include "composing/icomposinganalysisconfiguration.h"

namespace mu::notation {
class IGetScore;
class Notation;
class NotationAccessibility : public INotationAccessibility, public muse::async::Asyncable
{
    muse::GlobalInject<mu::composing::IComposingAnalysisConfiguration> composingConfiguration;
    muse::GlobalInject<KeyRepeatFilter> keyRepeatFilter;

public:
    NotationAccessibility(const Notation* notation);

    muse::ValCh<std::string> accessibilityInfo() const override;

    void setMapToScreenFunc(const mu::engraving::AccessibleMapToScreenFunc& func) override;

    void setEnabled(bool enabled) override;

private:
    const engraving::Score* score() const;
    const engraving::Selection* selection() const;

    void onScoreInited();
    bool isScoreChangeInProgress() const;

    void updateAccessibilityInfo();

    void setAccessibilityInfo(const QString& info);

    QString rangeAccessibilityInfo() const;
    QString singleElementAccessibilityInfo();
    const std::string& harmonicInfo(const engraving::Note* note);

    const IGetScore* m_getScore = nullptr;
    INotationInteractionPtr m_interaction;
    muse::async::Channel<engraving::ScoreChanges> m_scoreChanges;

    // The harmonic part of the text on display and the note it was read for; null: none was read. It lasts only while
    // that note stays selected and the score and the display settings are unchanged, so that a notification that
    // changes none of them does not read again.
    const engraving::Note* m_harmonicNote = nullptr;
    std::string m_harmonicInfo;

    muse::ValCh<std::string> m_accessibilityInfo;
};
}

#endif // MU_NOTATION_NOTATIONACCESSIBILITY_H
