# Improvement of "Economics of ChatGPT: A Labor Market View on the Occupational Impact of Artificial Intelligence" (Zarifhonarvar)

Journal of Electronic Business and Digital Economics 3(2), 2024, pages 100 to 116.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the paper
by the census project, that classes every group of the ISCO-08 occupation classification by the number of AI task words of the paper's list in
its task description, and compares the shares with those printed in the paper. Everything is in `improved/`. It holds none of the author's
materials and no input data.

## Where to get the original materials

- **The paper** (open access, CC BY 4.0): https://doi.org/10.1108/JEBDE-10-2023-0021. The author published no code and no data for it. Section 2
  of the report lists the places searched. The code reads the word list from note 2 of the article (page 114): extract the article's text from
  its PDF and save it as `improved/inputs/paper/article.txt`.
- **ISCO-08 structure and definitions** (International Labour Organization, free, no sign-in):
  https://www.ilo.org/ilostat-files/ISCO/newdocs-08-2021/ISCO-08/ISCO-08%20EN%20Structure%20and%20definitions.xlsx, saved as
  `improved/inputs/ilo/ISCO-08_EN_Structure_and_definitions.xlsx`.

## Running

Python 3.11 with openpyxl. From `improved/`:

    python3 -I code/run_all.py inputs
    python3 -I test/planted.py . inputs

The main number misses: 6.95 percent of ISCO-08 groups with full impact, against 32.8 percent in the paper. The last line of
`improved/out/checks.txt` says so.
