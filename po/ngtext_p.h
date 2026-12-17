/*
    This file is part of the KDE libraries (kio-ng)
    SPDX-FileCopyrightText: 2026 Morzilla

    SPDX-License-Identifier: LGPL-2.0-or-later
*/

// The texts of Dialog NG: in English and in Italian in the code, the other languages in ng-po/<language>.po, which are put in
// the library (see po/README.md in github.com/Morzilla/dialog-ng). The texts must be written out in the call.

#ifndef NGTEXT_P_H
#define NGTEXT_P_H

#include "ngcatalogue.h"

inline const NgCatalogue &ngCatalogue()
{
    static const NgCatalogue texts("dialog-ng", ":/dialog-ng-po");
    return texts;
}

inline QString ngTr(const char *english, const char *italian)
{
    return ngCatalogue().text(english, italian);
}

// the same, with a word on what it is about: for an English text that other languages say in two ways
inline QString ngTrc(const char *context, const char *english, const char *italian)
{
    return ngCatalogue().text(context, english, italian);
}

// a text that goes with a number, in the form that number asks for; "%1" is filled in by the caller
inline QString ngTrn(qint64 count, const char *one, const char *many, const char *oneItalian, const char *manyItalian)
{
    return ngCatalogue().text(count, one, many, oneItalian, manyItalian);
}

// (a text of a table, for po/update.sh to find)
#define NG_TEXT(english) english

#endif
