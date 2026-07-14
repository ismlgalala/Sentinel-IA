async function enviarMensaje() {

    const pregunta = document.getElementById("pregunta").value;

    if (pregunta.trim() === "") return;

    try {

        const respuesta = await fetch("http://127.0.0.1:8000/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                pregunta: pregunta
            })
        });

        const datos = await respuesta.json();

        document.getElementById("respuesta").innerHTML = datos.respuesta;

        // Limpiar el cuadro
        document.getElementById("pregunta").value = "";

        // Volver a escribir inmediatamente
        document.getElementById("pregunta").focus();

    } catch (error) {

        document.getElementById("respuesta").innerHTML =
        "Error: No se pudo conectar con Sentinel IA.";

        console.log(error);

    }

}