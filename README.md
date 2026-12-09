# Landmark Ideas in Neuroscience, Psychology & Machine Learning

Course homepage of the Laboratory for Mental Health Mapping (MHM Lab), Friedrich Schiller University Jena.
Live at **https://mhm-lab.github.io/50-influential-ideas/** and linked from the lab's Teaching page
(https://mhm-lab.github.io/teaching/).

## What is here

| Path | What it is |
|---|---|
| `course.py` | **The only file you edit.** Key facts, about, threads, format, assessment, the reflection guide, and all lectures with their readings. |
| `build.py`, `template.html` | The shared MHM Lab course template (the same files as in `parsing-individual-differences`). `python3 build.py` writes `index.html` and `references.bib`. |
| `index.html` | The built course homepage. Do not edit it by hand. |
| `references.bib` | All course readings as BibTeX, with reading IDs (e.g. L6-C1) in the note field. |
| `course_outline/Course_Plan.md` | The course outline: session format, the six-part arc of 14 lectures, threads across lectures. |

Slides are shown in the sessions only and are **not** published here.

## Publish (once)

1. Create the repository `MHM-lab/50-influential-ideas` (public) and push this folder.
2. Settings → Pages → Source: *Deploy from a branch*, branch `main`, folder `/ (root)`.
3. After a minute the page is live at the address above.

## Update each year

- Edit the lectures, readings and threads in `course.py`, run `python3 build.py`, then commit and push. Update the outline in `course_outline/Course_Plan.md` to match.
- The course description deliberately says that lectures and readings are updated regularly, so it does not need rewriting every year.
