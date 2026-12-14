# Kariyer.net profile notes

Observed in December 2026. The site's UI can change, so confirm on the page before you rely on any of this.

## Field limits

| Field | Limit |
|---|---|
| Title under the name (Unvan) | 50 characters |
| Summary (Özgeçmiş Özeti) | 5,000 characters, rich text |
| Job description (each job) | 2,000 characters, rich text |

- **Skills (Yetenekler):** only items from the site's own list can be added. Search the list and pick the closest match. Free text is not accepted.
- **Projects:** the date (mm/yyyy) is required, but only the year is shown.
- **Education:** a grade saved once cannot simply be cleared, because the grading-system field has no empty option. To remove it, delete the education entry and add it again.

## Editing tips

- The edit page for a CV is `kariyer.net/ozgecmis-duzenle?cvId=…`. The CV list is at `/ozgecmislerim`.
- Descriptions are contenteditable fields. Replace text inside them with a selection and `insertText` so the site registers the change. Setting `innerHTML` does not save.
- After saving, check for the success toast or reload the page. The edit dialog closes even when a required field is empty, and then shows "Zorunlu alan".
- Profile fields can show a plain-text version of the CV, so use short capitalised sub-heads and "•" bullets inside the job description.

## Hiding the CV from the current employer

- Blocking is not under Settings or the CV visibility dialog. Open the company's profile page (`kariyer.net/firma-profil/…`), open the ⋮ menu, choose **Engelle** and confirm.
- Brands that share one company account (the same company number in the profile URL, e.g. `firma-profil/<name>-12345-…`) are blocked together. Their menu then shows **Engeli Kaldır**.
- A blocked company cannot find the CV in the candidate pool and cannot see it even after an application. Copies the company downloaded earlier stay with them.

## Ethics

- Edit only the person's own profile, with their permission, while they are signed in. Do not type passwords for them.
- Show the person the new texts and get approval before saving them on the live profile.
