const button = document.getElementById("generateBtn");
const result = document.getElementById("result");

button.addEventListener("click", async function () {
    result.textContent = "Generating your build...";

    try {
        const response = await fetch("/generate");
        const build = await response.json();

        result.textContent = Object.entries(build)
            .map(([key, value]) => `${key}: ${value}`)
            .join("\n");

    } catch (error) {
        result.textContent = "Something went wrong!";
        console.error(error);
    }
});