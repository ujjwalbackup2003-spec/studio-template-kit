# 12. Final checklist

Ask someone from another group to check with you. You no longer see your own mistakes.

## Story

- [ ] The titles alone tell the story
- [ ] Each slide has one message
- [ ] The summary gives the full answer
- [ ] The last slide says what we ask for
- [ ] Numbers are the same on all slides
- [ ] Each fact and picture has a source
- [ ] Spelling is checked (F7)

## Look

- [ ] Only layouts from the starter
- [ ] One font, and no content text under size 12
- [ ] One highlight on each slide
- [ ] Everything lines up, with equal gaps
- [ ] No kit notes, sample words or empty boxes left
- [ ] Group number on every slide, and all names on the cover
- [ ] Pictures are sharp and not stretched

## Motion and links

- [ ] We played the whole show once, from start to end
- [ ] Every morph moves the right thing
- [ ] Every link opens the right slide
- [ ] The talk also works if we only press Next

## File

- [ ] Name: `GroupXX_Topic_vXX.pptx`
- [ ] Fonts are embedded, and a PDF copy is saved
- [ ] The file is under 50 MB
- [ ] It opens on the computer in the room

## Let the checker help

The checker reads a deck and lists small text, other fonts, sample words, stretched pictures, missing sources, loud transitions and more.

```
pip install python-pptx
python tools/check_slides.py Group06_Topic_v03.pptx
```

`FIX` means please change it. `LOOK` means check it yourself; it may be fine. The checker cannot tell if your story is good or your numbers are right.
