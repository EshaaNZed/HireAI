let skillsChart = null;

/* ==========================
   Theme Toggle
========================== */

document.addEventListener("DOMContentLoaded", () => {

    const themeBtn =
        document.getElementById("themeToggle");

    if (themeBtn) {

        themeBtn.addEventListener("click", () => {

            document.body.classList.toggle("dark");

        });

    }

});


/* ==========================
   Resume Submission
========================== */

async function submitResume() {

    const file =
        document.getElementById("resume").files[0];

    const jd =
        document.getElementById("jd").value.trim();

    if (!file) {

        alert("Please upload a resume.");
        return;
    }

    if (!jd) {

        alert("Please paste a Job Description.");
        return;
    }

    const formData = new FormData();

    formData.append("resume", file);
    formData.append("job_description", jd);

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/match",
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        renderDashboard(data);

    }

    catch (error) {

        console.error(error);

        alert(
            "Unable to connect to backend. Make sure FastAPI is running."
        );

    }

}


/* ==========================
   Dashboard Rendering
========================== */

function renderDashboard(data) {

    const score =
        Number(data.match_score || 0);

    const recommendation =
        data.recommendation || "Unknown";

    const resumeSkills =
        data.resume_skills || [];

    const missingSkills =
        data.missing_skills || [];

    const matchedSkills =
        resumeSkills.length;

    const missingCount =
        missingSkills.length;

    let recommendationClass =
        "recommended";

    if (
        recommendation
            .toLowerCase()
            .includes("not")
    ) {

        recommendationClass =
            "not-suitable";

    }

    else if (
        recommendation
            .toLowerCase()
            .includes("improvement")
    ) {

        recommendationClass =
            "improvement";

    }

    /* ==========================
       Insights
    ========================== */

    let insights = [];

    if (score >= 80) {

        insights.push(
            "Strong alignment with the job requirements."
        );

    }

    if (score >= 60 && score < 80) {

        insights.push(
            "Candidate shows reasonable role compatibility."
        );

    }

    if (score < 60) {

        insights.push(
            "Resume requires further skill alignment."
        );

    }

    if (resumeSkills.length >= 8) {

        insights.push(
            "Broad technical skill coverage detected."
        );

    }

    if (missingSkills.length > 5) {

        insights.push(
            "Several critical skills are currently missing."
        );

    }

    if (missingSkills.length === 0) {

        insights.push(
            "No skill gaps detected."
        );

    }

    /* ==========================
       Summary
    ========================== */

    const summaryText = `
        Candidate achieved a match score of ${score}%.
        ${recommendation}.
        ${resumeSkills.length} skills were detected in the resume,
        while ${missingSkills.length} skills remain missing
        compared to the provided Job Description.
    `;

    /* ==========================
       Entire Dashboard
    ========================== */

    document.getElementById("results").innerHTML = `

    <div class="row mt-4">

        <div class="col-lg-3">

            <div class="metric-card">

                <div class="metric-title">
                    Match Score
                </div>

                <div class="metric-value">
                    ${score}%
                </div>

            </div>

        </div>

        <div class="col-lg-3">

            <div class="metric-card">

                <div class="metric-title">
                    Skills Found
                </div>

                <div class="metric-value">
                    ${resumeSkills.length}
                </div>

            </div>

        </div>

        <div class="col-lg-3">

            <div class="metric-card">

                <div class="metric-title">
                    Missing Skills
                </div>

                <div class="metric-value">
                    ${missingSkills.length}
                </div>

            </div>

        </div>

        <div class="col-lg-3">

            <div class="metric-card">

                <div class="metric-title">
                    Recommendation
                </div>

                <div class="metric-value ${recommendationClass}">
                    ${recommendation}
                </div>

            </div>

        </div>

    </div>


    <div class="section-card mt-4">

        <h5>
            Candidate Match Analysis
        </h5>

        <div class="progress mt-3">

            <div
                class="progress-bar"
                role="progressbar"
                style="width:${score}%">

            </div>

        </div>

        <div class="mt-2">
            ${score}% Match
        </div>

    </div>


    <div class="row mt-4">

        <div class="col-lg-6">

            <div class="section-card">

                <h5>
                    Skills Coverage
                </h5>

                <canvas id="skillsChart"></canvas>

            </div>

        </div>

        <div class="col-lg-6">

            <div class="section-card">

                <h5>
                    AI Insights
                </h5>

                <ul id="insightsList">

                    ${insights
                        .map(
                            insight =>
                                `<li>${insight}</li>`
                        )
                        .join("")}

                </ul>

            </div>

        </div>

    </div>


    <div class="row mt-4">

        <div class="col-lg-6">

            <div class="section-card">

                <h5>
                    Detected Skills
                </h5>

                <div>

                    ${resumeSkills
                        .map(
                            skill =>
                                `<span class="skill-tag">${skill}</span>`
                        )
                        .join("")}

                </div>

            </div>

        </div>

        <div class="col-lg-6">

            <div class="section-card">

                <h5>
                    Skill Gaps
                </h5>

                <div>

                    ${missingSkills
                        .map(
                            skill =>
                                `<span class="missing-tag">${skill}</span>`
                        )
                        .join("")}

                </div>

            </div>

        </div>

    </div>


    <div class="section-card mt-4">

        <h5>
            Candidate Evaluation Summary
        </h5>

        <p id="summaryText">
            ${summaryText}
        </p>

    </div>

    `;

    renderChart(
        matchedSkills,
        missingCount
    );

}


/* ==========================
   Chart Rendering
========================== */

function renderChart(
    matched,
    missing
) {

    const ctx =
        document
            .getElementById("skillsChart");

    if (!ctx) return;

    if (skillsChart) {

        skillsChart.destroy();

    }

    skillsChart = new Chart(ctx, {

        type: "doughnut",

        data: {

            labels: [
                "Detected Skills",
                "Missing Skills"
            ],

            datasets: [

                {

                    data: [
                        matched,
                        missing
                    ]

                }

            ]

        },

        options: {

            responsive: true,

            plugins: {

                legend: {

                    position: "bottom"

                }

            }

        }

    });

}