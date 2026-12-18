# How to help

## Found a mistake or need something?

Open **Issues > New issue** and choose a form. Write the slide number and what should change.

## Want to add a slide?

1. Start from a kit layout. Use theme colours and the kit font.
2. Remove all real project data, names, photos of people and phone numbers.
3. Write in the speaker notes: when to use it, how to change it, what to do and what not to do.
4. Check it with `python tools/check_slides.py YourSlide.pptx`.
5. Open a pull request, or attach the file to an issue if you do not use Git.

## Rules for everyone

- Change the base format only after the class agrees. The header and footer come from the studio.
- Do not add files you do not have the right to share. That includes paid fonts, stock photos and paid templates.
- Add one line to `CHANGELOG.md` for each change.

## For people who write code

The slides are built by code, so a change in one place updates every file.

```
pip install -r tools/requirements.txt      # also needs LibreOffice, Poppler and rsvg-convert
bash tools/make.sh                          # builds templates, previews and the gallery
```

| File | Job |
|---|---|
| `tools/kitlib.py` | Colours, layouts, shapes, charts, tables, animations |
| `tools/parts.py` | Cover, dividers and all infographics |
| `tools/build_library.py` | The library deck |
| `tools/build_starter.py` | The starter decks |
| `tools/interactive.py` | Morphs, zooms, links, and a test for them |
| `tools/check_slides.py` | The checker for class decks |

If you edit a template by hand in PowerPoint, the next build will overwrite it. Change the code, or tell the kit team.
