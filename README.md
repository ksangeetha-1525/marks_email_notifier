# marks_email_notifier
A Python automation tool built with SQLite, Pandas, and Gmail SMTP that stores student test marks, calculates total scores, percentages, and dense class rankings, and dispatches individualized scorecards via email.
Here is a complete `README.md` description for the **Automated Student Test Marks & Email Notifier** (`marks_email_notifier.py`) project, ready to paste into your GitHub repository:

```markdown
# Automated Student Test Marks & Email Notifier

A Python automation pipeline built with **SQLite**, **Pandas**, and **SMTP (`smtplib`)** that stores student records and subject marks, computes overall totals, percentages, and dense class rankings, and dispatches individualized academic scorecards via email.

---

## Project Overview

Manually compiling test scores across multiple subjects, calculating class-wide rankings, and emailing individual results to students is repetitive and error-prone.

This project automates the entire workflow:
1. **Relational Storage:** Initializes a local SQLite database (`umagin_test_marks.db`) with normalized `students` and `test_marks` tables.
2. **Automated Analytics & Ranking:** Loads database tables into Pandas DataFrames to calculate each student's total score, overall percentage, overall dense rank, and subject-wise rank.
3. **Personalized Email Dispatch:** Formats an individualized report card for each student—containing only their subject marks, total, percentage, and overall rank—and sends it securely over TLS via Gmail SMTP.

---

## Key Features

* **Normalized SQLite Schema:** Separates student profiles (`reg_no`, `name`, `email`) from subject-level scores (`reg_no`, `subject`, `marks`).
* **Dense Ranking with Pandas:** Computes both overall class rankings (`method="dense"`) and per-subject rankings automatically.
* **Privacy-Preserving Individual Reports:** Generates customized plain-text scorecards so each student receives only their own performance breakdown.
* **Dry-Run Mode & Secure Credentials:** Uses `python-dotenv` to keep SMTP credentials out of source control and includes a `DRY_RUN` flag to verify outputs safely before sending live emails.

---

## Architecture & Workflow

```text
Student Roster & Subject Marks
       │
       ▼
[1. SQLite Database]         ──► Creates `students` and `test_marks` tables
       │
       ▼
[2. Pandas Analytics Engine] ──► Aggregates totals, percentages, overall dense
       │                         ranks, and subject-wise rankings
       ▼
[3. Scorecard Formatter]     ──► Builds personalized per-student mark summaries
       │
       ▼
[4. SMTP Mailer]             ──► Sends individualized emails over TLS (Port 587)

```

---

## Tech Stack

| Component | Technology | Purpose |
| --- | --- | --- |
| **Database** | `sqlite3` (Python Standard Library) | Local relational storage for students and marks |
| **Data Analysis** | `pandas` | Grouping, percentage calculation, and dense ranking |
| **Email Delivery** | `smtplib` & `email.message` | Secure TLS email dispatch via Gmail SMTP |
| **Configuration** | `python-dotenv` | Environment-based secret management (`.env`) |

---

## Project Structure

```text
marks-email-notifier/
├── marks_email_notifier.py   # Main database, ranking, and email automation script
├── requirements.txt          # Python dependencies
├── .env                      # Local SMTP credentials (excluded from Git)
├── .gitignore                # Ignores .env, SQLite .db files, and virtual environments
└── README.md                 # Project documentation

```

---

## Getting Started

### 1. Clone the Repository

```bash
git clone [https://github.com/](https://github.com/)<your-username>/<your-repo-name>.git
cd <your-repo-name>

```

### 2. Create and Activate a Virtual Environment

* **Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1

```


* **macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate

```



### 3. Install Dependencies

```bash
pip install -r requirements.txt

```

### 4. Configure Environment Variables

Create a `.env` file in the project root with your Gmail address and a [Google App Password](https://myaccount.google.com/apppasswords):

```env
SENDER_EMAIL=your_email@gmail.com
EMAIL_APP_PASSWORD=your_16_char_app_password

```

### 5. Run the Script

```bash
python marks_email_notifier.py

```

*(By default, `DRY_RUN = True` previews email delivery in the terminal. Set `DRY_RUN = False` in `marks_email_notifier.py` when ready to send live emails.)*

---

## Sample Email Output

```text
Hello Sarathi U,

TEST MARKS

Deep Learning: 84
Computer Vision: 79
Embedded IoT: 91
Data Warehouse: 88
Ethics and AI: 86
Renewable Energy Sources: 90

Total Test Marks : 518 / 600
Test Percentage  : 86.33%
Overall Test Rank: 4

(This mail contains ONLY your test marks)

Regards,
Sangeetha

```

---

## Future Improvements

* Import student rosters and marks from CSV/Excel files instead of generating random scores.
* Attach downloadable PDF scorecards to each outgoing email.
* Add logging and retry handling for failed SMTP deliveries.

```

---

### Short GitHub "About" Description
*(For the description field on the right sidebar of your GitHub repo)*

> A Python automation tool using SQLite, Pandas, and Gmail SMTP to store student test marks, calculate percentages and dense class rankings, and email individualized scorecards.

```
