
document.addEventListener("DOMContentLoaded", function () {

    const passwordInput = document.getElementById("passwordInput");
    const strengthText = document.getElementById("strengthText");
    const strengthBar = document.getElementById("strengthBar");

    if (!passwordInput || !strengthText || !strengthBar) {
        return;
    }
const togglePassword = document.getElementById("togglePassword");

if (togglePassword) {

    togglePassword.addEventListener("click", function () {

        if (passwordInput.type === "password") {

            passwordInput.type = "text";
            togglePassword.textContent = "Hide";

        } else {

            passwordInput.type = "password";
            togglePassword.textContent = "Show";

        }

    });

}
    passwordInput.addEventListener("input", function () {

        const password = passwordInput.value;
        let score = 0;

        if (password.length >= 12) score++;
        if (/[A-Z]/.test(password)) score++;
        if (/[a-z]/.test(password)) score++;
        if (/[0-9]/.test(password)) score++;
        if (/[^A-Za-z0-9]/.test(password)) score++;

        const levels = [
            "Very Weak",
            "Weak",
            "Medium",
            "Strong",
            "Very Strong",
            "Very Strong"
        ];

        const colors = [
            "#ef4444",
            "#f97316",
            "#eab308",
            "#22c55e",
            "#16a34a",
            "#16a34a"
        ];

        strengthText.textContent = password
            ? levels[score]
            : "Not entered";

        strengthBar.style.width = (score * 20) + "%";
        strengthBar.style.background = colors[score];

    });

});
