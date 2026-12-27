const button = document.getElementById("generateBtn");
const result = document.getElementById("result");
const difficulty = document.getElementById("difficulty");

button.addEventListener("click", async function () {
    result.textContent = "Generating your build...";

    try {
        const response = await fetch(`/generate?difficulty=${difficulty.value}`);
        const build = await response.json();

        result.innerHTML = Object.entries(build)
            .map(([key, value]) => `${key}: ${value}`)
            .join("\n");

    } catch (error) {
        result.textContent = "Something went wrong!";
        console.error(error);
    }
});