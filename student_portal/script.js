
// ========================================
// 1. COMMON LOGIN - ADMIN AND STUDENT
// ========================================

const loginForm = document.getElementById("loginForm");

if (loginForm) {

    loginForm.addEventListener("submit", async function (event) {

        event.preventDefault();

        const username = document.getElementById("username").value.trim();
        const password = document.getElementById("password").value;
        const message = document.getElementById("message");

        message.style.color = "blue";
        message.textContent = "Checking login...";

        try {

            const response = await fetch("/api/login", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    username: username,
                    password: password
                })

            });

            const result = await response.json();

            if (response.ok) {

                message.style.color = "green";
                message.textContent = result.message;

                // Redirect according to account role
                if (result.redirect_url) {

                    window.location.href = result.redirect_url;

                } else {

                    message.textContent =
                        "Login successful, but redirect URL is missing.";

                }

            } else {

                message.style.color = "red";
                message.textContent = result.message;

            }

        } catch (error) {

            console.error("Login error:", error);

            message.style.color = "red";
            message.textContent = "Cannot connect to the server.";

        }

    });

}


// ========================================
// 2. STUDENT DASHBOARD LOGIN CHECK
// ========================================

const studentName = document.getElementById("studentName");

if (studentName) {

    fetch("/api/me")

        .then(response => {

            if (!response.ok) {

                window.location.href = "/login";
                return null;

            }

            return response.json();

        })

        .then(data => {

            if (data) {

                studentName.textContent = data.student_name;

            }

        })

        .catch(error => {

            console.error("Session error:", error);

            window.location.href = "/login";

        });

}


// ========================================
// 3. LOGOUT
// ========================================

async function logout() {

    try {

        await fetch("/api/logout", {
            method: "POST"
        });

        window.location.href = "/login";

    } catch (error) {

        console.error("Logout error:", error);

        window.location.href = "/login";

    }

}
