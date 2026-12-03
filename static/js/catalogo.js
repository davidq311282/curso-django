const libros = document.querySelectorAll(".libro");
const lista = document.querySelector("#lista");
const filtro = document.querySelector("#filtro");
const botonOcultar = document.querySelector("#ocultar");

const aviso = document.createElement("p");

function actualizarAviso() {
    const total = document.querySelectorAll(".libro").length;
    aviso.textContent = "Hay " + total + " libros en esta página";
}

actualizarAviso();
lista.before(aviso);
botonOcultar.addEventListener("click", function () {

    libros.forEach(function (libro) {
        if (libro.dataset.disponible === "false") {
            libro.remove();
        }
    });
    actualizarAviso();
});

filtro.addEventListener("input", function () {
    const texto = filtro.value.toLowerCase();
    document.querySelectorAll(".libro").forEach(function (libro) {
        const titulo = libro.dataset.titulo.toLowerCase();
        if (titulo.includes(texto)) {
            libro.style.display = "";
        } else {
            libro.style.display = "none";
        }
    });
});