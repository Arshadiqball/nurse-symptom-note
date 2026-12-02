---
name: nurse-symptom-note
description: "Checks a school-nurse note against the parent's words. Use when writing a sick note for the nurse."
license: MIT
---

# Nurse note

The note uses the symptom you wrote and does not name a diagnosis or a number.

This is for Parents telling a school nurse what they observed. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Paste the draft. Do not add a number, a dose, or a diagnosis.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "anchor": "sore throat",
  "fact": "for Ada",
  "draft": "Ada has a sore throat today. Please call me about the sore throat for Ada."
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show the draft. Add any real number yourself after the check, from the bottle, card, or form.

Ask: Ship it, or change it?
