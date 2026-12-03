// Autor: David Quesada
// CALCULADORA DE IVA: calcula en el navegador el precio con el 4 % de IVA,
// sin recargar la página.

// Elementos de la página con los que trabajamos
const campo = document.querySelector("#precio");
const boton = document.querySelector("#calcular");
const resultado = document.querySelector("#resultado");

// Al pulsar el botón se ejecuta esta función
boton.addEventListener("click", function () {
    // Convierte el texto del campo en número decimal
    const precio = parseFloat(campo.value);

    // Si el campo está vacío o no es un número, avisa y no calcula
    if (isNaN(precio)) {
        resultado.textContent = "Escribe un precio válido.";
        return;
    }

    // Precio con el 4 % de IVA: precio + 4 % del precio
    const conIva = precio * 1.04;

    // Escribe el resultado con 2 decimales
    resultado.textContent = "Precio con IVA (4 %): " + conIva.toFixed(2) + " €";
});
