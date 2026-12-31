
let loginChart = null;
let activityChart = null;
let alertChart = null;


// =====================================
// 1. LOGIN DISTRIBUTION DOUGHNUT CHART
// =====================================

function updateLoginChart(successful, failed) {

    const ctx = document.getElementById("loginChart");

    if (loginChart) {
        loginChart.data.datasets[0].data = [successful, failed];
        loginChart.update();
        return;
    }

    loginChart = new Chart(ctx, {
        type: "doughnut",

        data: {
            labels: ["Successful Logins", "Failed Logins"],
            datasets: [{
    data: [successful, failed],
    backgroundColor: [
        "#2DD4BF",  // Turquoise
        "#A78BFA"   // Violet
    ],
    borderColor: "#14233B",
    borderWidth: 4,
    hoverOffset: 8
}]

        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            plugins: {
                legend: {
                    position: "bottom",
                    labels: {
                        color: "#cbd5e1",
                        padding: 20
                    }
                }
            }
        }
    });
}


// =====================================
// 2. LOGIN ACTIVITY LINE GRAPH
// =====================================


function updateActivityChart(events) {

    // Group login events by minute
    const grouped = {};

    events.forEach(event => {

        if (!event.created_at) return;

        const minute = event.created_at.substring(0, 16);

        if (!grouped[minute]) {
            grouped[minute] = {
                successful: 0,
                failed: 0
            };
        }

        if (event.status === "SUCCESS") {
            grouped[minute].successful++;
        } else if (event.status === "FAILED") {
            grouped[minute].failed++;
        }
    });

    // Sort minutes chronologically
    const minutes = Object.keys(grouped).sort();

    const labels = minutes.map(minute => minute.substring(11, 16));

    const successfulData = minutes.map(
        minute => grouped[minute].successful
    );

    const failedData = minutes.map(
        minute => grouped[minute].failed
    );

    if (activityChart) {

        activityChart.data.labels = labels;
        activityChart.data.datasets[0].data = successfulData;
        activityChart.data.datasets[1].data = failedData;

        activityChart.options.scales.y.max = undefined;

        activityChart.update();
        return;
    }

    activityChart = new Chart(
        document.getElementById("activityChart"),
        {
            type: "line",

            data: {
                labels: labels,

                datasets: [
                    {
                        label: "Successful Logins",
                        data: successfulData,
                        borderColor: "#38BDF8",
                        backgroundColor: "#38BDF8",
                        tension: 0.35,
                        borderWidth: 3,
                        pointRadius: 4
                    },
                    {
                        label: "Failed Logins",
                        data: failedData,
                        borderColor: "#A78BFA",
                        backgroundColor: "#A78BFA",
                        tension: 0.35,
                        borderWidth: 3,
                        pointRadius: 4
                    }
                ]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                plugins: {
                    legend: {
                        labels: {
                            color: "#cbd5e1"
                        }
                    }
                },

                scales: {
                    x: {
                        ticks: {
                            color: "#94a3b8"
                        },
                        grid: {
                            color: "#26364d"
                        }
                    },

                    y: {
                        beginAtZero: true,
                        ticks: {
                            precision: 0,
                            color: "#94a3b8"
                        },
                        grid: {
                            color: "#26364d"
                        }
                    }
                }
            }
        }
    );
}


// =====================================
// 3. SECURITY ALERT SEVERITY BAR GRAPH
// =====================================


function updateAlertChart(alerts) {

    const high = alerts.filter(
        alert => alert.severity === "HIGH"
    ).length;

    const medium = alerts.filter(
        alert => alert.severity === "MEDIUM"
    ).length;

    const low = alerts.filter(
        alert => alert.severity === "LOW"
    ).length;

    const values = [high, medium, low];

    const maxValue = Math.max(3, ...values) + 1;

    if (alertChart) {

        alertChart.data.datasets[0].data = values;
        alertChart.options.scales.x.max = maxValue;

        alertChart.update();
        return;
    }

    alertChart = new Chart(
        document.getElementById("alertChart"),
        {
            type: "bar",

            data: {
                labels: [
                    "High Severity",
                    "Medium Severity",
                    "Low Severity"
                ],

                datasets: [{
                    label: "Detected Security Alerts",

                    data: values,

                    backgroundColor: [
                        "#FB7185",
                        "#FBBF24",
                        "#2DD4BF"
                    ],

                    borderRadius: 7,
                    borderSkipped: false,
                    barThickness: 28
                }]
            },

            options: {
                indexAxis: "y",

                responsive: true,
                maintainAspectRatio: false,

                plugins: {
                    legend: {
                        display: false
                    },

                    tooltip: {
                        backgroundColor: "#0B1220",
                        titleColor: "#67E8F9",
                        bodyColor: "#F1F5F9",
                        padding: 12
                    }
                },

                scales: {

                    x: {
                        beginAtZero: true,
                        max: maxValue,

                        ticks: {
                            color: "#94A3B8",
                            precision: 0,
                            stepSize: 1
                        },

                        grid: {
                            color: "#26364D"
                        }
                    },

                    y: {
                        ticks: {
                            color: "#E2E8F0"
                        },

                        grid: {
                            display: false
                        }
                    }
                }
            }
        }
    );
}



// =====================================
// 4. LOAD SECURITY ALERTS
// =====================================

async function loadSecurityAlerts() {

    const table = document.getElementById("alertsTable");

    try {

        const response = await fetch("/api/admin/alerts");

        if (!response.ok) {
            throw new Error("Unable to load security alerts");
        }

        const data = await response.json();

        const alerts = data.alerts || [];

        document.getElementById("securityAlerts").textContent =
            data.total_alerts ?? alerts.length;

        table.innerHTML = "";

        if (alerts.length === 0) {
            table.innerHTML =
                '<tr><td colspan="5">No security alerts detected yet.</td></tr>';
        } else {

            alerts.forEach(alert => {

                const row = document.createElement("tr");

                const values = [
                    alert.username,
                    alert.source_ip || "Unknown",
                    alert.alert_type,
                    alert.severity,
                    alert.created_at
                ];

                values.forEach((value, index) => {

                    const cell = document.createElement("td");

                    cell.textContent = value || "Unknown";

                    if (index === 3) {
                        cell.className =
                            "severity-" + String(value).toLowerCase();
                    }

                    row.appendChild(cell);
                });

                table.appendChild(row);
            });
        }

        updateAlertChart(alerts);

    } catch (error) {

        console.error("Alert loading error:", error);

        table.innerHTML =
            '<tr><td colspan="5">Could not load security alerts.</td></tr>';

        updateAlertChart([]);
    }
}


// =====================================
// 5. LOAD LOGIN ACTIVITY
// =====================================

async function loadSecurityData() {

    try {

        const response = await fetch("/api/admin/activity");

        if (!response.ok) {
            throw new Error("Unable to load security data");
        }

        const data = await response.json();

        const events = data.events || [];

        const successful = data.summary.successful || 0;
        const failed = data.summary.failed || 0;

        // Update summary cards

        document.getElementById("totalAttempts").textContent =
            data.summary.total || 0;

        document.getElementById("successfulLogins").textContent =
            successful;

        document.getElementById("failedLogins").textContent =
            failed;

        // Update login distribution graph

        updateLoginChart(successful, failed);

        // Update login activity graph

        updateActivityChart(events);

        // Update activity table

        const table = document.getElementById("activityTable");

        table.innerHTML = "";

        if (events.length === 0) {

            table.innerHTML =
                '<tr><td colspan="4">No login activity yet.</td></tr>';

        } else {

            events.forEach(event => {

                const row = document.createElement("tr");

                const values = [
                    event.username,
                    event.status,
                    event.source_ip || "Unknown",
                    event.created_at
                ];

                values.forEach((value, index) => {

                    const cell = document.createElement("td");

                    cell.textContent = value || "Unknown";

                    if (index === 1) {

                        cell.className =
                            event.status === "SUCCESS"
                                ? "success"
                                : "failed";
                    }

                    row.appendChild(cell);
                });

                table.appendChild(row);
            });
        }

    } catch (error) {

        console.error("Login activity error:", error);

        document.getElementById("activityTable").innerHTML =
            '<tr><td colspan="4">Could not connect to backend.</td></tr>';
    }
}


// =====================================
// 6. AUTOMATIC DASHBOARD REFRESH
// =====================================

async function refreshDashboard() {

    await loadSecurityData();
    await loadSecurityAlerts();

}

// Initial load
refreshDashboard();

// Refresh every 5 seconds
setInterval(refreshDashboard, 5000);
