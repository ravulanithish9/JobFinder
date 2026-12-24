
import streamlit as st
import pandas as pd
import re
from datetime import datetime, timedelta, timezone
from urllib.parse import quote_plus

# =========================================================
# JOBFINDER - FOUNDATION VERSION
# Real job APIs will be connected in a later development step.
# =========================================================

st.set_page_config(
    page_title="JobFinder",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------
# APPLICATION CONFIGURATION
# -------------------------

st.markdown("""
<style>
    .main {
        background-color: #f7f9fc;
    }
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    .job-card {
        background: white;
        border: 1px solid #e5eaf1;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 15px;
    }
    .muted {
        color: #64748b;
        font-size: 13px;
    }
    .small-label {
        color: #475569;
        font-size: 12px;
        font-weight: 600;
        text-transform: uppercase;
    }
</style>
""", unsafe_allow_html=True)

st.title("🔎 JobFinder")
st.caption("Find opportunities. Verify the source. Apply through the right channel.")

st.info(
    "DEMO VERSION: The listings below are illustrative sample records, "
    "not live vacancies. Real job-source integrations will be added later."
)

# -------------------------
# JOB CATEGORIES AND FILTERS
# -------------------------

JOB_TITLES = {
    "Engineering": [
        "Manufacturing Engineer",
        "Mechanical Engineer",
        "Design Engineer",
        "Quality Engineer",
        "Process Engineer",
        "Production Engineer",
        "Electrical Engineer",
        "Project Engineer"
    ],
    "Data & Analytics": [
        "Data Analyst",
        "Business Analyst",
        "Business Intelligence Analyst",
        "Power BI Developer",
        "Data Engineer",
        "MIS Analyst"
    ],
    "Information Technology": [
        "Software Engineer",
        "Python Developer",
        "Java Developer",
        "Cloud Engineer",
        "DevOps Engineer",
        "IT Support Engineer"
    ],
    "Operations": [
        "Operations Analyst",
        "Operations Manager",
        "Supply Chain Analyst",
        "Production Planner",
        "Procurement Specialist",
        "Logistics Analyst"
    ],
    "Management": [
        "Project Manager",
        "Program Manager",
        "Product Manager",
        "Business Development Manager"
    ]
}

LOCATIONS = [
    "Hyderabad",
    "Bengaluru",
    "Chennai",
    "Pune",
    "Mumbai",
    "Delhi NCR",
    "Noida",
    "Gurugram",
    "Coimbatore",
    "Ahmedabad",
    "Remote",
    "Other"
]

JOB_SOURCES = [
    "LinkedIn",
    "Naukri",
    "Indeed",
    "Foundit",
    "Shine",
    "Company Career Pages",
    "Jooble"
]

# -------------------------
# JOB DATA STRUCTURE
# -------------------------
#
# Each job record keeps these concepts separate:
#
# 1. Discovery:
#    Where JobFinder found the job.
#
# 2. Application destination:
#    Where the candidate should apply.
#
# 3. Verification:
#    What has actually been checked.
#
# 4. Employer preference evidence:
#    Whether the employer explicitly instructed candidates
#    to use a particular application channel.
#
# -------------------------

def make_job(
    job_id,
    title,
    category,
    company,
    location,
    discovered_from,
    source_url,
    application_url,
    application_channel,
    destination_type,
    posted_days_ago,
    description,
    employer_verified,
    application_link_verified,
    job_status,
    preference_evidence="",
    employer_career_url="",
    status_checked_at=None
):
    posted_date = (
        datetime.now(timezone.utc) - timedelta(days=posted_days_ago)
    ).date()

    return {
        "job_id": job_id,
        "title": title,
        "category": category,
        "company": company,
        "location": location,
        "discovered_from": discovered_from,
        "source_url": source_url,
        "application_url": application_url,
        "application_channel": application_channel,
        "destination_type": destination_type,
        "posted_date": posted_date,
        "description": description,
        "employer_verified": employer_verified,
        "application_link_verified": application_link_verified,
        "job_status": job_status,
        "preference_evidence": preference_evidence,
        "employer_career_url": employer_career_url,
        "status_checked_at": status_checked_at
    }


# -------------------------
# ILLUSTRATIVE SAMPLE DATA
# -------------------------

jobs = [
    make_job(
        "DEMO-001",
        "Manufacturing Engineer",
        "Engineering",
        "Example Energy Ltd.",
        "Hyderabad",
        "LinkedIn",
        "https://www.linkedin.com/jobs/",
        "https://careers.example.com/jobs/DEMO-001",
        "Company careers page",
        "employer_direct",
        1,
        "Support manufacturing processes, production improvement and engineering operations.",
        True,
        True,
        "Active",
        "The vacancy is listed on the illustrative employer careers page.",
        "https://careers.example.com",
        "Demo status check"
    ),
    make_job(
        "DEMO-002",
        "Data Analyst",
        "Data & Analytics",
        "Example Technologies Ltd.",
        "Bengaluru",
        "Naukri",
        "https://www.naukri.com/",
        "https://apply.example.com/jobs/DEMO-002",
        "Employer-authorized recruitment portal",
        "employer_authorized_ats",
        2,
        "Analyze business data, prepare dashboards and support decision-making.",
        True,
        True,
        "Active",
        "Illustrative record: employer-authorized application portal.",
        "",
        "Demo status check"
    ),
    make_job(
        "DEMO-003",
        "Quality Engineer",
        "Engineering",
        "Example Aerospace Ltd.",
        "Chennai",
        "Indeed",
        "https://www.indeed.com/",
        "https://www.linkedin.com/jobs/",
        "LinkedIn",
        "employer_directed_portal",
        3,
        "Support quality systems, inspections and manufacturing compliance.",
        True,
        True,
        "Active",
        "Illustrative employer instruction directs candidates to LinkedIn.",
        "",
        "Demo status check"
    ),
    make_job(
        "DEMO-004",
        "Operations Analyst",
        "Operations",
        "Example Supply Chain Ltd.",
        "Pune",
        "Foundit",
        "https://www.foundit.in/",
        "https://www.foundit.in/",
        "Foundit",
        "original_listing",
        5,
        "Monitor operational performance, reporting and process efficiency.",
        False,
        False,
        "Not independently verified",
        "",
        "",
        None
    ),
    make_job(
        "DEMO-005",
        "Power BI Developer",
        "Data & Analytics",
        "Example Digital Ltd.",
        "Hyderabad",
        "Company Career Pages",
        "https://careers.example.com",
        "https://careers.example.com/jobs/DEMO-005",
        "Company careers page",
        "employer_direct",
        0,
        "Develop dashboards, data models and business intelligence reports.",
        True,
        True,
        "Active",
        "The vacancy and application link are shown on the illustrative careers page.",
        "https://careers.example.com",
        "Demo status check"
    ),
    make_job(
        "DEMO-006",
        "Production Planner",
        "Operations",
        "Example Manufacturing Ltd.",
        "Coimbatore",
        "Jooble",
        "https://in.jooble.org/",
        "https://in.jooble.org/",
        "Jooble listing",
        "aggregator",
        7,
        "Coordinate production schedules, capacity and material planning.",
        False,
        False,
        "Not independently verified",
        "",
        "",
        None
    ),
    make_job(
        "DEMO-007",
        "Mechanical Engineer",
        "Engineering",
        "Example Industrial Ltd.",
        "Bengaluru",
        "Shine",
        "https://www.shine.com/",
        "https://www.shine.com/",
        "Shine",
        "original_listing",
        10,
        "Support mechanical engineering design and technical documentation.",
        False,
        False,
        "Not independently verified",
        "",
        "",
        None
    ),
    make_job(
        "DEMO-008",
        "Project Manager",
        "Management",
        "Example Projects Ltd.",
        "Mumbai",
        "LinkedIn",
        "https://www.linkedin.com/jobs/",
        "https://careers.example.com/jobs/DEMO-008",
        "Company careers page",
        "employer_direct",
        15,
        "Coordinate project delivery, stakeholders and operational targets.",
        True,
        True,
        "Active",
        "The vacancy is listed on the illustrative employer careers page.",
        "https://careers.example.com",
        "Demo status check"
    )
]

# -------------------------
# APPLICATION DESTINATION
# PRIORITY ENGINE
# -------------------------

DESTINATION_PRIORITY = {
    "employer_directed_portal": 1,
    "employer_direct": 2,
    "employer_authorized_ats": 3,
    "original_listing": 4,
    "aggregator": 5
}

DESTINATION_LABELS = {
    "employer_directed_portal": "Employer-directed application channel",
    "employer_direct": "Official employer careers page",
    "employer_authorized_ats": "Employer-authorized recruitment portal",
    "original_listing": "Original job listing",
    "aggregator": "Aggregator listing"
}


def application_priority(job):
    """
    Ranking rules:
    1. Explicit employer instruction takes priority.
    2. Official employer careers page is the default preferred route.
    3. Employer-authorized ATS comes next.
    4. Original job portal listing is the fallback.
    5. Aggregator listing is the last fallback.

    A ranking does not itself prove employer preference.
    """

    destination_type = job.get("destination_type", "aggregator")

    # A channel is ranked as employer-directed only when
    # supporting evidence has been supplied.
    if (
        destination_type == "employer_directed_portal"
        and job.get("preference_evidence")
    ):
        return 1

    if destination_type == "employer_direct":
        return 2

    if destination_type == "employer_authorized_ats":
        return 3

    if destination_type == "original_listing":
        return 4

    return 5


def destination_label(job):
    return DESTINATION_LABELS.get(
        job.get("destination_type"),
        "Application destination not classified"
    )


def destination_explanation(job):
    destination_type = job.get("destination_type")

    if (
        destination_type == "employer_directed_portal"
        and job.get("preference_evidence")
    ):
        return "Employer instruction recorded: " + job["preference_evidence"]

    if destination_type == "employer_direct":
        return (
            "Official employer careers page identified. "
            "This is JobFinder's preferred default, not proof of an exclusive preference."
        )

    if destination_type == "employer_authorized_ats":
        return "Employer-authorized recruitment destination recorded."

    if destination_type == "original_listing":
        return (
            "No verified employer-direct destination is available. "
            "The original listing is shown as a fallback."
        )

    return (
        "Aggregator listing only. The employer application destination "
        "has not yet been verified."
    )


# -------------------------
# DUPLICATE DETECTION
# -------------------------

def normalize_text(value):
    value = str(value or "").lower().strip()
    value = re.sub(r"[^a-z0-9]+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def deduplicate_jobs(job_records):
    """
    Prefer a stable job ID.
    If IDs differ, use normalized employer + title + location.
    """

    unique = {}

    for job in job_records:
        job_id = normalize_text(job.get("job_id"))

        if job_id:
            key = ("id", job_id)
        else:
            key = (
                "details",
                normalize_text(job.get("company")),
                normalize_text(job.get("title")),
                normalize_text(job.get("location"))
            )

        if key not in unique:
            unique[key] = job
        else:
            existing = unique[key]

            # Keep the record with the better application destination.
            if application_priority(job) < application_priority(existing):
                unique[key] = job

    return list(unique.values())


# -------------------------
# FILTER SIDEBAR
# -------------------------

st.sidebar.header("Find Jobs")

selected_category = st.sidebar.selectbox(
    "Job Category",
    ["All Categories"] + list(JOB_TITLES.keys())
)

if selected_category == "All Categories":
    available_titles = sorted(
        {title for titles in JOB_TITLES.values() for title in titles}
    )
else:
    available_titles = JOB_TITLES[selected_category]

selected_titles = st.sidebar.multiselect(
    "Job Titles",
    available_titles,
    default=[]
)

selected_locations = st.sidebar.multiselect(
    "Locations",
    LOCATIONS,
    default=[]
)

selected_sources = st.sidebar.multiselect(
    "Job Portals / Sources",
    JOB_SOURCES,
    default=[]
)

date_filter = st.sidebar.selectbox(
    "Date Posted",
    ["Any time", "Last 24 hours", "Last 7 days", "Last 14 days", "Last 30 days"]
)

st.sidebar.divider()

verified_only = st.sidebar.checkbox(
    "Show employer-verified jobs only",
    value=False
)

verified_link_only = st.sidebar.checkbox(
    "Show verified application links only",
    value=False
)

# -------------------------
# APPLY FILTERS
# -------------------------

all_jobs = deduplicate_jobs(jobs)
filtered_jobs = []

today = datetime.now(timezone.utc).date()

date_limits = {
    "Last 24 hours": 1,
    "Last 7 days": 7,
    "Last 14 days": 14,
    "Last 30 days": 30
}

for job in all_jobs:

    if selected_category != "All Categories":
        if job["category"] != selected_category:
            continue

    if selected_titles and job["title"] not in selected_titles:
        continue

    if selected_locations and job["location"] not in selected_locations:
        continue

    if selected_sources and job["discovered_from"] not in selected_sources:
        continue

    if date_filter in date_limits:
        days = (today - job["posted_date"]).days
        if days > date_limits[date_filter]:
            continue

    if verified_only and not job["employer_verified"]:
        continue

    if verified_link_only and not job["application_link_verified"]:
        continue

    filtered_jobs.append(job)

# -------------------------
# SORT RESULTS
# -------------------------

filtered_jobs.sort(
    key=lambda job: (
        application_priority(job),
        -((today - job["posted_date"]).days)
    )
)

# -------------------------
# RESULTS SUMMARY
# -------------------------

st.subheader("Job Search Results")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Jobs Found", len(filtered_jobs))
col2.metric(
    "Employer Verified",
    sum(1 for j in filtered_jobs if j["employer_verified"])
)
col3.metric(
    "Verified Application Links",
    sum(1 for j in filtered_jobs if j["application_link_verified"])
)
col4.metric(
    "Application Routes",
    len(set(j["application_channel"] for j in filtered_jobs))
)

st.caption(
    "Results are ranked by application-channel evidence and destination type. "
    "The ranking does not automatically establish employer preference."
)

st.divider()

# -------------------------
# DISPLAY JOB CARDS
# -------------------------

if not filtered_jobs:
    st.warning(
        "No matching sample jobs found. Try changing your filters."
    )

for job in filtered_jobs:

    days_old = (today - job["posted_date"]).days

    if days_old == 0:
        posted_text = "Posted today"
    elif days_old == 1:
        posted_text = "Posted 1 day ago"
    else:
        posted_text = f"Posted {days_old} days ago"

    priority = application_priority(job)

    with st.container(border=True):

        st.markdown(f"### {job['title']}")
        st.markdown(f"**{job['company']}** · {job['location']}")

        info1, info2, info3 = st.columns(3)

        info1.caption(f"Discovery source: {job['discovered_from']}")
        info2.caption(posted_text)
        info3.caption(f"Application route: Priority {priority}")

        st.write(job["description"])

        st.markdown("**Application destination**")
        st.write(destination_label(job))

        if job["application_link_verified"]:
            st.success("Application link verified")
        else:
            st.warning("Application link not independently verified")

        if job["employer_verified"]:
            st.success("Employer identity verified")
        else:
            st.warning("Employer identity not independently verified")

        if job["job_status"] == "Active":
            st.success("Vacancy status checked: Active")
        else:
            st.warning("Vacancy status: Not independently verified")

        st.caption(destination_explanation(job))

        if job["preference_evidence"]:
            st.caption(
                "Evidence: " + job["preference_evidence"]
            )

        button_col1, button_col2 = st.columns(2)

        with button_col1:
            if job["application_url"]:
                st.link_button(
                    "Open application destination",
                    job["application_url"],
                    use_container_width=True
                )
            else:
                st.button(
                    "Application link unavailable",
                    disabled=True,
                    use_container_width=True,
                    key=f"no_application_{job['job_id']}"
                )

        with button_col2:
            if job["source_url"]:
                st.link_button(
                    "View discovery source",
                    job["source_url"],
                    use_container_width=True
                )

        st.caption(
            f"Job ID: {job['job_id']} · "
            f"Last status check: {job['status_checked_at'] or 'Not checked'}"
        )

# -------------------------
# FOOTER
# -------------------------

st.divider()

st.markdown("""
**JobFinder development status**

- Job data structure: Implemented
- Application destination ranking: Implemented
- Evidence-based employer preference: Implemented
- Duplicate detection: Implemented
- Live job integrations: Not connected yet
- Automatic vacancy-status verification: Not connected yet
""")

st.caption(
    "JobFinder is designed to distinguish where a job was discovered "
    "from where the employer directs candidates to apply."
)
