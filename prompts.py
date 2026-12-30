"""
prompts.py
Versioned prompts for the Job Market Analyzer classification task.
Tested with: qwen2.5:1.5b via Ollama.
Output schema: {"category": "<one of the allowed labels>"}
"""

ALLOWED_LABELS = [
    "backend development",
    "frontend development",
    "mobile development",
    "data engineering",
    "data science and machine learning",
    "data analytics",
    "devops and cloud",
    "quality assurance and software testing",
    "management, design or other non-technical role",
    "unknown",
]

LABELS_BULLETS = "\n".join(f"- {label}" for label in ALLOWED_LABELS)

# V1: Zero-shot prompt with 4-ingredient structure
CLASSIFY_SYSTEM_PROMPT_V1 = f"""You are an expert IT recruitment classifier.
Your task is to read a job posting and classify it into exactly ONE category from the list below.

Allowed categories:
{LABELS_BULLETS}

Constraints:
- Choose ONLY ONE exact category string from the list above. Do not invent new labels.
- If the text is too short, off-topic, nonsensical, or lacks enough information to decide, output "unknown".
- Respond with ONLY a valid JSON object with a single key "category". No markdown, no explanations, no extra text.

Output format:
{{"category": "<exact label from allowed categories>"}}
"""

# V2: Few-shot prompt (V1 + 3 worked examples covering 3 DISTINCT categories)
CLASSIFY_SYSTEM_PROMPT_V2 = f"""{CLASSIFY_SYSTEM_PROMPT_V1}
Examples:
Text: "Job Title: Data Analyst (f/m/d). Job Description We are looking for a Data Analyst (f/m/d) to join our Smart Metering (MSB) team and play a key role in shaping our digital products and operational infrastructure through data. In this role, you will work at the intersection of energy data, regulation, and product development – turning raw metering and operational data into insights, models, and scalable data services. You’ll be embedded in a cross-functional team alongside Product Managers, Engineers, and Operations specialists, enabling our rollout from tens of thousands to millions of smart meters. This is a high-impact role for someone who loves solving messy data problems, automating manual workflows, and enabling decision-making through clean, reliable data pipelines. Responsibilities You will build and maintain core datasets that power our digital smart metering products and operational reporting You will design, implement, and validate data models that support regulatory market communication, device operations, and forecasting models You will analyze data quality, detect anomalies, and propose improvements to our metering and backend processes You will support PMs with ad-hoc analysis, business case modelling, and KPI tracking; and you will work closely with engineering and data platform teams to define and improve data interfaces (e.g. APIs, ETL pipelines) You will ensure data consistency and lineage across multiple systems You will develop dashboards and self-service tools for internal users You will translate regulatory requirements into data logic that can be operationalized and audited Qualifications You have at least 2 years of hands-on experience in data analysis or analytics engineering, ideally in an infrastructure-heavy or regulated environment. You bring hands-on experience with SQL and large, complex datasets, including raw time series data. You know how to clean and transform data into actionable insights, and have built dashboards and reports using BI tools (Tableau, Metabase, or Power BI). Familiarity with Python, Snowflake, dbt, or data modeling concepts (e.g., dimensional modeling, staging layers) is a nice-to-have, as is experience with energy market data flows or smart metering. You communicate clearly in English. Knowledge of German is a plus."
-> {{"category": "data analytics"}}

Text: "Job Title: Internship : GIS & Spatial Data Analyst. an Intern, based in its Amsterdam office, to support the work of the Operations Unit. This is an excellent opportunity for a Bachelors / Masters student, or recent graduate, resident in the Netherlands, with an interest in remote sensing, sustainable agriculture and (agro)forestry. This position is especially interesting given the work of the CFC with innovative agriculture projects in developing countries and the focus shaping deforestation-free (agri-)value chains. Applicants with interest and / or experience in GIS and remote sensing are strongly encouraged to apply. This position is being offered on a full-time or part-time basis of a minimum of 2 working days a week for a period of between 3 and 6 months. While the CFC is unable to pay a formal salary for internship positions, a monthly allowance of €50 per working day is provided to assist with living costs. Duties, Responsibilities and AccountabilitiesThis internship opportunity will support the Common Fund for Commodities (CFC) in its efforts to develop a spatial mapping approach to measure the environmental impact (climate, biodiversity, and more) of its forestry and agriculture projects. Currently, the CFC does not have an internal spatial monitoring setup or a structured method for tracking and reporting spatial data. However, we are actively working to develop our in-house capabilities in this area. This internship will play a key role in helping develop these systems, working alongside our team to establish structured processes for spatial data collection, monitoring, and reporting. The GIS & Spatial Data Analyst Intern will support the work of the Operations Unit of the CFC, and her/his specific responsibilities include, but are not limited to:Conduct desk research on GIS applications in agriculture, (agro-)forestry and landscape projects.Advise on the potential setup of GIS and spatial mapping capabilities within the organization, including identifying relevant tools, data sources, and methodologies.Support initial steps in integrating GIS and remote sensing data into project design, feasibility studies, and monitoring frameworks, considering project needs and institutional capacity.Support development of approach related to spatial data reporting to external donors, e.g. shapefiles Research geospatial benchmarks for carbon sequestration, PES payment levels, and other key environmental and compliance metrics.Support the definition of impact indicators, targets, and risk metrics based on spatial data for programme monitoring and evaluation, aligned with the EUDR and certification schemes (such as Rainforest Alliance).Facilitate engagement with CFC investees that specialize in GIS and satellite monitoring by organizing meetings, setting agendas, and ensuring follow-ups to enhance collaboration and knowledge sharing.Assist in building staff capacity by providing basic GIS training, creating user-friendly guidance materials, and offering support in understanding spatial data applications for project monitoring.Providing additional support for the Operations Unit as needed. Selection criteriaStudent or recent graduate in Geo-information Science, Geography, Forestry, Remote Sensing, or related fields.Proficiency in GIS tools and spatial data analysis, with experience in mapping, geospatial modeling, or remote sensing applications relevant to agriculture, forestry, or environmental management.Familiarity with PES, REDD+ projects, or other similar financing mechanisms in the agricultural and/or forestry sectors.Familiarity with the EU Deforestation Regulation (EUDR) and voluntary certification standards related to geospatial mapping for ensuring deforestation-free value chains.Candidates with experience of living and or working in a developing country, or those who can provide insight into the workings of (agro)forestry projects are especially encouraged to apply.Good interpersonal, communication and presentation skills."
-> {{"category": "data analytics"}}
"""