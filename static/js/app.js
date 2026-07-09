document.addEventListener("DOMContentLoaded", () => {
    const html = document.documentElement;
    const savedTheme = localStorage.getItem("theme");
    if (savedTheme) html.dataset.theme = savedTheme;

    document.getElementById("themeToggle")?.addEventListener("click", () => {
        html.dataset.theme = html.dataset.theme === "dark" ? "light" : "dark";
        localStorage.setItem("theme", html.dataset.theme);
    });

    document.querySelectorAll(".password-toggle").forEach((button) => {
        button.addEventListener("click", () => {
            const input = button.closest(".input-group").querySelector("input");
            input.type = input.type === "password" ? "text" : "password";
            button.querySelector("i").className = input.type === "password" ? "bi bi-eye" : "bi bi-eye-slash";
        });
    });

    document.querySelectorAll("input[type='file']").forEach((input) => {
        input.addEventListener("change", () => {
            if (input.files.length) input.insertAdjacentHTML("afterend", `<small class="text-muted">Selected: ${input.files[0].name}</small>`);
        });
    });

    document.querySelectorAll(".loading-btn").forEach((button) => {
        button.closest("form")?.addEventListener("submit", () => {
            button.disabled = true;
            button.innerHTML = `<span class="spinner-border spinner-border-sm"></span> Predicting...`;
        });
    });

    setTimeout(() => {
        document.querySelectorAll(".toast").forEach((toast) => toast.classList.remove("show"));
    }, 3500);
});
