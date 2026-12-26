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

#include "keyrepeatfilter.h"

#include <QCoreApplication>
#include <QKeyEvent>

using namespace mu::notation;

static bool isModifierKey(int key)
{
    switch (key) {
    case Qt::Key_Shift:
    case Qt::Key_Control:
    case Qt::Key_Meta:
    case Qt::Key_Alt:
    case Qt::Key_AltGr:
    case Qt::Key_CapsLock:
    case Qt::Key_NumLock:
    case Qt::Key_ScrollLock:
        return true;
    default:
        return false;
    }
}

void KeyRepeatFilter::init()
{
    qApp->installEventFilter(this);
}

bool KeyRepeatFilter::isRepeating() const
{
    return m_isRepeating;
}

muse::async::Notification KeyRepeatFilter::repeatingEnded() const
{
    return m_repeatingEnded;
}

bool KeyRepeatFilter::eventFilter(QObject* watched, QEvent* event)
{
    switch (event->type()) {
    case QEvent::ShortcutOverride:
    case QEvent::KeyPress:
        onKeyPress(static_cast<const QKeyEvent*>(event));
        break;
    case QEvent::KeyRelease:
        onKeyRelease(static_cast<const QKeyEvent*>(event));
        break;
    case QEvent::FocusOut:
    case QEvent::WindowDeactivate:
    case QEvent::ApplicationDeactivate:
    case QEvent::MouseButtonPress:
        endRepeating();
        break;
    default:
        break;
    }

    return QObject::eventFilter(watched, event);
}

void KeyRepeatFilter::onKeyPress(const QKeyEvent* event)
{
    if (isModifierKey(event->key())) {
        return;
    }

    if (!event->isAutoRepeat()) {
        endRepeating();
        return;
    }

    m_isRepeating = true;
    m_key = event->key();
    m_scanCode = event->nativeScanCode();
}

void KeyRepeatFilter::onKeyRelease(const QKeyEvent* event)
{
    // Some platforms send a release, marked too, between two repeats.
    if (event->isAutoRepeat()) {
        return;
    }

    // With another modifier down than at the press, the same key can have another code.
    const bool sameKey = event->key() == m_key || (m_scanCode != 0 && event->nativeScanCode() == m_scanCode);
    if (sameKey) {
        endRepeating();
    }
}

void KeyRepeatFilter::endRepeating()
{
    if (!m_isRepeating) {
        return;
    }

    m_isRepeating = false;
    m_repeatingEnded.notify();
}
