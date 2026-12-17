# Translating Dialog NG

English and Italian are written in the code. Every other language is one file here, `<language>.po` (for example `ru.po`,
`pt_BR.po`), which is put inside the library when it is built.

Open it with [Lokalize](https://apps.kde.org/lokalize/) or [Poedit](https://poedit.net/), translate what you like and send it
as a pull request, or attach it to an issue. What is missing stays in English. If your language has no file yet, start from
`dialog-ng.pot`, or run `po/update.sh ru`.

- `%1`, `%2` are filled in by the program: keep them.
- Texts with a number have a form for each plural of your language. Write `%1` in all of them.
- `msgctxt` tells what the text is about.

To try it without building again:

    mkdir -p ~/ng-locale/ru/LC_MESSAGES
    msgfmt po/ru.po -o ~/ng-locale/ru/LC_MESSAGES/dialog-ng.mo
    LANGUAGE=ru LC_ALL=ru_RU.UTF-8 NG_LOCALEDIR=~/ng-locale ./dialog-ng run kdialog --getopenfilename ~

After changing texts in the patch, or a language: `po/update.sh`, which also puts the languages and the two headers of this folder in
the patches. How much is translated: `po/update.sh --check`.
