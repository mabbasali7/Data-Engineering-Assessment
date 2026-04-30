import streamlit as st
from typing import List, Dict

st.set_page_config(
    page_title="Data Engineering Assessment",
    page_icon="🧠",
    layout="wide",
)

QUESTIONS: List[Dict] = [
    {
        "section": "Self-Paced: Data & Cloud Fundamentals",
        "id": 1,
        "question": "What is the primary benefit of cloud computing over on-prem infrastructure?",
        "options": [
            "A. Fixed capacity planning",
            "B. Elastic scalability and pay-as-you-go pricing",
            "C. Limited access to global resources",
            "D. Manual hardware provisioning",
        ],
        "answer": "B. Elastic scalability and pay-as-you-go pricing",
    },
    {
        "section": "Self-Paced: Data & Cloud Fundamentals",
        "id": 2,
        "question": "Which AWS service is primarily used for object storage in a data lake?",
        "options": [
            "A. Amazon RDS",
            "B. Amazon EC2",
            "C. Amazon S3",
            "D. Amazon Redshift",
        ],
        "answer": "C. Amazon S3",
    },
    {
        "section": "Self-Paced: Data & Cloud Fundamentals",
        "id": 3,
        "question": "What does 'high availability' in cloud architecture mean?",
        "options": [
            "A. Systems are always running on one server",
            "B. Systems can recover quickly from failures across multiple zones",
            "C. Systems only operate during business hours",
            "D. Systems avoid backups",
        ],
        "answer": "B. Systems can recover quickly from failures across multiple zones",
    },
    {
        "section": "Self-Paced: Python for Data Engineering",
        "id": 4,
        "question": "Which Python data structure is best suited for key-value lookups?",
        "options": [
            "A. List",
            "B. Tuple",
            "C. Dictionary",
            "D. Set",
        ],
        "answer": "C. Dictionary",
    },
    {
        "section": "Self-Paced: Python for Data Engineering",
        "id": 5,
        "question": "What is the main advantage of using generators in Python?",
        "options": [
            "A. Faster compilation",
            "B. Reduced memory usage for large datasets",
            "C. Better syntax readability only",
            "D. Automatic parallelism",
        ],
        "answer": "B. Reduced memory usage for large datasets",
    },
    {
        "section": "Self-Paced: Python for Data Engineering",
        "id": 6,
        "question": "Which library is commonly used for data manipulation in Python?",
        "options": [
            "A. Flask",
            "B. Pandas",
            "C. Requests",
            "D. Matplotlib",
        ],
        "answer": "B. Pandas",
    },
    {
        "section": "Self-Paced: SQL Foundations",
        "id": 7,
        "question": "Which SQL clause is used to filter rows after aggregation?",
        "options": [
            "A. WHERE",
            "B. HAVING",
            "C. GROUP BY",
            "D. ORDER BY",
        ],
        "answer": "B. HAVING",
    },
    {
        "section": "Self-Paced: SQL Foundations",
        "id": 8,
        "question": "What does a LEFT JOIN return?",
        "options": [
            "A. Only matching rows",
            "B. All rows from left table and matching rows from right table",
            "C. Only rows from right table",
            "D. Only unmatched rows",
        ],
        "answer": "B. All rows from left table and matching rows from right table",
    },
    {
        "section": "Self-Paced: SQL Foundations",
        "id": 9,
        "question": "Which function is used to count rows in SQL?",
        "options": [
            "A. SUM()",
            "B. COUNT()",
            "C. TOTAL()",
            "D. ROWCOUNT()",
        ],
        "answer": "B. COUNT()",
    },
    {
        "section": "Self-Paced: System Administration (Git, Linux, Networking)",
        "id": 10,
        "question": "What does git clone do?",
        "options": [
            "A. Deletes a repository",
            "B. Copies a remote repository locally",
            "C. Merges branches",
            "D. Commits changes",
        ],
        "answer": "B. Copies a remote repository locally",
    },
    {
        "section": "Self-Paced: System Administration (Git, Linux, Networking)",
        "id": 11,
        "question": "Which Linux command lists files in a directory?",
        "options": [
            "A. pwd",
            "B. ls",
            "C. cd",
            "D. mkdir",
        ],
        "answer": "B. ls",
    },
    {
        "section": "Self-Paced: System Administration (Git, Linux, Networking)",
        "id": 12,
        "question": "What is the purpose of a subnet in networking?",
        "options": [
            "A. To increase CPU performance",
            "B. To divide a network into smaller segments",
            "C. To store files",
            "D. To encrypt data",
        ],
        "answer": "B. To divide a network into smaller segments",
    },
    {
        "section": "Instructor-Led + Labs: Advanced Python/Spark, SQL, Distributed Systems",
        "id": 13,
        "question": "What is a key feature of Apache Spark?",
        "options": [
            "A. Single-node processing",
            "B. Distributed in-memory computation",
            "C. Only supports SQL",
            "D. Requires manual threading",
        ],
        "answer": "B. Distributed in-memory computation",
    },
    {
        "section": "Instructor-Led + Labs: Advanced Python/Spark, SQL, Distributed Systems",
        "id": 14,
        "question": "What does 'partitioning' improve in distributed systems?",
        "options": [
            "A. Security",
            "B. Query performance and parallelism",
            "C. Data duplication",
            "D. Network latency only",
        ],
        "answer": "B. Query performance and parallelism",
    },
    {
        "section": "Instructor-Led + Labs: AWS Core Concepts + Medallion Architecture & Data Modeling",
        "id": 15,
        "question": "What is the purpose of the Bronze layer in Medallion Architecture?",
        "options": [
            "A. Business-ready reporting",
            "B. Raw data ingestion with minimal transformation",
            "C. Aggregated KPIs",
            "D. Data visualization",
        ],
        "answer": "B. Raw data ingestion with minimal transformation",
    },
    {
        "section": "Instructor-Led + Labs: AWS Core Concepts + Medallion Architecture & Data Modeling",
        "id": 16,
        "question": "Which layer ensures cleaned and standardized data?",
        "options": [
            "A. Bronze",
            "B. Silver",
            "C. Gold",
            "D. Archive",
        ],
        "answer": "B. Silver",
    },
    {
        "section": "Instructor-Led + Labs: AWS Core Concepts + Medallion Architecture & Data Modeling",
        "id": 17,
        "question": "In dimensional modeling, what is a fact table?",
        "options": [
            "A. Contains descriptive attributes",
            "B. Stores transactional metrics and measures",
            "C. Stores only metadata",
            "D. Contains only keys",
        ],
        "answer": "B. Stores transactional metrics and measures",
    },
    {
        "section": "Instructor-Led + Labs: Ingestion Patterns & Bronze Layer Storage (S3/Iceberg)",
        "id": 18,
        "question": "Which ingestion pattern processes data as it arrives continuously?",
        "options": [
            "A. Batch",
            "B. Streaming",
            "C. Manual",
            "D. Snapshot",
        ],
        "answer": "B. Streaming",
    },
    {
        "section": "Instructor-Led + Labs: Ingestion Patterns & Bronze Layer Storage (S3/Iceberg)",
        "id": 19,
        "question": "Why use Amazon S3 for Bronze storage?",
        "options": [
            "A. It enforces schemas",
            "B. It provides scalable, durable storage for raw data",
            "C. It performs transformations automatically",
            "D. It replaces compute engines",
        ],
        "answer": "B. It provides scalable, durable storage for raw data",
    },
    {
        "section": "Instructor-Led + Labs: Ingestion Patterns & Bronze Layer Storage (S3/Iceberg)",
        "id": 20,
        "question": "What is a key benefit of Apache Iceberg?",
        "options": [
            "A. No schema support",
            "B. Table versioning and ACID transactions on data lakes",
            "C. Requires no metadata",
            "D. Only works with relational databases",
        ],
        "answer": "B. Table versioning and ACID transactions on data lakes",
    },
    {
        "section": "Instructor-Led + Labs: Iceberg Deep Dive + Silver Layer Transformations (Upsolver/dbt)",
        "id": 21,
        "question": "What does schema evolution allow in Iceberg?",
        "options": [
            "A. Deleting all data",
            "B. Changing table structure without breaking pipelines",
            "C. Encrypting data",
            "D. Increasing compute",
        ],
        "answer": "B. Changing table structure without breaking pipelines",
    },
    {
        "section": "Instructor-Led + Labs: Iceberg Deep Dive + Silver Layer Transformations (Upsolver/dbt)",
        "id": 22,
        "question": "What is dbt primarily used for?",
        "options": [
            "A. Data ingestion",
            "B. Data transformation using SQL-based models",
            "C. Data storage",
            "D. Networking",
        ],
        "answer": "B. Data transformation using SQL-based models",
    },
    {
        "section": "Instructor-Led + Labs: Iceberg Deep Dive + Silver Layer Transformations (Upsolver/dbt)",
        "id": 23,
        "question": "What is the goal of the Silver layer?",
        "options": [
            "A. Store raw logs",
            "B. Clean, deduplicate, and standardize data",
            "C. Build dashboards",
            "D. Archive data",
        ],
        "answer": "B. Clean, deduplicate, and standardize data",
    },
    {
        "section": "Instructor-Led + Labs: Snowflake Gold Layer + dbt for ELT, Testing & Documentation",
        "id": 24,
        "question": "What is the purpose of the Gold layer?",
        "options": [
            "A. Raw ingestion",
            "B. Business-ready, aggregated datasets",
            "C. Temporary staging",
            "D. Logging",
        ],
        "answer": "B. Business-ready, aggregated datasets",
    },
    {
        "section": "Instructor-Led + Labs: Snowflake Gold Layer + dbt for ELT, Testing & Documentation",
        "id": 25,
        "question": "What type of testing does dbt support?",
        "options": [
            "A. Hardware testing",
            "B. Data quality tests (e.g., uniqueness, null checks)",
            "C. Network testing",
            "D. UI testing",
        ],
        "answer": "B. Data quality tests (e.g., uniqueness, null checks)",
    },
    {
        "section": "Instructor-Led + Labs: Snowflake Gold Layer + dbt for ELT, Testing & Documentation",
        "id": 26,
        "question": "What is Snowflake best described as?",
        "options": [
            "A. File storage system",
            "B. Cloud data warehouse platform",
            "C. Programming language",
            "D. Visualization tool",
        ],
        "answer": "B. Cloud data warehouse platform",
    },
    {
        "section": "Instructor-Led + Labs: Data Services/APIs on AWS",
        "id": 27,
        "question": "Which AWS service is commonly used to expose APIs?",
        "options": [
            "A. AWS Lambda",
            "B. API Gateway",
            "C. S3",
            "D. EC2",
        ],
        "answer": "B. API Gateway",
    },
    {
        "section": "Instructor-Led + Labs: Data Services/APIs on AWS",
        "id": 28,
        "question": "What is the purpose of AWS Lambda?",
        "options": [
            "A. Store data",
            "B. Run serverless compute functions",
            "C. Manage networking",
            "D. Visualize data",
        ],
        "answer": "B. Run serverless compute functions",
    },
    {
        "section": "Instructor-Led + Labs: Governance, Security, Data Quality, Observability",
        "id": 29,
        "question": "What is data governance?",
        "options": [
            "A. Writing SQL queries",
            "B. Managing data availability, usability, and security",
            "C. Running pipelines",
            "D. Storing logs",
        ],
        "answer": "B. Managing data availability, usability, and security",
    },
    {
        "section": "Instructor-Led + Labs: Governance, Security, Data Quality, Observability",
        "id": 30,
        "question": "Which is an example of a data quality check?",
        "options": [
            "A. Increasing storage",
            "B. Checking for null or duplicate values",
            "C. Scaling compute",
            "D. Encrypting disks",
        ],
        "answer": "B. Checking for null or duplicate values",
    },
    {
        "section": "Instructor-Led + Labs: Governance, Security, Data Quality, Observability",
        "id": 31,
        "question": "What does observability in data pipelines mean?",
        "options": [
            "A. Visualizing dashboards",
            "B. Monitoring pipeline health, logs, and performance",
            "C. Writing code",
            "D. Storing backups",
        ],
        "answer": "B. Monitoring pipeline health, logs, and performance",
    },
    {
        "section": "Instructor-Led + Labs: Pipeline Orchestration, Terraform, CI/CD",
        "id": 32,
        "question": "What is pipeline orchestration?",
        "options": [
            "A. Writing SQL",
            "B. Coordinating and scheduling data workflows",
            "C. Storing data",
            "D. Visualizing results",
        ],
        "answer": "B. Coordinating and scheduling data workflows",
    },
    {
        "section": "Instructor-Led + Labs: Pipeline Orchestration, Terraform, CI/CD",
        "id": 33,
        "question": "What is Terraform used for?",
        "options": [
            "A. Data analysis",
            "B. Infrastructure as Code (IaC) provisioning",
            "C. SQL queries",
            "D. API management",
        ],
        "answer": "B. Infrastructure as Code (IaC) provisioning",
    },
    {
        "section": "Instructor-Led + Labs: Pipeline Orchestration, Terraform, CI/CD",
        "id": 34,
        "question": "What does CI/CD stand for?",
        "options": [
            "A. Continuous Integration / Continuous Deployment",
            "B. Code Integration / Code Delivery",
            "C. Continuous Infrastructure / Continuous Data",
            "D. Cloud Integration / Cloud Deployment",
        ],
        "answer": "A. Continuous Integration / Continuous Deployment",
    },
]


def init_state() -> None:
    if "started" not in st.session_state:
        st.session_state.started = False
    if "submitted" not in st.session_state:
        st.session_state.submitted = False
    if "participant_name" not in st.session_state:
        st.session_state.participant_name = ""

    for q in QUESTIONS:
        key = f"q_{q['id']}"
        if key not in st.session_state:
            st.session_state[key] = None


def reset_assessment() -> None:
    st.session_state.started = False
    st.session_state.submitted = False
    st.session_state.participant_name = ""
    for q in QUESTIONS:
        st.session_state[f"q_{q['id']}"] = None


def calculate_results():
    total = len(QUESTIONS)
    score = 0
    section_stats = {}
    detailed_results = []

    for q in QUESTIONS:
        section = q["section"]
        selected = st.session_state.get(f"q_{q['id']}")
        correct = q["answer"]
        is_correct = selected == correct

        if is_correct:
            score += 1

        if section not in section_stats:
            section_stats[section] = {"correct": 0, "total": 0}

        section_stats[section]["total"] += 1
        if is_correct:
            section_stats[section]["correct"] += 1

        detailed_results.append(
            {
                "id": q["id"],
                "section": section,
                "question": q["question"],
                "selected": selected,
                "correct": correct,
                "is_correct": is_correct,
            }
        )

    percentage = round((score / total) * 100, 1)
    return score, total, percentage, section_stats, detailed_results


init_state()

st.title("🧠 Data Engineering Assessment")
st.caption("AWS + Snowflake + Medallion Architecture")

with st.sidebar:
    st.header("Assessment Info")
    st.write(f"Total Questions: **{len(QUESTIONS)}**")
    st.write("Format: **Multiple Choice**")
    st.write("Topics include AWS, Snowflake, SQL, Python, Spark, dbt, Iceberg, governance, and CI/CD.")
    st.divider()
    if st.button("Reset Assessment", use_container_width=True):
        reset_assessment()
        st.rerun()

if not st.session_state.started:
    st.markdown(
        """
        Welcome to the **Data Engineering Assessment**.

        Please enter your name and click **Start Assessment**. You can answer all questions and submit at the end.
        """
    )

    participant_name = st.text_input("Participant Name", value=st.session_state.participant_name)
    if st.button("Start Assessment", type="primary"):
        st.session_state.participant_name = participant_name.strip()
        st.session_state.started = True
        st.rerun()

else:
    st.success(f"Participant: {st.session_state.participant_name or 'Anonymous'}")

    sections = []
    seen = set()
    for q in QUESTIONS:
        if q["section"] not in seen:
            seen.add(q["section"])
            sections.append(q["section"])

    progress = sum(1 for q in QUESTIONS if st.session_state.get(f"q_{q['id']}") is not None)
    st.progress(progress / len(QUESTIONS))
    st.write(f"Completed **{progress}** of **{len(QUESTIONS)}** questions")

    for section in sections:
        with st.expander(section, expanded=True):
            for q in [item for item in QUESTIONS if item["section"] == section]:
                st.markdown(f"**Q{q['id']}. {q['question']}**")
                st.radio(
                    "Select one answer:",
                    q["options"],
                    key=f"q_{q['id']}",
                    index=None,
                    label_visibility="collapsed",
                )
                st.markdown("---")

    unanswered = [q["id"] for q in QUESTIONS if st.session_state.get(f"q_{q['id']}") is None]

    col1, col2 = st.columns([1, 1])
    with col1:
        if unanswered:
            st.warning(f"Unanswered questions: {', '.join(map(str, unanswered))}")
        else:
            st.success("All questions answered. Ready to submit.")

    with col2:
        submit_disabled = len(unanswered) > 0
        if st.button("Submit Assessment", type="primary", disabled=submit_disabled, use_container_width=True):
            st.session_state.submitted = True

    if st.session_state.submitted:
        score, total, percentage, section_stats, detailed_results = calculate_results()

        st.divider()
        st.header("Results")

        c1, c2, c3 = st.columns(3)
        c1.metric("Score", f"{score}/{total}")
        c2.metric("Percentage", f"{percentage}%")
        if percentage >= 80:
            band = "Excellent"
        elif percentage >= 65:
            band = "Good"
        elif percentage >= 50:
            band = "Developing"
        else:
            band = "Needs Improvement"
        c3.metric("Performance", band)

        st.subheader("Section Breakdown")
        for section, stats in section_stats.items():
            sec_pct = round((stats["correct"] / stats["total"]) * 100, 1)
            st.write(f"**{section}**: {stats['correct']}/{stats['total']} ({sec_pct}%)")

        st.subheader("Answer Review")
        for item in detailed_results:
            if item["is_correct"]:
                st.success(f"Q{item['id']}: Correct")
            else:
                st.error(f"Q{item['id']}: Incorrect")

            st.write(f"**Question:** {item['question']}")
            st.write(f"**Your answer:** {item['selected']}")
            st.write(f"**Correct answer:** {item['correct']}")
            st.markdown("---")

        st.download_button(
            label="Download Result Summary",
            data=(
                f"Participant: {st.session_state.participant_name or 'Anonymous'}\n"
                f"Score: {score}/{total}\n"
                f"Percentage: {percentage}%\n"
                f"Performance: {band}\n"
            ),
            file_name="assessment_result_summary.txt",
            mime="text/plain",
        )

st.markdown("---")
st.caption("Built with Streamlit for participant assessments.")
