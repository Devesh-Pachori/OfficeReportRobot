# OfficeReportRobot 🤖

**Automated Excel Sales Analysis, PDF Reporting & Email Delivery using Python**

OfficeReportRobot is a Python automation project that combines sales data from multiple Excel files, performs data analysis, generates visual reports, creates a PDF sales report, and delivers the report through email.

The goal is to simplify recurring sales reporting by replacing manual spreadsheet consolidation and report preparation with an automated Python workflow.

## 🚀 Features

- **Multiple Excel File Processing:** Reads and combines sales data from multiple `.xlsx` files in the `sales/` directory.
- **Data Processing with Polars:** Uses Polars DataFrames to combine, transform, and analyse sales records.
- **Revenue Calculation:** Calculates revenue using `Units × Unit Price`.
- **Regional Sales Analysis:** Aggregates total units and revenue by region.
- **Product Sales Analysis:** Aggregates total units and revenue by product.
- **Revenue Visualisation:** Creates a bar chart showing revenue by region using Matplotlib.
- **PDF Report Generation:** Generates a structured PDF report containing the reporting period, regional sales summary, product sales summary, and revenue chart.
- **Automated Email Delivery:** Sends the generated PDF report as an email attachment using Python's SMTP and EmailMessage functionality.
- **Environment-Based Credentials:** Loads email credentials from environment variables using `python-dotenv`.

## 🏗️ Project Workflow

```text
             Excel Sales Files
             (sales/*.xlsx)
                    |
                    v
          Read Excel Files
              (Polars)
                    |
                    v
          Combine Sales Data
                    |
                    v
          Calculate Revenue
        (Units × Unit Price)
                    |
          +---------+---------+
          |                   |
          v                   v
    Regional Analysis    Product Analysis
          |                   |
          v                   |
    Revenue Chart              |
    (Matplotlib)               |
          |                   |
          +---------+---------+
                    |
                    v
             Generate PDF
               (FPDF)
                    |
                    v
             Email Report
             (SMTP / Gmail)
                    |
                    v
             Recipient Inbox
```

## 📁 Project Structure

```text
OfficeReportRobot/
│
├── sales/
│   ├── east.xlsx
│   ├── north.xlsx
│   ├── south.xlsx
│   └── west.xlsx
│
├── output/
│   ├── report.pdf
│   └── revenue_by_region.png
│
├── main.py
├── emailer.py
├── all_tables.xlsx
│
├── pyproject.toml
├── uv.lock
├── .python-version
├── .gitignore
├── .env.example
└── README.md
```

### File descriptions

| File / Directory | Description |
|---|---|
| `sales/` | Contains regional Excel sales input files. |
| `output/` | Stores the generated PDF report and revenue chart. |
| `main.py` | Main application logic for data processing, analysis, chart generation, PDF creation and email delivery. |
| `emailer.py` | Handles SMTP email delivery and PDF attachment. |
| `all_tables.xlsx` | Combined Excel data workbook included as a sample project artifact. |
| `pyproject.toml` | Python project configuration and dependencies. |
| `uv.lock` | Locked dependency versions. |
| `.env.example` | Example environment configuration without real credentials. |
| `.gitignore` | Excludes local environment files and unnecessary files from Git. |

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Polars | Excel data processing and aggregation |
| Matplotlib | Revenue chart generation |
| FPDF | PDF report generation |
| SMTP / EmailMessage | Email delivery |
| python-dotenv | Environment variable management |
| uv | Python dependency and environment management |

## 📊 Input Data Requirements

The application reads Excel files from the `sales/` directory.

The sales data should contain the following columns:

| Column | Description |
|---|---|
| Date | Sales transaction date |
| Region | Sales region |
| Product | Product name |
| Units | Number of units sold |
| Unit Price | Price per unit |

**Revenue calculation:**

```python
Revenue = Units * Unit Price
```

The application uses the `Region` and `Product` columns to generate aggregated sales summaries.

## ⚙️ Installation and Setup

### Prerequisites

- Python version compatible with the project configuration.
- [uv](https://docs.astral.sh/uv/) installed.
- Gmail account with an App Password if using Gmail for email delivery.

### 1. Clone the repository

```bash
git clone https://github.com/Devesh-Pachori/OfficeReportRobot.git

cd OfficeReportRobot
```

### 2. Install dependencies

Install the dependencies defined in `pyproject.toml` and `uv.lock`:

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root directory.

Use the following configuration:

```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_APP_PASSWORD=your_gmail_app_password
```

**Security considerations:**

- Never commit your actual `.env` file.
- Never hardcode email passwords in Python source code.
- Use a Gmail App Password where applicable.
- Keep credentials private.

### 4. Prepare sales input files

Place the regional Excel files inside the `sales/` directory.

Ensure that the files contain the required columns described above.

## ▶️ Running the Application

Execute the application from the project root:

```bash
uv run python main.py
```

The application performs the following operations:

1. Reads the Excel sales files.
2. Combines the sales records.
3. Calculates revenue.
4. Generates regional and product sales summaries.
5. Creates the regional revenue chart.
6. Generates the PDF sales report.
7. Sends the report through email.

## 📄 Generated Outputs

The application generates the following files in the `output/` directory:

### Revenue by Region

A Matplotlib bar chart displaying revenue across different sales regions.

### Sales PDF Report

The PDF report includes:

- Reporting period based on the minimum and maximum transaction dates.
- Report generation date.
- Revenue summary by region.
- Revenue summary by product.
- Revenue visualisation by region.

The generated PDF is attached to the configured email when the email delivery step executes successfully.

## 📄 Sample Report

OfficeReportRobot automatically generates a PDF
containing regional sales analysis, product summaries,
and revenue visualisations.

[View Sample PDF Report](output/report.pdf)

## 🔐 Security

OfficeReportRobot uses environment variables to load email credentials.

Recommended practices:

- Keep `.env` out of version control.
- Use synthetic sample data in the public repository.
- Avoid exposing customer information.
- Do not publish passwords, access tokens or confidential reports.
- Review generated outputs before sharing them publicly.

## 🔮 Future Enhancements

Potential improvements planned for future versions:

- [ ] Add input file validation and missing-column checks.
- [ ] Add robust exception handling and structured logging.
- [ ] Add configurable email recipients and report settings.
- [ ] Add command-line arguments for selecting input and output directories.
- [ ] Add automated unit tests using pytest.
- [ ] Add additional sales KPIs and visualisations.
- [ ] Add support for scheduled report generation.
- [ ] Add improved email delivery status and error reporting.
- [ ] Add GitHub Actions for automated testing.

## 👨‍💻 Author

**Devesh Pachori**

Python | PostgreSQL | AWS | Automation

GitHub: [Devesh-Pachori](https://github.com/Devesh-Pachori)

## 📌 Project Status

**Current status:** Initial working version.

OfficeReportRobot is an evolving Python automation project. Future enhancements will focus on improving reliability, maintainability, testing and configuration.

---

*Built with Python to automate repetitive sales reporting tasks.*