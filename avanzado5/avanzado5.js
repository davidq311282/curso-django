const filtro = document.querySelector("#filtro-av");
const checkOcultar = document.querySelector("#ocultar-agotados");
 
function aplicarFiltros() {
    const texto = filtro.value.toLowerCase();
    document.querySelectorAll(".libro-av").forEach(function (libro) {
        const coincide = libro.dataset.titulo.toLowerCase().includes(texto);
        const agotado = libro.dataset.disponible === "false";
        const ocultar = !coincide || (checkOcultar.checked && agotado);
        libro.style.display = ocultar ? "none" : "";
    });
}
 
filtro.value = localStorage.getItem("avanzado5_texto") || "";
checkOcultar.checked = localStorage.getItem("avanzado5_ocultar") === "true";
aplicarFiltros();
 
filtro.addEventListener("input", function () {
    localStorage.setItem("avanzado5_texto", filtro.value);
    aplicarFiltros();
});
 
checkOcultar.addEventListener("change", function () {
    localStorage.setItem("avanzado5_ocultar", checkOcultar.checked);
    aplicarFiltros();
});