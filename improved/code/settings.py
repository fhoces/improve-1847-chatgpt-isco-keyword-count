"""Every choice the paper leaves open, one switch each, with its place in the paper.
Defaults are the frozen choices (log/frozen.txt). Other values are diagnostics only."""

SETTINGS = {
    # C2, Table 1 (p. 108) and Table 2 (p. 109): which rows of the ISCO-08 file count as a "job".
    # "all_levels" = major, sub-major, minor and unit groups (619 rows); "unit_only" = the 436 unit groups.
    "unit": "all_levels",
    # C3, p. 110 "Each job in the ISCO is defined by a task description": which text is searched.
    # "tasks" = the Tasks include column; "definition_and_tasks" = Definition plus Tasks include.
    "text": "tasks",
    # C6, p. 110 "the number of tasks they used": "distinct" list words, or all "occurrences".
    "count": "distinct",
    # C7, p. 110 "more than 7 ... more than 3 but less than 7 ... less than 3": class of exactly 7 and exactly 3.
    "seven_is": "partial",   # or "full"
    "three_is": "none",      # or "partial"
}
