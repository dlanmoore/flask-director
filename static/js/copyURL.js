const button = document.getElementById("copy-url-btn")

if (button && button.textContent.trim() === "Copy URL") {
    button.addEventListener("click", async() => {
        await navigator.clipboard.writeText(button.dataset.full_alias_link);
        button.textContent = "Copied!";
    })
}