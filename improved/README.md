# Code of the improvement

What was done and how it was checked: [../IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).

Put two files in `inputs/` before running (addresses in the report, section 7, and in `inputs/SOURCES.tsv`):

- `inputs/ilo/ISCO-08_EN_Structure_and_definitions.xlsx`, the ILO's ISCO-08 structure and definitions file.
- `inputs/paper/article.txt`, the text of the article, extracted from its open-access PDF. The word list is read from its note 2 (page 114) at run time. It is not held here.

From this folder:

    python3 -I code/run_all.py inputs        # the count, the shares and the checks (out/checks.txt; last line RESULT)
    python3 -I test/planted.py . inputs      # four planted errors, each must be caught
    python3 -I code/diagnostics.py inputs out/diagnostics.txt     # other readings, after the result
    python3 -I code/diagnostics2.py inputs out/diagnostics2.txt

The run stops with a message when an input is missing. Exit code 0: the chain ran and every gate passed (the main number may still miss). Exit code 1: a gate failed.
