import polars as pl
import pathlib
import matplotlib.pyplot as plt
from fpdf import FPDF
from datetime import date
from emailer import send_email
import os
from dotenv import load_dotenv

load_dotenv()

EMAIL_RECIPIENT = os.getenv("EMAIL_RECIPIENT")

if not EMAIL_RECIPIENT:
    raise ValueError("EMAIL_RECIPIENT is missing from environment configuration")

SALES_FOLDER = pathlib.Path('sales')
OUTPUT_FOLDER = pathlib.Path('output')
OUTPUT_FOLDER.mkdir(exist_ok=True)

tables = []

for path in sorted(SALES_FOLDER.glob('*.xlsx')):
    if path.name.startswith('~$'):
        continue
    table = pl.read_excel(path)
    tables.append(table)

all_tables = pl.concat(tables)
#print(all_tables)

# To write a single excel file from mutiple excel files.
all_tables.write_excel('all_tables.xlsx')

# Adding column Revenue in the dataframe
all_tables = all_tables.with_columns(Revenue=pl.col('Units') * pl.col('Unit Price'))
region_totals = all_tables.group_by('Region').agg(pl.col('Units','Revenue').sum())
region_totals = region_totals.sort('Revenue',descending=True)
print(region_totals)
product_totals = all_tables.group_by('Product').agg(pl.col('Units','Revenue').sum())
product_totals = product_totals.sort('Revenue',descending=True) 
print(product_totals)

## Creating a graph ##

bar = plt.bar(region_totals['Region'],region_totals['Revenue'])
plt.bar_label(bar, fmt='{:,.0f}')
plt.title('Revenue by region')
plt.ylabel('Revenue')
plt.xlabel('Regions')
plt.gca().yaxis.set_major_formatter('{x:,.0f}')
plt.gca().spines[['top','right']].set_visible(False)
plt.tight_layout()

chart_path = OUTPUT_FOLDER / 'revenue_by_region.png'
plt.savefig(chart_path)

## creating a PDF ##

start_date = all_tables['Date'].min()
end_date = all_tables['Date'].max()

title = f"Sales Report: {start_date: %d %b} to {end_date: %d %b %Y}"
subtitle = f"Created on: {date.today(): %d %b %Y} by report robot"

pdf = FPDF()
pdf.add_page()
pdf.set_font("helvetica", style="B", size=18)
pdf.cell(text=title, new_x='LMARGIN', new_y='NEXT')
pdf.ln(2)
pdf.set_font("helvetica", size=12)
pdf.cell(text=subtitle)

pdf.ln(12)

pdf.set_font("helvetica", style="B", size=15)
pdf.cell(text="Revenue by Region", new_x='LMARGIN', new_y='NEXT')
pdf.ln(2)

pdf.set_font("helvetica", size=12)
with pdf.table(text_align=('LEFT','RIGHT','RIGHT')) as pdf_table:
    header = pdf_table.row()
    for name in region_totals.columns:
        header.cell(name)
    for name, units, revenue in region_totals.iter_rows():
        row = pdf_table.row()
        row.cell(str(name))
        row.cell(str(units))
        row.cell(str(f"{revenue:,.2f}"))

pdf.ln(8)
pdf.image(chart_path, h=120, w=pdf.epw, keep_aspect_ratio=True)
pdf.ln(8)


pdf.set_font("helvetica", style="B", size=15)
pdf.cell(text="Revenue by Product", new_x="LMARGIN", new_y="NEXT")
pdf.ln(2)

pdf.set_font("helvetica", size=12)
with pdf.table(text_align=('LEFT','RIGHT','RIGHT')) as pdf_table:
    header = pdf_table.row()
    for name in product_totals.columns:
        header.cell(name)
    for name, units, revenue in product_totals.iter_rows():
        row = pdf_table.row()
        row.cell(str(name))
        row.cell(str(units))
        row.cell(str(f"{revenue:,.2f}"))

pdf_path=OUTPUT_FOLDER / 'report.pdf'
pdf.output(pdf_path)

# Send email with report attachement

email_body="""
Hi,
The weekly sales report is attached.
Thank you!
"""

send_email(to=EMAIL_RECIPIENT, subject=title,
           body=email_body, attachment=pdf_path) 