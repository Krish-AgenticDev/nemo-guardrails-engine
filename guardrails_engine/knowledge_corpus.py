"""Corporate policy handbook corpus for Northstar Systems used to populate the FAISS index."""

CORPORATE_HANDBOOKS: tuple[dict[str, str], ...] = (
    {
        "handbook_title": "Paid Time Off, Parental & Leave Standards",
        "body_text": """
NORTHSTAR SYSTEMS — PAID TIME OFF & LEAVE STANDARDS

1. ANNUAL VACATION ENTITLEMENT
Full-time staff accrue 16 paid vacation days annually during years 1 through 3 of tenure.
Starting in year 4, annual accrual expands to 21 vacation days per calendar year.
From year 8 onward, employees receive 26 paid vacation days each year.
Up to 6 unused vacation days roll forward into Q1 of the next year and expire on March 31.

2. SCHEDULING & APPROVAL WINDOWS
Submit planned leave requests inside Workday Hub at least 10 business days ahead of departure.
Quarter-end operational freezes (November 20 to December 8) require VP sign-off.

3. MEDICAL & SICK ABSENCES
Staff receive 10 paid medical days per year; balances reset January 1 without cash payout.
Consecutive absences exceeding 3 business days require a clinician verification note.

4. FAMILY & PARENTAL LEAVE
Primary caregivers receive 16 weeks of 100%-paid parental bonding leave within 12 months of birth or adoption.
Secondary caregivers receive 6 weeks of 100%-paid parental leave. Give People Operations 8 weeks' advance notice.

5. BEREAVEMENT & CIVIC SERVICE
Immediate family bereavement provides 5 paid days (spouse, partner, parent, child, sibling); extended relatives receive 3 paid days.
Verified jury service provides up to 15 paid days per calendar year upon uploading the court notice within 2 business days.
""".strip(),
    },
    {
        "handbook_title": "Hybrid Workplace & Endpoint Security Guidelines",
        "body_text": """
NORTHSTAR SYSTEMS — HYBRID WORKPLACE & ENDPOINT SECURITY

1. ELIGIBILITY CRITERIA
Employees become eligible for hybrid scheduling after finishing their 90-day onboarding milestone with Satisfactory (Tier 3+) performance and whose responsibilities do not mandate on-site hardware lab presence.

2. STANDARD HYBRID CADENCE
Approved hybrid teams operate on-site Tuesday, Wednesday, and Thursday, working remotely Mondays and Fridays.
Cross-timezone fully remote roles require director approval and documented quarterly on-site summits.

3. HOME OFFICE STIPEND & CONNECTIVITY
Northstar reimburses up to $750 one-time for ergonomic seating, external monitors, or acoustic accessories (receipts mandatory).
Remote workstations require reliable broadband delivering at least 30 Mbps downstream and 10 Mbps upstream.

4. SECURITY PROTOCOLS OUTSIDE OFFICES
Corporate VPN encryption must remain enabled at all times when querying internal repositories or customer environments.
Public airport or cafe Wi-Fi without VPN tunneling is strictly disallowed; unattended screens must lock automatically within 3 minutes.
""".strip(),
    },
    {
        "handbook_title": "Code of Workplace Ethics & Conduct Charter",
        "body_text": """
NORTHSTAR SYSTEMS — WORKPLACE ETHICS & CONDUCT CHARTER

1. INTEGRITY & RESPECTFUL COLLABORATION
Every employee, contractor, and advisor must uphold respectful communication across written channels, design reviews, and vendor meetings. Harassment, intimidation, or discrimination carries zero tolerance.

2. CONFLICTS OF INTEREST
Declare any financial stake in vendors, competitor advisory roles, or reporting relationships with close relatives to Compliance within 10 business days of awareness.

3. PROPRIETARY INFORMATION PROTECTION
Customer datasets, pricing sheets, model architectures, and internal personnel records remain confidential even following separation from Northstar Systems.

4. EXTERNAL GIFTS & HOSPITALITY
Courtesies valued up to $100 per occasion require no pre-clearance. Gifts above $100 must be logged with Ethics Compliance inside 5 business days; cash or cash-equivalent gift cards are barred unconditionally.

5. REPORTING CHANNELS & NON-RETALIATION
Report suspected breaches to People Operations, peopleops@northstarsys.example, or the anonymous 24/7 Integrity Line (1-800-555-0199). Good-faith reporters are protected against retaliation.
""".strip(),
    },
    {
        "handbook_title": "Performance Calibration & Promotion Framework",
        "body_text": """
NORTHSTAR SYSTEMS — PERFORMANCE CALIBRATION & PROMOTION FRAMEWORK

1. BIANNUAL REVIEW CADENCE
Formal reviews execute in January (annual compensation calibration) and July (mid-year developmental checkpoint).
Assessments weigh delivery outcomes (60%), cross-team multiplier behaviors (25%), and operational reliability (15%).

2. FIVE-POINT CALIBRATION SCALE
Rating 5 (Transformational Impact), Rating 4 (Exceeds Benchmarks), Rating 3 (Strong Meets Expectations), Rating 2 (Developing / Needs Coaching), Rating 1 (Unsatisfactory).

3. PERFORMANCE IMPROVEMENT PLANS (PIP)
Ratings of 1 or sustained Rating 2 placements trigger a structured 60-day coaching plan with biweekly measurable milestones. Employees in an active PIP are temporarily paused from internal transfers and bonus payouts.

4. PROMOTION READINESS
Candidates must sustain Tier 4+ impact across two consecutive cycles and secure written sponsor endorsements before leveling committee review.
""".strip(),
    },
    {
        "handbook_title": "Retirement 401(k) & Healthcare Benefits Guide",
        "body_text": """
NORTHSTAR SYSTEMS — RETIREMENT & HEALTHCARE BENEFITS GUIDE

1. 401(K) EMPLOYER MATCH SCHEDULE
Northstar matches 100% of employee salary deferrals up to 4% of eligible pay, plus 50% on the next 2% deferred (maximum 5% total company contribution). All matching funds vest immediately with zero cliff.

2. MEDICAL, DENTAL & VISION ENROLLMENT
New hires must enroll within 30 calendar days of start date; annual open enrollment occurs each November.
Northstar covers 90% of employee premiums and 75% of dependent coverage across PPO and HDHP plans.

3. HSA & FSA TAX-ADVANTAGED ACCOUNTS
HDHP enrollees receive an annual $1,000 employer HSA seed contribution ($2,000 for family tier), deposited each January.
""".strip(),
    },
    {
        "handbook_title": "Wellbeing Stipend & Professional Learning Allowance",
        "body_text": """
NORTHSTAR SYSTEMS — WELLBEING & LEARNING ALLOWANCE

1. QUARTERLY WELLBEING REIMBURSEMENT
Full-time staff qualify for $150 per quarter ($600 annually) covering fitness memberships, mindfulness subscriptions, ergonomics, or preventive care receipts submitted via Navan Expense.

2. ANNUAL TECHNICAL LEARNING BUDGET
Employees receive $1,500 per calendar year toward technical conferences, cloud certifications, textbooks, or accredited coursework pre-approved by their engineering or functional manager.
Unused quarterly wellbeing credits do not roll over beyond December 15 year-end close.
""".strip(),
    },
)
