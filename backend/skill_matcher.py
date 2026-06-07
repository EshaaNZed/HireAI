from sentence_transformers import SentenceTransformer
from sentence_transformers import util


# Load AI model once during startup
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


skills_db = [

    # Programming Languages
    "python","java","c","c++","c#","javascript","typescript",
    "go","golang","rust","kotlin","swift","php","ruby",
    "r","matlab","scala","perl","bash","shell scripting",

    # Web Development
    "html","css","sass","bootstrap","tailwind css",
    "react","next.js","vue.js","angular",
    "node.js","express.js","django","flask","fastapi",
    "spring boot","asp.net",

    # Databases
    "sql","mysql","postgresql","sqlite","oracle",
    "mongodb","cassandra","redis","firebase",
    "dynamodb","neo4j",

    # Data Structures & Algorithms
    "data structures","algorithms","dsa",
    "arrays","linked list","stack","queue",
    "heap","hash table","binary tree","bst",
    "graph","dynamic programming","greedy algorithm",
    "backtracking","recursion","sorting","searching",

    # Core CS Subjects
    "operating systems","os",
    "computer networks","networking",
    "dbms","database management system",
    "oop","object oriented programming",
    "software engineering",
    "compiler design",
    "computer architecture",
    "microprocessors",
    "distributed systems",

    # AI / ML
    "artificial intelligence",
    "machine learning",
    "deep learning",
    "neural networks",
    "cnn",
    "rnn",
    "lstm",
    "transformers",
    "generative ai",
    "llm",
    "large language models",
    "nlp",
    "computer vision",
    "reinforcement learning",
    "supervised learning",
    "unsupervised learning",
    "transfer learning",

    # AI Frameworks
    "tensorflow",
    "keras",
    "pytorch",
    "scikit-learn",
    "xgboost",
    "lightgbm",
    "huggingface",
    "langchain",
    "llamaindex",

    # Data Science
    "data science",
    "data analytics",
    "data analysis",
    "data preprocessing",
    "feature engineering",
    "data visualization",
    "statistical analysis",
    "predictive modeling",

    # Python Libraries
    "numpy",
    "pandas",
    "matplotlib",
    "seaborn",
    "plotly",
    "scipy",
    "opencv",
    "nltk",
    "spacy",

    # Cloud
    "aws",
    "azure",
    "google cloud",
    "gcp",
    "cloud computing",
    "ec2",
    "s3",
    "lambda",

    # DevOps
    "docker",
    "kubernetes",
    "jenkins",
    "github actions",
    "terraform",
    "ansible",
    "ci/cd",

    # Version Control
    "git",
    "github",
    "gitlab",
    "bitbucket",

    # APIs
    "rest api",
    "graphql",
    "api development",
    "postman",

    # Mobile Development
    "android",
    "android studio",
    "flutter",
    "react native",
    "ios development",

    # Cybersecurity
    "cybersecurity",
    "network security",
    "ethical hacking",
    "penetration testing",
    "cryptography",
    "owasp",

    # Data Engineering
    "etl",
    "apache spark",
    "hadoop",
    "kafka",
    "airflow",

    # BI Tools
    "power bi",
    "tableau",
    "looker",

    # Testing
    "unit testing",
    "pytest",
    "selenium",
    "junit",

    # Software Development
    "agile",
    "scrum",
    "design patterns",
    "microservices",
    "system design",

    # AI Buzzwords Recruiters Often Search
    "chatbot",
    "rag",
    "retrieval augmented generation",
    "prompt engineering",
    "vector database",
    "chromadb",
    "pinecone",
    "faiss",
    "openai",
    "gpt",
    "bert",
    "llama",
    "mistral",
    "gemini",

    # Miscellaneous
    "linux",
    "unix",
    "virtualization",
    "vmware",
    "embedded systems",
    "iot",
    "blockchain",
    "web3"
]


def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in skills_db:

        if skill in text:

            found_skills.append(skill)

    return found_skills


def generate_insights(
        score,
        matched_skills,
        missing_skills):

    insights = []

    if score >= 85:

        insights.append(
            "Excellent alignment with the job requirements."
        )

    elif score >= 70:

        insights.append(
            "Strong candidate with good overall compatibility."
        )

    elif score >= 50:

        insights.append(
            "Moderate compatibility. Some skill gaps exist."
        )

    else:

        insights.append(
            "Significant skill mismatch detected."
        )

    if len(matched_skills) >= 5:

        insights.append(
            "Candidate demonstrates a solid technical foundation."
        )

    if "python" in matched_skills:

        insights.append(
            "Python proficiency detected."
        )

    if "machine learning" in matched_skills:

        insights.append(
            "Machine Learning experience identified."
        )

    if "nlp" in matched_skills:

        insights.append(
            "Natural Language Processing exposure detected."
        )

    if "computer vision" in matched_skills:

        insights.append(
            "Computer Vision skills identified."
        )

    if "aws" in missing_skills:

        insights.append(
            "Cloud platform experience may strengthen profile."
        )

    if "docker" in missing_skills:

        insights.append(
            "Containerization knowledge could improve suitability."
        )

    if len(missing_skills) > 5:

        insights.append(
            "Multiple required skills are currently missing."
        )

    return insights


def calculate_match(
        resume_text,
        jd_text):

    # ---------------------------
    # Semantic Matching
    # ---------------------------

    resume_embedding = model.encode(
        resume_text,
        convert_to_tensor=True
    )

    jd_embedding = model.encode(
        jd_text,
        convert_to_tensor=True
    )

    similarity = util.cos_sim(
        resume_embedding,
        jd_embedding
    ).item()

    score = round(
        similarity * 100,
        2
    )

    # ---------------------------
    # Skills Extraction
    # ---------------------------

    resume_skills = extract_skills(
        resume_text
    )

    jd_skills = extract_skills(
        jd_text
    )

    matched_skills = [

        skill

        for skill in jd_skills

        if skill in resume_skills
    ]

    missing_skills = [

        skill

        for skill in jd_skills

        if skill not in resume_skills
    ]

    # ---------------------------
    # Skill Match %
    # ---------------------------

    if len(jd_skills) > 0:

        skill_match_percentage = round(

            (
                len(matched_skills)
                /
                len(jd_skills)
            ) * 100,

            2
        )

    else:

        skill_match_percentage = 0

    # ---------------------------
    # Recommendation
    # ---------------------------

    if score >= 85:

        recommendation = (
            "Highly Recommended"
        )

    elif score >= 70:

        recommendation = (
            "Recommended"
        )

    elif score >= 50:

        recommendation = (
            "Needs Improvement"
        )

    else:

        recommendation = (
            "Not Suitable"
        )

    # ---------------------------
    # AI Insights
    # ---------------------------

    insights = generate_insights(

        score,

        matched_skills,

        missing_skills
    )

    # ---------------------------
    # Candidate Summary
    # ---------------------------

    summary = (

        f"The candidate achieved a semantic "
        f"match score of {score}%. "

        f"{len(matched_skills)} required skills "
        f"were matched while "

        f"{len(missing_skills)} required skills "
        f"remain missing."

    )

    return {

        "match_score":
            score,

        "skill_match_percentage":
            skill_match_percentage,

        "resume_skills":
            resume_skills,

        "jd_skills":
            jd_skills,

        "matched_skills":
            matched_skills,

        "missing_skills":
            missing_skills,

        "recommendation":
            recommendation,

        "insights":
            insights,

        "summary":
            summary

    }