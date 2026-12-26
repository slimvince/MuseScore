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

#pragma once

#include <QObject>

#include "async/notification.h"
#include "modularity/imoduleinterface.h"

class QKeyEvent;

namespace mu::notation {
/// Knows whether a key is held down and repeating. A held key counts as one change of the score, although each of its
/// repeats is a finished command (NotationAccessibility asks). Most keys reach the program as shortcuts, so the
/// notation sees no key event; this filter on the application sees them all, whichever notation or window is in front.
///
/// The keyboard driver's own mark is read (QKeyEvent::isAutoRepeat), never a time. For a key that is a shortcut Qt sends
/// ShortcutOverride before it runs the shortcut, and no KeyPress; both carry the mark.
/// The repeating ends when the key is released, when the focus or the window's activity is lost, and, so that a release
/// that never arrives cannot keep it on, when another key press or a mouse press comes.
class KeyRepeatFilter : public QObject, MODULE_GLOBAL_INTERFACE
{
    INTERFACE_ID(KeyRepeatFilter)

public:
    void init();

    bool isRepeating() const;
    muse::async::Notification repeatingEnded() const;

    bool eventFilter(QObject* watched, QEvent* event) override;

private:
    void onKeyPress(const QKeyEvent* event);
    void onKeyRelease(const QKeyEvent* event);
    void endRepeating();

    bool m_isRepeating = false;
    int m_key = 0;
    quint32 m_scanCode = 0;
    muse::async::Notification m_repeatingEnded;
};
}
