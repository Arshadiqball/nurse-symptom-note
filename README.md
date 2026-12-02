# nurse-symptom-note

Parents telling a school nurse what they observed.

The note uses the symptom you wrote and does not name a diagnosis or a number.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/nurse-symptom-note
```

Manual:

```bash
cp -r skills/nurse-symptom-note ~/.claude/skills/nurse-symptom-note
```

## Command

```bash
python skills/nurse-symptom-note/scripts/check.py check skills/nurse-symptom-note/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?
