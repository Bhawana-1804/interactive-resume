import streamlit as st
import pandas as pd
import plotly.express as px

# ---- CONFIG ----
st.set_page_config(page_title="Bhawana Bharti - Resume", page_icon="📄", layout="wide")

# ---- HEADER ----
st.title("Bhawana Bharti")
st.subheader("📊 Data Analyst | 💻 Full Stack Developer | 🌐 Web Developer | 🐍 Python Developer")
st.write("📧 bhawanabharti234@gmail.com | 📞 7009474057 | [LinkedIn](https://www.linkedin.com/in/bhawanabharti)")

# ---- SUMMARY ----
with st.expander("Professional Summary", expanded=True):
    st.write("""
    Technology, to me, is more than just code or data—it’s a way to connect people with clarity, speed, and purpose.  
    With over three years of experience building full-stack applications, Python solutions, and shaping digital experiences, 
    I’ve seen firsthand how thoughtful design and smart engineering can transform the way we work and make decisions.  
    Recently, I transitioned into data analytics to go deeper—to turn information into insight and help others act with confidence.  

    Beyond my technical expertise, I also bring leadership and operations experience as a Supervisor in Canada’s fast-paced 
    food service industry, where I managed teams, upheld quality standards, and drove customer satisfaction.
    """)

# ---- SKILLS ----
st.header("Technical Skills")

# Skill proficiency data
skills = {
    "React.js": 80,
    "Python": 85,
    "SQL": 75,
    "Power BI": 70,
    "Tableau": 65,
    "Node.js": 70,
    "HTML/CSS": 90,
    "JavaScript": 80,
    "PHP": 85,
}

skill_df = pd.DataFrame({
    "Skill": list(skills.keys()),
    "Proficiency (%)": list(skills.values())
})

# Bar chart for skills
st.subheader("Skill Proficiency")
fig_skills = px.bar(
    skill_df.sort_values("Proficiency (%)", ascending=False),
    x="Proficiency (%)",
    y="Skill",
    orientation="h",
    text="Proficiency (%)",
    title="Technical Skill Levels",
    labels={"Proficiency (%)": "Proficiency (%)", "Skill": ""},
    height=400
)
fig_skills.update_layout(yaxis=dict(categoryorder="total ascending"))
st.plotly_chart(fig_skills, use_container_width=True)

# ---- EXPERIENCE ----
st.header("Professional Experience")

st.subheader("Supervisor | Tim Hortons | Windsor, Canada (Sep 2024 – Jun 2025)")
st.write("""
- Supervised daily store operations, ensuring efficiency, quality, and compliance with company standards  
- Trained, scheduled, and supported a team of 10+ employees to maintain high service levels  
- Monitored inventory and managed resources to reduce waste and control costs  
- Handled customer escalations with professionalism, improving satisfaction and loyalty  
- Fostered a positive work environment by encouraging teamwork and accountability  
""")

st.subheader("Full Stack Developer | Trantor Software Pvt. Ltd | India (Sep 2021 – Jan 2023)")
st.write("""
- Developed interactive web applications using React.js and Node.js, with MongoDB as backend  
- Engineered RESTful APIs and dynamic dashboards for enhanced business reporting and user insights  
- Improved frontend responsiveness and performance, resulting in better client engagement  
- Participated in Agile ceremonies including sprint planning, testing, and deployment reviews  
- Built Python scripts for automation and data processing to support backend services  
""")

st.subheader("Freelance Web Developer | Remote (May 2019 – Jul 2021)")
st.write("""
- Designed and launched 15+ responsive websites for small businesses using PHP, HTML, CSS, and JavaScript  
- Customized CMS platforms like WordPress and Shopify with plugins, SEO tools, and e-commerce features  
- Integrated secure payment gateways, analytics tracking, and third-party services  
- Delivered full-cycle development—from wireframes to deployment—under tight client timelines  
- Provided ongoing tech support and performance optimization for launched sites  
""")

# ---- EDUCATION ----
st.header("Education")
st.write("🎓 Post-Graduate Diploma – Data Analysis for Business | St. Clair College – Canada (Sep 2023 – Apr 2025)")
st.write("🎓 B. Tech – Computer Science & Engineering | Pacific University – India (2018 – 2021)")

# ---- PROJECTS / KPIs ----
st.header("Projects & Dashboards")

st.subheader("Netflix Movie Trends Analysis")
st.write("""
- Analyzed 7,000+ titles to explore trends in genre, release patterns, and content types  
- Cleaned and structured data; visualized yearly trends and genre popularity in Tableau  
- Presented actionable insights for decision-making and content strategy  
""")
# Simulated genre distribution chart
genre_data = pd.DataFrame({
    "Genre": ["Drama", "Comedy", "Documentary", "Action", "Romance", "Horror"],
    "Count": [1700, 1200, 500, 800, 600, 400],
})
fig_genre = px.pie(
    genre_data,
    names="Genre",
    values="Count",
    title="Sample Genre Distribution (Netflix Titles)",
    hole=0.3
)
st.plotly_chart(fig_genre, use_container_width=True)

st.subheader("Amazon Product Review Dashboard")
st.write("""
- Built interactive Power BI dashboard to monitor product ratings, review volume, and sentiment trends  
- Implemented category-based filtering using calculated measures and slicers  
- Translated raw review data into business KPIs for product improvement cycles  
- Used Python scripts to preprocess review text and calculate sentiment metrics  
""")
# Simulated review sentiment vs volume
review_df = pd.DataFrame({
    "Category": ["Electronics", "Home", "Beauty", "Toys", "Sports"],
    "Average Sentiment": [0.6, 0.75, 0.55, 0.65, 0.7],
    "Review Volume": [1200, 800, 450, 600, 350]
})
fig_sentiment = px.scatter(
    review_df,
    x="Average Sentiment",
    y="Review Volume",
    size="Review Volume",
    color="Category",
    title="Simulated Sentiment vs Review Volume",
    labels={"Average Sentiment": "Avg Sentiment Score", "Review Volume": "Number of Reviews"},
    size_max=60
)
st.plotly_chart(fig_sentiment, use_container_width=True)

# ---- ADDITIONAL ----
st.header("Additional Information")
st.write("**Languages:** English, Hindi, Punjabi")
st.write("**Strengths:** Cross-functional collaboration, Leadership, Problem-solving, Python Development")

# ---- DOWNLOAD ----
st.download_button(
    label="📥 Download Resume (Plain Text)",
    file_name="Bhawana_Bharti_Resume.txt",
    mime="text/plain",
    data="""
Bhawana Bharti
Data Analyst | Full Stack Developer | Web Developer | Python Developer
Email: bhawanabharti234@gmail.com | Phone: (437)-999-7924 | LinkedIn: https://www.linkedin.com/in/bhawanabharti

Summary:
Technology is more than code or data... (full summary)

Experience:
- Supervisor at Tim Hortons ...
- Full Stack Developer at Trantor ...
- Freelance Web Developer ...

Education:
- Post-Graduate Diploma ...
- B. Tech ...

Projects:
- Netflix Movie Trends Analysis ...
- Amazon Product Review Dashboard ...

Skills:
Python, React.js, SQL, Power BI, Tableau, etc.
"""
)
