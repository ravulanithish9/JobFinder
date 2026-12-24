
import streamlit as st
import pandas as pd
from urllib.parse import quote

st.set_page_config(
    page_title="JobFinder",
    page_icon="💼",
    layout="wide"
)

# -------------------------------
# JOBFINDER DATA
# -------------------------------

CATEGORIES = {
    "Data & Analytics": [
        "Data Analyst",
        "Business Analyst",
        "Data Scientist",
        "BI Analyst",
        "Data Engineer"
    ],
    "Operations": [
        "Operations Analyst",
        "Operations Manager",
        "Production Planner",
        "Supply Chain Analyst",
        "Process Improvement Engineer"
    ],
    "Engineering & Technology": [
        "Software Engineer",
        "Python Developer",
        "Frontend Developer",
        "Mechanical Engineer",
        "Manufacturing Engineer",
        "Quality Engineer"
    ],
    "Business & Finance": [
        "Financial Analyst",
        "Accountant",
        "Finance Manager",
        "Project Manager"
    ],
    "Human Resources": [
        "HR Executive",
        "HR Manager",
        "Talent Acquisition Specialist"
    ],
    "Sales & Marketing": [
        "Sales Executive",
        "Marketing Specialist",
        "Digital Marketing Manager"
    ],
    "Design & Creative": [
        "UI Designer",
        "UX Designer",
        "Graphic Designer"
    ],
    "Customer Support": [
        "Customer Support Associate",
        "Customer Success Manager"
    ]
}

LOCATIONS = [
    "Hyderabad, Telangana",
    "Bengaluru, Karnataka",
    "Chennai, Tamil Nadu",
    "Mumbai, Maharashtra",
    "Pune, Maharashtra",
    "Delhi, India",
    "Gurugram, Haryana",
    "Noida, Uttar Pradesh",
    "Kolkata, West Bengal",
    "Ahmedabad, Gujarat",
    "Remote",
    "India - Multiple Locations"
]

PORTALS = [
    "LinkedIn",
    "Naukri",
    "Indeed",
    "Foundit",
    "Glassdoor",
    "Shine",
    "Wellfound",
    "Company Websites"
]

# -------------------------------
# SAMPLE JOB LISTINGS
# -------------------------------

JOBS = [
    {
        "title": "Data Analyst",
        "company": "Northstar Technologies",
        "location": "Hyderabad, Telangana",
        "category": "Data & Analytics",
        "source": "LinkedIn",
        "days_ago": 1,
        "description": "Analyze business data and build performance dashboards."
    },
    {
        "title": "Operations Analyst",
        "company": "Apex Manufacturing",
        "location": "Pune, Maharashtra",
        "category": "Operations",
        "source": "Naukri",
        "days_ago": 2,
        "description": "Monitor operational KPIs and identify improvement opportunities."
    },
    {
        "title": "Python Developer",
        "company": "BrightLoop Systems",
        "location": "Bengaluru, Karnataka",
        "category": "Engineering & Technology",
        "source": "Indeed",
        "days_ago": 0,
        "description": "Develop Python applications and backend services."
    },
    {
        "title": "Business Analyst",
        "company": "Meridian Consulting",
        "location": "Mumbai, Maharashtra",
        "category": "Business & Finance",
        "source": "Glassdoor",
        "days_ago": 5,
        "description": "Analyze business requirements and prepare reports."
    },
    {
        "title": "Manufacturing Engineer",
        "company": "AeroMotion Industries",
        "location": "Hyderabad, Telangana",
        "category": "Engineering & Technology",
        "source": "Foundit",
        "days_ago": 10,
        "description": "Support manufacturing engineering and process improvement."
    },
    {
        "title": "Financial Analyst",
        "company": "Cedar Financial Group",
        "location": "Chennai, Tamil Nadu",
        "category": "Business & Finance",
        "source": "Naukri",
        "days_ago": 20,
        "description": "Analyze financial performance and prepare forecasts."
    },
    {
        "title": "HR Executive",
        "company": "PeopleFirst Solutions",
        "location": "Delhi, India",
        "category": "Human Resources",
        "source": "Shine",
        "days_ago": 3,
        "description": "Coordinate recruitment and employee operations."
    },
    {
        "title": "UI Designer",
        "company": "PixelWorks",
        "location": "Remote",
        "category": "Design & Creative",
        "source": "Wellfound",
        "days_ago": 7,
        "description": "Design intuitive user interfaces for digital products."
    }
]


def make_search_url(source, title, location):
    """Create a portal search link for a demo listing."""
    query = quote(f"{title} {location}")

    if source == "LinkedIn":
        return f"https://www.linkedin.com/jobs/search/?keywords={quote(title)}&location={quote(location)}"

    if source == "Naukri":
        return f"https://www.naukri.com/{quote(title.lower().replace(' ', '-'))}-jobs"

    if source == "Indeed":
        return f"https://in.indeed.com/jobs?q={quote(title)}&l={quote(location)}"

    if source == "Foundit":
        return f"https://www.foundit.in/srp/results?query={quote(title)}&locations={quote(location)}"

    if source == "Glassdoor":
        return f"https://www.glassdoor.co.in/Job/jobs.htm?sc.keyword={quote(title)}"

    if source == "Shine":
        return f"https://www.shine.com/job-search/{quote(title.lower().replace(' ', '-'))}-jobs"

    if source == "Wellfound":
        return f"https://wellfound.com/role/{quote(title.lower().replace(' ', '-'))}"

    return f"https://www.google.com/search?q={query}+careers"


# -------------------------------
# CUSTOM STYLING
# -------------------------------

st.markdown("""
<style>
.stApp {
    background-color: #f6f8fc;
}
.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}
.hero {
    text-align: center;
    padding: 30px 10px 35px 10px;
}
.hero h1 {
    font-size: 48px;
    font-weight: 800;
    color: #172b4d;
}
.hero h1 span {
    color: #4169e8;
}
.hero p {
    color: #758198;
    font-size: 16px;
}
.job-card {
    background: white;
    border: 1px solid #e5eaf2;
    border-radius: 12px;
    padding: 18px;
    margin-bottom: 12px;
}
.small-label {
    color: #7b879a;
    font-size: 12px;
}
</style>
""", unsafe_allow_html=True)


# -------------------------------
# HEADER
# -------------------------------

st.markdown("""
<div class="hero">
    <h1>💼 Job<span>Finder</span></h1>
    <p>One search. More possibilities. Find your next opportunity.</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# -------------------------------
# SEARCH FILTERS
# -------------------------------

st.subheader("🔎 Build your job search")
st.caption("Choose your preferences to find matching opportunities.")

col1, col2 = st.columns(2)

with col1:
    selected_category = st.selectbox(
        "Job Category",
        ["All categories"] + list(CATEGORIES.keys())
    )

with col2:
    date_filter = st.selectbox(
        "Date Posted",
        ["Any time", "Past 24 hours", "Past week", "Past month"]
    )

if selected_category == "All categories":
    available_titles = sorted(
        title for titles in CATEGORIES.values()
        for title in titles
    )
else:
    available_titles = CATEGORIES[selected_category]

col1, col2 = st.columns(2)

with col1:
    selected_titles = st.multiselect(
        "Job Titles",
        available_titles,
        placeholder="Select one or more job titles"
    )

with col2:
    selected_locations = st.multiselect(
        "Locations",
        LOCATIONS,
        placeholder="Select one or more locations"
    )

selected_portals = st.multiselect(
    "Job Portals",
    PORTALS,
    placeholder="Select job portals"
)

search_clicked = st.button(
    "🔍 Search Jobs",
    type="primary",
    use_container_width=True
)

# -------------------------------
# SEARCH RESULTS
# -------------------------------

if search_clicked:

    results = JOBS.copy()

    if selected_category != "All categories":
        results = [
            job for job in results
            if job["category"] == selected_category
        ]

    if selected_titles:
        results = [
            job for job in results
            if job["title"] in selected_titles
        ]

    if selected_locations:
        results = [
            job for job in results
            if job["location"] in selected_locations
        ]

    if selected_portals:
        results = [
            job for job in results
            if job["source"] in selected_portals
        ]

    if date_filter == "Past 24 hours":
        results = [job for job in results if job["days_ago"] <= 1]

    elif date_filter == "Past week":
        results = [job for job in results if job["days_ago"] <= 7]

    elif date_filter == "Past month":
        results = [job for job in results if job["days_ago"] <= 30]

    st.divider()
    st.subheader("📋 Job Search Results")

    st.metric("Matching opportunities", len(results))

    if not results:
        st.info("No matching demo listings. Try changing your filters.")

    for job in results:

        posted = (
            "Today" if job["days_ago"] == 0
            else "Yesterday" if job["days_ago"] == 1
            else f'{job["days_ago"]} days ago'
        )

        url = make_search_url(
            job["source"],
            job["title"],
            job["location"]
        )

        with st.container(border=True):
            col1, col2 = st.columns([5, 1])

            with col1:
                st.markdown(f"### {job['title']}")
                st.write(f"**{job['company']}**")
                st.caption(
                    f"📍 {job['location']}  |  "
                    f"🌐 {job['source']}  |  "
                    f"📅 {posted}"
                )
                st.write(job["description"])

            with col2:
                st.link_button(
                    "View jobs ↗",
                    url,
                    use_container_width=True
                )

    st.caption(
        "Demo listings only. Portal links open job-search pages, "
        "not verified individual vacancies."
    )

else:
    st.info("Select your filters and click Search Jobs to explore opportunities.")

# -------------------------------
# FOOTER
# -------------------------------

st.divider()
st.caption(
    "JobFinder | Universal Job Discovery Platform | "
    "Real job-source integrations are coming next."
)
