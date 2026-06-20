from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

wb = Workbook()
ws = wb.active
ws.title = "ERPNext Feature Analysis"

def fill(h): return PatternFill(start_color=h, end_color=h, fill_type='solid')
def border(right_thick=False):
    t = Side(border_style='thin', color='BFBFBF')
    r = Side(border_style='medium', color='1F4E79') if right_thick else t
    return Border(left=t, right=r, top=t, bottom=t)
def fnt(bold=False, color='000000', size=11): return Font(name='Arial', size=size, bold=bold, color=color)
def aln(wrap=True): return Alignment(horizontal='center', vertical='center', wrap_text=wrap)

# Column widths
for col, w in zip('ABCDEFGHIJKL', [7,20,26,36,50,27,7,20,26,36,50,27]):
    ws.column_dimensions[col].width = w

# ROW 1 — Title
ws.row_dimensions[1].height = 36
ws.merge_cells('A1:L1')
c = ws['A1']
c.value = "ERPNext Feature Analysis  |  Community Edition (Free)  vs.  Cloud / Enterprise Edition (Paid)"
c.font = Font(name='Arial', size=14, bold=True, color='FFFFFF')
c.fill = fill('1F4E79'); c.alignment = aln(wrap=False); c.border = border()

# ROW 2 — Note
ws.row_dimensions[2].height = 20
ws.merge_cells('A2:L2')
c = ws['A2']
c.value = "Note: Access to this sheet will be restricted by 8:30 PM on 18-06-2026   |   Features documented as of ERPNext v15 / Frappe Framework v15"
c.font = Font(name='Arial', size=10, color='7F6000')
c.fill = fill('FFF2CC'); c.alignment = aln(wrap=False); c.border = border()

# ROW 3 — Tool info
ws.row_dimensions[3].height = 22
ws.merge_cells('A3:F3')
c = ws['A3']
c.value = "Selected Tool: ERPNext   |   Type: Hybrid (SaaS + On-Premise)   |   Developer: Frappe Technologies Pvt. Ltd."
c.font = Font(name='Arial', size=11, bold=True, color='1F4E79')
c.fill = fill('DEEAF1'); c.alignment = aln(wrap=False); c.border = border(right_thick=True)
ws.merge_cells('G3:L3')
c = ws['G3']
c.value = "Frappe Cloud Plans: Shared / Dedicated / Enterprise (Custom)   |   Deployment: Global Cloud + On-Premise"
c.font = Font(name='Arial', size=11, bold=True, color='833C00')
c.fill = fill('FCE4D6'); c.alignment = aln(wrap=False); c.border = border()

# ROW 4 — Version banners
ws.row_dimensions[4].height = 24
ws.merge_cells('A4:F4')
c = ws['A4']
c.value = "VERSION:  Community Edition  (Free Self-Hosted)"
c.font = Font(name='Arial', size=12, bold=True, color='FFFFFF')
c.fill = fill('375623'); c.alignment = aln(wrap=False); c.border = border(right_thick=True)
ws.merge_cells('G4:L4')
c = ws['G4']
c.value = "VERSION:  ERPNext Cloud / Enterprise Edition  (Paid)"
c.font = Font(name='Arial', size=12, bold=True, color='FFFFFF')
c.fill = fill('843C0C'); c.alignment = aln(wrap=False); c.border = border()

# ROW 5 — Column headers
ws.row_dimensions[5].height = 30
for ci, h in enumerate(['S. No.','Feature Category','Specific Feature','Sub-Feature (If Applicable)','Feature Description','Remarks',
                         'S. No.','Feature Category','Specific Feature','Sub-Feature (If Applicable)','Feature Description','Remarks'], 1):
    c = ws.cell(row=5, column=ci)
    c.value = h
    c.font = Font(name='Arial', size=11, bold=True, color='FFFFFF')
    c.fill = fill('2E75B6')
    c.alignment = aln()
    c.border = border(right_thick=(ci == 6))

CAT = {
    'CRM':'DBEAFE','Sales':'D1FAE5','Marketing':'FEF3C7','Customer Service':'EDE9FE',
    'Finance':'CCFBF1','Purchase':'FEF9C3','Inventory':'E0E7FF','Human Resources':'FCE7F3',
    'Manufacturing':'CFFAFE','Asset Management':'ECFDF5','Project Management':'F5F3FF',
    'Website & E-Commerce':'FFF7ED',
}
YLW = 'FFFF00'

free_rows = [
    (1,'CRM','Lead Management','Lead Capture, Lead Assignment, Source Tracking, Status Pipeline','Tracks and manages potential customers from initial contact through qualification and conversion.','Core CRM feature',False),
    (2,'CRM','Opportunity Management','Sales Stage Tracking, Win/Loss Reason, Expected Close Date, Probability %','Manages active sales opportunities with stage progression and probability scoring to forecast revenue.','Links to quotation & customer',False),
    (3,'CRM','Customer & Contact Management','360-Degree Profile, Contact Hierarchy, Communication History, Territory Assignment','Maintains a unified customer record with full contact details, interaction history, and territory mapping.','Shared across sales & accounting',True),
    (4,'CRM','Email & Activity Logging','IMAP/SMTP Integration, Follow-Up Tasks, Call Logs, Meeting Notes','Logs all customer communications against CRM records for complete interaction history and follow-up management.','Requires SMTP/IMAP config',False),
    (5,'Sales','Quotation / Sales Quote','Multi-Item Pricing, Tax Templates, Discount Rules, PDF Export, Version History','Generates professional quotations with automatic pricing and tax calculation; converts directly to sales orders.','1-Click flow: Opportunity to Quote to Order',True),
    (6,'Sales','Sales Order Management','Order Status, Advance Payment Request, Delivery Scheduling, Material Reservation','Manages the full sales order lifecycle from confirmation through delivery scheduling and payment collection.','Triggers inventory reservation',False),
    (7,'Sales','Delivery Note','Batch/Serial Tracking, Packing Slip, Transporter Details, e-Way Bill (India)','Records goods dispatched to customers with traceability of batches and serial numbers and shipping documentation.','Updates stock ledger on submission',False),
    (8,'Sales','Sales Invoice','GST/VAT Computation, Payment Terms, Credit Note, Recurring Invoice','Generates tax-compliant invoices with automatic ledger entries supporting multiple payment terms and tax configurations.','GST/VAT for 30+ countries built-in',True),
    (9,'Sales','Pricing Rules & Discounts','Price Lists, Customer-Group Pricing, Date-Based Promotions, Volume Discounts','Defines flexible pricing strategies including volume discounts and promotional pricing applied automatically during quoting.','Multiple price lists supported',False),
    (10,'Marketing','Sales Campaign Management','Campaign Creation, Budget Tracking, Lead Source Attribution, ROI Reporting','Plans and tracks marketing campaigns with budget allocation and links leads to campaigns for ROI measurement.','Basic module; no automation',False),
    (11,'Marketing','Email Newsletter & Broadcast','Contact Group Targeting, HTML Email Template, Unsubscribe Handling, Sent Log','Sends bulk email newsletters or announcements to segmented contact groups with unsubscribe compliance handling.','Uses configured SMTP server',False),
    (12,'Customer Service','Issue / Support Ticket Management','Ticket Creation, Priority, SLA Timer, Assignment, Resolution Log','Manages customer support issues with priority queues, SLA countdown timers, and full resolution history.','Linked to customer master',False),
    (13,'Customer Service','Service Level Agreement (SLA)','SLA Definition per Priority, Breach Alerts, Escalation Rules, SLA Report','Defines response and resolution time targets by priority level with automatic breach alerts and escalation notifications.','Configurable per support tier',False),
    (14,'Customer Service','Customer Feedback & Surveys','Survey Form Builder, CSAT/NPS Collection, Response Dashboard','Builds and distributes customer satisfaction surveys with response tracking and NPS/CSAT reporting dashboards.','Web form linked to ERPNext data',False),
    (15,'Customer Service','Warranty & Maintenance Tracking','Warranty Period, Serial-Number-Linked Service, Maintenance Visit Scheduling','Tracks warranty periods against serialised items and schedules preventive maintenance visits with full service history.','Linked to serial number master',True),
    (16,'Finance','Chart of Accounts (COA)','Multi-Level COA, Country-Specific Templates, Cost Centre Mapping','Provides a flexible hierarchical chart of accounts with pre-built country templates for rapid statutory setup.','30+ country COA templates',True),
    (17,'Finance','General Ledger & Journal Entries','Double-Entry Bookkeeping, Manual Journal, Auto-Reverse Entries','Maintains a complete double-entry general ledger with manual journal support and automatic period reversal entries.','All transactions auto-post to GL',False),
    (18,'Finance','Accounts Receivable & Payable','Ageing Report, Payment Allocation, Credit Limit, Dunning Letters','Manages the full AR/AP cycle including payment matching, credit limit enforcement, and automated overdue dunning.','30/60/90/120-day ageing buckets',False),
    (19,'Finance','Tax Management (GST / VAT / TDS)','Tax Templates, HSN/SAC Codes, e-Invoice (India), TDS Deduction','Handles complex multi-tier tax structures applied automatically to transactions with statutory compliance reporting.','GST e-Invoice & e-Way Bill (India)',True),
    (20,'Finance','Bank Reconciliation','Statement Import (CSV/OFX), Auto-Matching, Unreconciled View','Imports bank statements and automatically matches them against system transactions for efficient period-end reconciliation.','Supports CSV, OFX, QIF formats',False),
    (21,'Finance','Financial Statements','Balance Sheet, P&L, Cash Flow, Trial Balance - All Real-Time','Generates the full suite of financial statements in real-time with drill-down capability to source documents.','Filter by company, cost centre, date',False),
    (22,'Purchase','Purchase Requisition','Department Request, Auto-Reorder Trigger, Multi-Level Approval','Allows departments to raise material requests that trigger procurement workflow with configurable approval stages.','Auto-triggered at reorder level',False),
    (23,'Purchase','Request for Quotation (RFQ)','Multi-Supplier RFQ, Email Dispatch, Supplier Quote Comparison','Sends RFQs to multiple suppliers and consolidates responses into a comparative view for data-driven supplier selection.','Key free-tier differentiator',True),
    (24,'Purchase','Purchase Order Management','PO Tracking, Advance Payment, Partial Receipt, Amendment Log','Manages the full purchase order lifecycle from issuance to goods receipt with support for partial deliveries.','Linked to GRN and supplier invoice',False),
    (25,'Purchase','Purchase Invoice & Bill Matching','3-Way Matching (PO-GRN-Invoice), Landed Cost Voucher, Debit Note','Validates supplier invoices against purchase orders and goods receipts to prevent overpayment with landed cost allocation.','Landed cost: freight, customs, duties',True),
    (26,'Inventory','Multi-Warehouse Stock Management','Unlimited Warehouses, Stock Transfer, Warehouse Tree Structure','Manages inventory across unlimited physical or virtual warehouses with real-time stock visibility and inter-warehouse transfers.','No extra licence per warehouse',True),
    (27,'Inventory','Batch & Serial Number Tracking','Batch Expiry, FIFO/FEFO Valuation, Serial Lifecycle, Warranty','Tracks inventory at batch and serial number level with expiry-date management and full procurement-to-sale traceability.','Critical for pharma, food, electronics',True),
    (28,'Inventory','Stock Reconciliation','Upload-Based Count, Variance Reporting, Opening Stock Entry','Facilitates physical inventory counts by uploading actual quantities and automatically posting variance adjustment entries.','Supports CSV upload for bulk update',False),
    (29,'Inventory','Reorder Level & Auto-Procurement','Min/Max Reorder per Warehouse, Safety Stock, Auto-Material Request','Monitors stock levels against configured reorder points and automatically generates material requests to prevent stockouts.','Per item-warehouse combination',False),
    (30,'Human Resources','Employee Master & Onboarding','Employee Profile, Department, Designation, Onboarding Checklist','Maintains comprehensive employee records with reporting hierarchies and automates onboarding through task checklists.','Includes docs, education & work history',False),
    (31,'Human Resources','Leave & Attendance Management','Leave Types, Allocation, Approval Workflow, Attendance, Shift Management','Manages the complete leave lifecycle integrated with attendance records for accurate payroll inputs.','Biometric device integration supported',False),
    (32,'Human Resources','Payroll Processing','Salary Structure, PF/ESI (India), Payslip Generation, Bank Advice File','Automates payroll calculation based on configurable salary structures with statutory deductions and bank advice generation.','Statutory PF/ESI/TDS built-in',True),
    (33,'Manufacturing','Bill of Materials (BOM)','Multi-Level BOM, BOM Versioning, Scrap Definition, Operation Time','Defines the hierarchical structure of materials, operations, and resources required to manufacture a finished good.','Foundation for work orders & costing',True),
    (34,'Manufacturing','Work Order / Production Order','Scheduling, Material Issue, Operation Tracking, Quality Inspection','Manages the complete production cycle from work order creation through material issue and finished goods receipt into stock.','Real-time WIP stock valuation',False),
    (35,'Asset Management','Fixed Asset Tracking & Depreciation','Depreciation Schedule (SLM/WDV), Asset Movement, Disposal, Maintenance','Tracks the complete fixed asset lifecycle with automatic depreciation journal entries and maintenance scheduling.','Auto-depreciation eliminates manual entries',True),
    (36,'Project Management','Project & Task Management','Project Templates, Task Dependencies, Gantt Chart, Milestone Tracking','Plans and tracks projects with task dependencies, Gantt chart visualisation, and milestone-based progress monitoring.','Linked to timesheets & billing',True),
    (37,'Website & E-Commerce','Website Builder & CMS','Drag-Drop Web Builder, Blog, SEO Meta Tags, Contact Form, Page Templates','Builds a branded business website or knowledge portal with blog, forms, and SEO configuration without an external CMS.','No separate website hosting cost',True),
]

paid_rows = [
    (1,'CRM','Frappe CRM - Advanced Pipeline','Kanban Pipeline, SLA on Leads, Automated Lead Scoring, Email Drip Sequences','Frappe CRM app provides an advanced visual pipeline with SLA enforcement, lead scoring, and email sequence automation.','Premium app - Frappe Cloud only',True),
    (2,'CRM','WhatsApp Business Integration','2-Way WhatsApp Messaging, Template Messages, Media Sharing, Chat Logs','Enables sales teams to communicate with leads via WhatsApp Business API directly from CRM records with full chat logging.','Requires Meta WhatsApp Business API',True),
    (3,'CRM','Customer Self-Service Portal','Order Tracking, Invoice Download, Ticket Raising, Quote Approval','Provides customers a branded self-service portal to track orders, download invoices, and approve quotations independently.','White-labeled; custom domain support',False),
    (4,'CRM','Territory & Sales Target Management','Territory Hierarchy, Target vs Achievement Dashboard, Rep KPIs','Manages geographic sales territories with quota assignment and real-time achievement dashboards for sales managers.','Essential for multi-region enterprise',False),
    (5,'CRM','AI-Powered Lead Enrichment (Frappe AI)','Auto-Profile Enrichment, Sentiment Analysis, Next-Action Suggestions','Leverages integrated AI to automatically enrich lead data, analyse communication sentiment, and recommend follow-up actions.','Key paid-tier AI differentiator',True),
    (6,'Sales','E-Commerce Storefront Integration','ERPNext Webshop, Product Catalogue, Cart, Razorpay/Stripe Checkout','Connects ERPNext webshop or third-party platforms directly to sales orders, inventory, and accounting for omni-channel commerce.','Native webshop on Frappe Cloud plans',False),
    (7,'Sales','Subscription & Recurring Revenue','Subscription Plans, Auto-Renewal, Proration, Dunning, MRR Dashboard','Manages subscription-based revenue with automatic invoice generation, proration for mid-cycle changes, and MRR/ARR dashboards.','Ideal for SaaS & maintenance contracts',True),
    (8,'Sales','Point of Sale (POS) System','Offline POS Mode, Multi-Payment Tender, Shift Management, Receipt Print','Provides a full-featured POS terminal with offline capability, integrated inventory updates, and end-of-day shift reconciliation.','Offline PWA - works without internet',True),
    (9,'Sales','Sales Commission Engine','Rule-Based Commission (% / Flat), Product-Level Rates, Payout Report','Calculates and tracks sales commissions based on configurable rules per product or representative integrated with payroll.','Eliminates manual commission spreadsheets',False),
    (10,'Marketing','Marketing Automation & Drip Campaigns','Trigger-Based Emails, Workflow Sequences, A/B Testing, Engagement Scoring','Automates multi-step marketing workflows with trigger-based email sequences, A/B testing, and engagement scoring for leads.','Frappe Cloud premium app required',True),
    (11,'Marketing','Social Media & Multi-Channel Campaigns','Social Post Scheduling, Campaign Attribution, UTM Tracking, ROI Dashboard','Manages and schedules social media campaigns with UTM-based attribution tracking and a unified ROI dashboard.','Integration with Meta & Google Ads',True),
    (12,'Customer Service','Advanced SLA with Escalation Workflows','Multi-Tier SLA, Auto-Escalation to Manager, Real-Time Breach Dashboard','Enforces multi-tier SLA policies with automatic escalation to senior staff upon breach and a real-time compliance dashboard.','Critical for enterprise support teams',False),
    (13,'Customer Service','Knowledge Base & Help Centre','Article Management, Category Tree, Search, Public/Internal Access Control','Provides an integrated knowledge base for self-service issue resolution with public and internal article access control.','Reduces repeat support ticket volume',False),
    (14,'Customer Service','Omni-Channel Support (Email/Chat/Portal)','Email-to-Ticket, Live Chat Widget, Customer Portal, Unified Inbox','Consolidates customer support across email, live chat, and web portal into a single unified agent inbox.','Frappe Helpdesk premium app',True),
    (15,'Customer Service','Customer Health Score & Retention Dashboard','Usage Metrics, Renewal Risk Score, Churn Prediction, CSM Dashboard','Tracks customer health scores based on engagement and renewal risk to enable proactive retention by customer success managers.','AI-assisted churn prediction available',True),
    (16,'Finance','Multi-Company Consolidated Financials','Shared COA, Inter-Company Eliminations, Consolidated P&L & Balance Sheet','Manages multiple legal entities with automated inter-company transaction elimination and consolidated group financial statements.','Group consolidation without extra ERP',True),
    (17,'Finance','Multi-Currency & Forex Revaluation','Real-Time Rates, Forex Gain/Loss, Revaluation Journals, Hedging Tracking','Handles multi-currency transactions with automatic forex gain/loss calculation and period-end currency revaluation journals.','Exchange rates via Open Exchange Rates API',False),
    (18,'Finance','Budgeting & Budget Control','Cost-Centre Budgets, Monthly Distribution, Over-Budget Alerts, Variance Report','Enables financial planning through cost-centre budget creation with real-time variance reporting and over-budget approval workflows.','Custom monthly distribution supported',False),
    (19,'Finance','Deferred Revenue & Expense Recognition','Deferred Revenue Schedule, Auto-Recognition Journals, ASC 606 / IFRS 15','Automates recognition of deferred revenue and prepaid expenses over defined schedules for accounting standards compliance.','Essential for subscription businesses',True),
    (20,'Finance','Frappe Payments - Gateway & Bank Feed','Razorpay, Stripe, PayPal, Bank Feed Auto-Import, Payment Link, UPI (India)','Frappe Payments integrates payment gateways and bank feeds for automated reconciliation and digital payment link generation.','Frappe Cloud exclusive premium app',True),
    (21,'Finance','Advanced Tax Automation (e-Invoice / ZATCA)','Saudi ZATCA, UAE VAT, e-Invoice IRN Generation, QR Code Compliance','Handles advanced tax automation for Middle East and Asian compliance regimes including Saudi ZATCA and UAE VAT e-invoicing.','Extends India-only free tier to global compliance',True),
    (22,'Purchase','Supplier Self-Service Portal','Online PO Acknowledgement, Invoice Submission, Compliance Docs Upload','Gives suppliers a portal to view and acknowledge POs, submit invoices, and upload compliance documents reducing procurement workload.','Significantly reduces procurement email volume',True),
    (23,'Purchase','Blanket Purchase Orders & Contracts','Contract Value/Qty Limits, Release Orders, Expiry Alerts, Spend vs Contract','Supports long-term procurement contracts with release orders issued against a blanket PO with consumed quantity tracking.','Critical for manufacturing procurement',False),
    (24,'Purchase','Procurement Analytics Dashboard','Spend by Supplier/Category, PO Cycle Time, Savings Tracking, Compliance Rate','Provides real-time procurement analytics with spend categorisation, supplier performance KPIs, and cycle time analysis.','Drill-down to source PO documents',False),
    (25,'Purchase','3-Way Invoice Matching with AI Validation','AI-Assisted PO-GRN-Invoice Match, Tolerance Rules, Exception Flagging','Extends standard 3-way matching with AI-assisted validation that flags exceptions and applies tolerance rules automatically.','Reduces manual invoice review effort',True),
    (26,'Inventory','Advanced Warehouse Management (WMS)','Bin Locations, Putaway Rules, Pick Strategies, Barcode Scanning, Stock Ageing','Extends basic inventory with bin-level storage locations, rule-based putaway and picking, and barcode scanning operations.','Enterprise WMS in paid tier',True),
    (27,'Inventory','Quality Inspection & QC Workflows','Inspection Templates, AQL Sampling, Pass/Fail Gates, Batch Hold, QC Dashboard','Enforces quality inspection gates at goods receipt, in-process, and pre-dispatch stages with configurable acceptance criteria.','Supports ISO and GMP compliance',True),
    (28,'Inventory','Demand Forecasting & Replenishment Planning','Historical Trend Analysis, Seasonal Adjustment, Safety Stock Optimisation, Reorder Alerts','Uses historical sales data and seasonal patterns to generate demand forecasts and optimise reorder quantities automatically.','Reduces excess stock and stockouts',True),
    (29,'Inventory','Landed Cost Automation','Auto-Allocation of Freight/Customs/Insurance, Multi-Currency, Cost Revaluation','Automatically distributes additional procurement costs to item valuations using configurable allocation bases for cost accuracy.','Critical for import-heavy businesses',False),
    (30,'Human Resources','Frappe HR - Advanced HRMS','Performance Management (KRA/KPI), Skills Matrix, Employee Self-Service Mobile App','Frappe HR extends ERPNext HR with performance management, skills-based succession planning, and a mobile self-service app.','Standalone premium HRMS on Frappe Cloud',True),
    (31,'Human Resources','Learning Management System (LMS)','Course Builder, Video/Quiz Content, Completion Tracking, Digital Certificate','Provides an integrated LMS for creating and delivering employee training with completion tracking and certificate issuance.','Eliminates need for separate training platform',True),
    (32,'Human Resources','Recruitment & Applicant Tracking (ATS)','Job Posting, Applicant Pipeline, Interview Scheduling, Offer Letter Generation','Manages the full recruitment lifecycle from job requisition and applicant tracking through offer management and onboarding trigger.','Careers portal on ERPNext website',False),
    (33,'Manufacturing','Advanced MRP & Capacity Planning','MRP Run, Demand Forecasting Integration, Capacity Planning, Sub-Contracting Management','Executes Material Requirements Planning based on sales forecasts considering machine and labour capacity for optimised production plans.','MRP with capacity constraint - paid enterprise feature',True),
    (34,'Manufacturing','Shop Floor Control & OEE Dashboard','Operation Routing, Work Centre Utilisation, Job Card Tracking, Downtime Log','Tracks production at shop floor level with real-time work centre utilisation, job card progress, and OEE monitoring.','OEE dashboards support lean manufacturing',True),
    (35,'Asset Management','Asset Insurance & Depreciation Variance Tracking','Insurance Policy Linkage, Renewal Alerts, Insured Value, Depreciation Variance Report','Extends fixed asset management with insurance policy tracking, renewal reminders, and automated depreciation variance reporting.','Reduces asset compliance exposure',False),
    (36,'Project Management','Advanced Project Management','Resource Allocation, Time & Cost Budgets, Billing from Timesheets, Project Analytics','Manages resource allocation, time tracking, and cost budgets with direct billing from approved timesheets and project-level analytics.','Ideal for professional services firms',True),
    (37,'Website & E-Commerce','Frappe Commerce - Advanced E-Commerce','Product Variants, Cart Abandonment Recovery, Coupon Engine, SEO Toolkit, Review System','Full-featured e-commerce with product variants, automated cart abandonment recovery, discount engine, and SEO tools built-in.','Frappe Cloud e-commerce premium app',True),
]

START = 6
for i, row in enumerate(free_rows):
    r = START + i
    ws.row_dimensions[r].height = 55
    sno, cat, feat, sub, desc, rem, uniq = row
    bg = YLW if uniq else CAT.get(cat, 'FFFFFF')
    for ci, val in enumerate([sno, cat, feat, sub, desc, rem], 1):
        c = ws.cell(row=r, column=ci, value=val)
        c.font = fnt(size=11)
        c.fill = fill(bg)
        c.alignment = aln()
        c.border = border(right_thick=(ci == 6))

for i, row in enumerate(paid_rows):
    r = START + i
    sno, cat, feat, sub, desc, rem, uniq = row
    bg = YLW if uniq else CAT.get(cat, 'FFFFFF')
    for ci, val in enumerate([sno, cat, feat, sub, desc, rem], 7):
        c = ws.cell(row=r, column=ci, value=val)
        c.font = fnt(size=11)
        c.fill = fill(bg)
        c.alignment = aln()
        c.border = border()

# Legend row
LR = START + len(free_rows)
ws.row_dimensions[LR].height = 22
ws.merge_cells(f'A{LR}:L{LR}')
c = ws[f'A{LR}']
c.value = "Legend:   Yellow Cells = Unique / Technically Distinctive / Business-Friendly / Marketing Feature   |   All features verified against ERPNext v15 documentation as of June 2026"
c.font = Font(name='Arial', size=10, italic=True, color='595959')
c.fill = fill('F2F2F2'); c.alignment = aln(wrap=False); c.border = border()

ws.freeze_panes = 'A6'
ws.auto_filter.ref = f'A5:L{LR - 1}'

# Print setup
ws.page_setup.orientation = 'landscape'
ws.page_setup.fitToWidth = 1
ws.page_setup.fitToPage = True

wb.save('d:/AI-ML/FastApi/kk.xlsx')
print(f"Saved: {len(free_rows)} free rows, {len(paid_rows)} paid rows, total {LR} rows")
