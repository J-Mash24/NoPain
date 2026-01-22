
import streamlit as st

# ==================================================
# PAGE SETUP
# ==================================================
st.set_page_config(layout="wide")
st.title("Sports Injury Research Index")
st.caption(
    "Curated scientific articles from PubMed, BJSM, and peer-reviewed journals. "
    "This site indexes research — it does not provide medical advice."
)

# ==================================================
# DATABASE
# ==================================================
INJURY_LINKS = {
    "Basketball": {
        "Knee injuries": [
            {
                "title": "The effect of post-traumatic chondropathy on the functional state of knee joints in athletes while playing basketball",
                "source": "Epidemiologic Reviews",
                "year": 2024,
                "link": "https://academic.oup.com/epirev/article/46/1/1/7723776",
                "note": "Cartilage damage and knee joint degeneration in basketball athletes."
            },
            {
                "title": "Jumper's Knee",
                "source": "PubMed",
                "year": 2023,
                "link": "https://www.ncbi.nlm.nih.gov/books/NBK532969/",
                "note": "Patellar tendinopathy related to repetitive jumping."
            },
            {
                "title": "Osgood-Schlatter Disease",
                "source": "National Library of Medicine",
                "year": 2023,
                "link": "https://www.ncbi.nlm.nih.gov/books/NBK441995/",
            },
            {
                "title": "Knee Injuries and Associated Risk Factors in NBA Athletes",
                "source": "Arthroscopy Sports Medicine and Rehabilitation",
                "year": 2022,
                "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9596890/",
            },
        ],
        "Ankle injuries": [
            {
                "title": "Epidemiology of ankle sprains in basketball",
                "source": "BJSM",
                "year": 2020,
                "link": "https://bjsm.bmj.com/content/54/11/665",
            },
            {
                "title": "Biomechanical analysis of ankle ligament sprain injuries",
                "source": "Journal of Science and Medicine in Sports",
                "year": 2017,
                "link": "https://www.jsams.org/article/S1440-2440(17)30432-2/abstract",
            },
        ],
        "Shoulder injuries": [
            {
                "title": "Risk factors of overuse shoulder injuries in overhead athletes",
                "source": "Sports Health",
                "year": 2020,
                "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7485028/",
            },
            {
                "title": "Shoulder and elbow injuries in NBA athletes",
                "source": "Orthopaedic Journal of Sports Medicine",
                "year": 2023,
                "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10559716/",
            },
        ],
    },

    "Football (Soccer)": {
        "Ankle injuries": [
            {
                "title": "Acute ankle sprain in elite athletes",
                "source": "Foot and Ankle Clinics",
                "year": 2023,
                "link": "https://www.sciencedirect.com/science/article/abs/pii/S1083751522001553",
            },
            {
                "title": "Ankle injuries in soccer players: A narrative review",
                "source": "Cureus",
                "year": 2021,
                "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8445148/",
            },
        ],
        "Knee injuries": [
            {
                "title": "Systematic video analysis of ACL injuries in professional football",
                "source": "BJSM",
                "year": 2020,
                "link": "https://bjsm.bmj.com/content/54/23/1423.long",
            },
            {
                "title": "ACL reconstruction outcomes in soccer players",
                "source": "Sports Health",
                "year": 2023,
                "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10606974/",
            },
        ],
        "Muscle injuries": [
            {
                "title": "Hamstring strain injury prevention in football",
                "source": "IJERPH",
                "year": 2021,
                "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC8394329/",
            },
            {
                "title": "Fatigue-induced changes in hamstring stiffness",
                "source": "European Journal of Applied Physiology",
                "year": 2022,
                "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10030419/",
            },
        ],
    },

    "Running": {
        "Overuse injuries": [
            {
                "title": "Risk factors for overuse injuries in runners",
                "source": "Journal of Sport and Health Science",
                "year": 2020,
                "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC7856562/",
            },
            {
                "title": "Training load and injury risk in runners",
                "source": "Journal of Athletic Training",
                "year": 2021,
                "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9387370/",
            },
        ],
    },

    "Ice Hockey": {
        "General injuries": [
            {
                "title": "Epidemiology of injuries in ice hockey",
                "source": "Sports Health",
                "year": 2019,
                "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC6822215/",
            },
            {
                "title": "Bodychecking experience and injury risk",
                "source": "CMAJ",
                "year": 2022,
                "link": "https://pmc.ncbi.nlm.nih.gov/articles/PMC9261946/",
            },
        ],
    },

    "Tennis": {
        "Elbow injuries": [
            {
                "title": "Pathophysiology of lateral epicondylitis",
                "source": "PubMed",
                "year": 2014,
                "link": "https://pubmed.ncbi.nlm.nih.gov/24790627/",
            }
        ],
    },

    "Swimming": {
        "Shoulder injuries": [
            {
                "title": "Swimmer’s shoulder: current concepts",
                "source": "BJSM",
                "year": 2019,
                "link": "https://bjsm.bmj.com/content/53/13/781",
            }
        ],
    },
}

# ==================================================
# SIDEBAR NAVIGATION
# ==================================================
st.sidebar.header("Browse research")

sport = st.sidebar.selectbox(
    "Sport",
    list(INJURY_LINKS.keys())
)

injury = st.sidebar.selectbox(
    "Injury category",
    list(INJURY_LINKS[sport].keys())
)

articles = INJURY_LINKS[sport][injury]

# ==================================================
# MAIN CONTENT
# ==================================================
st.subheader(f"{sport} → {injury}")

for art in articles:
    st.markdown(
        f"**[{art['title']}]({art['link']})**  \n"
        f"*{art['source']} · {art['year']}*"
    )
    if "note" in art:
        st.caption(art["note"])
    st.markdown("---")

st.caption(
    "Links lead to original publications. Always consult qualified professionals for medical decisions."
)
