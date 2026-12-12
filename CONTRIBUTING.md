# How to contribute

You do **not** need to know programming. You can edit `data/terms.csv` directly on GitHub.

## Fix or add a term (no coding)
1. Open `data/terms.csv` → click the pencil icon (Edit).
2. Edit a line or add a new line at the end. Columns:
   `id, en, bn_common, bn_formal, category, status, notes`
   - `id`: lowercase English with hyphens (`pile-cap`)
   - `en`: the English term
   - `bn_common`: how engineers actually say or write it in Bangladesh, in Bangla script (`পাইল ক্যাপ`)
   - `bn_formal`: formal or textbook Bangla term, only if you are sure (otherwise leave empty)
   - `category`: materials, structures, mechanics, geotechnical, water, transportation, surveying, construction, environmental
   - `status`: keep `draft` (reviewers change it to `reviewed`)
   - `notes`: regional variants, warnings, sources
3. Click **Commit changes** → choose **Create a new branch and start a pull request**.

## Rules
- Only add terms you are confident about. An empty `bn_formal` is better than a guess.
- If you have a source (textbook, Bangla Academy, BNBC), write it in `notes`.
- A term becomes `reviewed` when **two different people** confirm it in the pull request.
- Do not copy text from copyrighted books or dictionaries. Write the term only.

## Check your file (optional, needs Python)
```bash
python scripts/validate.py
```
