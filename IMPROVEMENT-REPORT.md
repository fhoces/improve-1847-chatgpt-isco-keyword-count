# Improvement report: Economics of ChatGPT: A Labor Market View on the Occupational Impact of Artificial Intelligence

| | |
|---|---|
| Study | Economics of ChatGPT: A Labor Market View on the Occupational Impact of Artificial Intelligence |
| Authors | Ali Zarifhonarvar, 2024 |
| Version used | Journal of Electronic Business and Digital Economics 3(2), pages 100 to 116, https://doi.org/10.1108/JEBDE-10-2023-0021 (open access, CC BY 4.0). Page numbers below are the printed ones |
| Census score before | 3 of 7: method described in detail; no code or data published |
| Census score after | 5 of 7: the chain runs from the public ISCO-08 file and the word list printed in the paper, and the main number misses; mark "inputs as printed (word list)" |
| Date | 28 December 2026 |
| Done by | Claude Opus 5.5, under the census project's improvement protocol |
| Cost | 3.68 dollars at API list prices: 1.60 for the searches, the code and its checks and 2.08 for the second check and this repository |

## 1. Summary
The paper classes occupations of the International Standard Classification of Occupations (ISCO) by how many words of a printed list of AI tasks appear in their task descriptions, and finds that 32.8 percent could be fully affected by ChatGPT (abstract, Table 2 on page 109). The author published no code or data. This work rebuilds the count from the ILO's public ISCO-08 file and the printed word list: it confirms what the paper counts (all 619 groups of ISCO-08 at its four levels), but gives 6.95 percent fully affected, so the main number is not reproduced.

## 2. What the authors published
The article only. No code, data or supplementary file. Places searched on 28 December 2026: DataCite (covers Zenodo, Dryad, figshare, Harvard Dataverse and openICPSR deposits), nothing; GitHub (title, author's surname), nothing; Zenodo (title), nothing of the author; OSF (title), refused by the site. Earlier searches by the census project (22 and 23 December 2026) found no materials either. A 2023 preprint of the paper was withdrawn from its archive and was not used.

## 3. What was improved
Python code (folder `code/`) that reads the ILO's ISCO-08 structure and definitions file and the text of the article, reads the word list from note 2 of the article (page 114), counts in each ISCO group how many of the 56 listed words appear in its task description, classes each group as Full, Partial or No impact with the cut-offs of page 110, and computes the shares and the counts by major group of Table 2. Every choice the paper leaves open is a named switch in `code/settings.py`.

The work settles one question the paper leaves open. Table 2 counts 619 "jobs", while ISCO-08 has 436 unit groups (Table 1). The 619 are all groups at the four levels of ISCO-08 (10 major, 43 sub-major, 130 minor, 436 unit groups), and the count by major group in Table 2 equals one plus the sub-major, minor and unit groups of that major group, for all ten groups. The ILO file gives these counts exactly.

## 4. How it was checked
The choices were written down, with the time, before any word was counted. Results (`out/checks.txt`):

| Check | This work | Paper |
|---|---|---|
| Groups counted (gate) | 619 | 619 (Table 2) |
| Groups by major group (gate, 10 checks) | all equal | Tables 1 and 2 |
| Words in the list (gate) | 56 | note 2 |
| Main: share Full impact | 6.95 percent (43 groups) | 32.8 percent (203) |
| Share Partial impact | 37.00 percent (229) | 36.5 percent (226) |
| Share No impact | 56.06 percent (347) | 30.7 percent (190) |
| Table 2 counts by major group | 1 of 10 rows equal (Armed forces, 0, 0, 10) | Table 2 |

The main number misses by a wide margin. The Partial share falls within 4 percent of the printed one, but this is a side number and the other two shares miss. Four planted errors (only unit groups kept, a wrong key for the major group, half the word list, shares over 436 groups) each made the checks fail (`out/planted.txt`). A run from a clean copy gave the same files. A second check by a new agent, who wrote a separate count from the paper and the written choices before reading this code, found the same 43 groups and the same count of words in each of the 619 groups. It also dropped the groups with no task text in a copy of the code; the checks caught it.

Diagnostics run after the result, to explain the miss and not to search for a match (`out/diagnostics.txt`, `out/diagnostics2.txt`): with every other reading of the open choices (occurrences instead of distinct words, the definition added to the tasks, other classes for exactly 3 and 7 words, British spellings, counting word parts), the Full share stays between 6.9 and 25.2 percent. No reading tried comes near 32.8 percent. The author's Full counts are higher in seven of the ten major groups and equal in the other three (Skilled agricultural workers, Armed forces, Elementary occupations), which suggests a wider rule of matching or a different text than the ILO's task lists; the paper does not say which.

Two more readings were tried by the second check, also after the result. Counting the task items of each group (the parts of its task list) that hold at least one listed word, rather than the words, gives 3.07 percent Full. Counting every listed word each time it occurs gives 17.12 percent. The top verbs of Figure 5 (page 110) were also compared with the ILO's task lists: for most of the top ten the number of times the verb occurs in the "Tasks include" field is close to the bar read off the figure (for example "using", 173, and "advising", 110), and a few are not ("planning", 164 against about 120). This supports the task lists as the text the author read, but it does not explain the gap in the Full share.

## 5. What it does not do
It does not reproduce the paper's shares or Table 2. It does not rebuild the "902 unique tasks" or the top 20 verbs of Figure 5 (page 110), whose rule is not stated (Figure 5 is used only as a diagnostic, above); the ILO file's task lists hold 971 distinct words ending in "ing". It does not use the skill levels that the text mentions on page 109, because the stated rule uses only the count of words. It says nothing on whether the classes measure an effect of ChatGPT.

## 6. Choices the paper does not state
All are in `out/choices.tsv`. The ones that matter: the text searched (the ILO's "Tasks include" field); the count (distinct listed words present, whole words, exact form); the class of a group with exactly 7 words (Partial) and exactly 3 (No impact), since the paper's cut-offs ("more than 7", "more than 3 but less than 7", "less than 3") leave both open. The edition (ISCO-08) and the unit (all 619 groups) are fixed by Tables 1 and 2.

## 7. How to get the data
- ISCO-08 structure and definitions, English, Excel file, from the International Labour Organization: https://www.ilo.org/ilostat-files/ISCO/newdocs-08-2021/ISCO-08/ISCO-08%20EN%20Structure%20and%20definitions.xlsx (free, no sign-in). Save it as `inputs/ilo/ISCO-08_EN_Structure_and_definitions.xlsx`. The file used had sha256 df10744491b4216ed3580e8263b6324502e774c16667a1d7ecdbee50e85505e7.
- The article, open access at https://doi.org/10.1108/JEBDE-10-2023-0021. Extract its text from the PDF with any tool and save it as `inputs/paper/article.txt` (tried with two extraction tools); the code reads the word list from note 2 (page 114) by its first words. The repository does not hold the word list.
The repository holds no data.

## 8. How to run it
Python 3.11 with openpyxl 3.1. From the folder `improved/`, with the two inputs of section 7 in `inputs/`: `python3 -I code/run_all.py inputs` writes `out/` and the checks; the last line of `out/checks.txt` (RESULT) says whether the main number matches; here it misses. The exit code is 0 when the chain ran and every gate passed, and 1 when a gate or the total check failed. `python3 -I test/planted.py . inputs` runs the planted errors. `python3 -I code/diagnostics.py inputs out/diagnostics.txt` and `python3 -I code/diagnostics2.py inputs out/diagnostics2.txt` run the other readings.

## 9. Files
`code/`: settings, the count, the runner and the two diagnostic scripts. `test/`: the checks against the numbers printed in the paper, and the planted errors. `log/frozen.txt`: the choices as written before the first count. `inputs/SOURCES.tsv`: the two inputs with their addresses and checksums. `out/`: the table by major group, the shares, the checks, the planted errors, the choices and the diagnostics. The count for each ISCO group (`out/job_counts.tsv`) and the word list read from the paper (`out/word_list.txt`) are written by the run and are not held here. The original study has no files to include.
