from datetime import date

# ─── Course Settings ───────────────────────────────────────────────────────────
COURSE_NAME = "QMB 2301 – Business Stats and Analytics I"
SEMESTER    = "Spring 2027"
INSTRUCTOR  = "Dr. Masood Dastan"

# ─── Access Control ────────────────────────────────────────────────────────────
REQUIRE_PASSWORD = False          # Set to True to enable password gate

# ─── Date Range (tutor only works during the semester) ─────────────────────────
# Spring 2027, 16-week online section CRN 21380. Classes start Jan 19;
# retakes and late work close May 13.
START_DATE = date(2027, 1, 16)
END_DATE   = date(2027, 5, 14)    # One day after the retake deadline (May 13)

# ─── Resources (private GitHub repo subfolder for this course) ─────────────────
RESOURCES_PATH = "QMB2301"

# ─── Model ─────────────────────────────────────────────────────────────────────
MODEL      = "claude-haiku-5-5"
MAX_TOKENS = 16000   # includes thinking; answer length is set by the prompt
EFFORT     = "high"  # strict rule-following for a tutor
