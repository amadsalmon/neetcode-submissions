"""Where the synced submissions live in the repository."""

import re

ALGORITHMS_SECTION = "Data Structures & Algorithms"
SECTIONS = (ALGORITHMS_SECTION, "Design Patterns", "SQL")
SUBMISSION_PATTERN = re.compile(r"^submission-(\d+)\.(?:py|sql)$")
