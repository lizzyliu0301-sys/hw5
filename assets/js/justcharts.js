async function renderCourseCharts() {
  window.hw5Views = [];
  const targets = Array.from(document.querySelectorAll("vegachart"));
  await Promise.all(targets.map(async (element, index) => {
    try {
      let spec;
      if (element.hasAttribute("schema-url")) {
        const response = await fetch(element.getAttribute("schema-url"));
        if (!response.ok) throw new Error("Chart JSON returned HTTP " + response.status);
        spec = await response.json();
      } else { spec = JSON.parse(element.textContent); }
      const result = await vegaEmbed(element, spec, {actions: false, renderer: "svg"});
      window.hw5Views[index] = result.view;
      element.dataset.ready = "true";
    } catch (error) {
      element.textContent = "Chart could not load. Check the assets/json paths. " + error.message;
      element.setAttribute("role", "alert");
      console.error(error);
    }
  }));
}
if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", renderCourseCharts);
} else { renderCourseCharts(); }
