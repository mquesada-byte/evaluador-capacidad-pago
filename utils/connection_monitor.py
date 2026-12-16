import streamlit.components.v1 as components


def mostrar_semaforo():
    components.html(
        """
        <div id="semaforo" style="
            font-family: Arial, sans-serif;
            font-size: 14px;
            font-weight: bold;
            padding: 8px 12px;
            border-radius: 8px;
            background-color: #e3f2fd;
            color: #1565c0;
        ">
            🔵 Verificando conexión...
        </div>

        <div id="alerta" role="alert" style="
            display: none;
            font-family: Arial, sans-serif;
            font-size: 13px;
            color: #b71c1c;
            background-color: #ffebee;
            padding: 10px;
            margin-top: 5px;
            border-radius: 8px;
        ">
            <strong>Se perdió la conexión con Credimujer.</strong>
            <br>
            Detenga el ingreso de información.
            No cierre ni actualice la página.
        </div>

        <script>
            let fallos = 0;
            let desconectado = false;

            const semaforo = document.getElementById("semaforo");
            const alerta = document.getElementById("alerta");

            function actualizar(texto, fondo, color, mostrarAlerta) {
                semaforo.textContent = texto;
                semaforo.style.backgroundColor = fondo;
                semaforo.style.color = color;
                alerta.style.display = mostrarAlerta ? "block" : "none";
            }

            async function verificarConexion() {
                const controlador = new AbortController();

                const timeout = setTimeout(
                    () => controlador.abort(), 2000
                );

                try {
                    const respuesta = await fetch(
                        "/_stcore/health?t=" + Date.now(),
                        {
                            cache: "no-store",
                            signal: controlador.signal
                        }
                    );

                    if (!respuesta.ok) {
                        throw new Error("Servidor no disponible");
                    }

                    const contenido = await respuesta.text();

                    if (contenido.trim().toLowerCase() !== "ok") {
                        throw new Error("Respuesta inesperada");
                    }

                    fallos = 0;

                    if (desconectado) {
                        actualizar(
                            "🟢 Servidor accesible nuevamente",
                            "#e8f5e9", "#1b5e20", false
                        );
                    } else {
                        actualizar(
                            "🟢 Servidor conectado",
                            "#e8f5e9", "#1b5e20", false
                        );
                    }

                } catch (error) {
                    fallos++;

                    if (fallos >= 3 || !navigator.onLine) {
                        desconectado = true;

                        actualizar(
                            "🔴 Sin conexión",
                            "#ffebee", "#b71c1c", true
                        );

                    } else {
                        actualizar(
                            "🟡 Conexión inestable",
                            "#fff8e1", "#e65100", false
                        );
                    }

                } finally {
                    clearTimeout(timeout);
                    setTimeout(verificarConexion, 3000);
                }
            }

            window.addEventListener("offline", function () {
                desconectado = true;

                actualizar(
                    "🔴 Sin conexión",
                    "#ffebee", "#b71c1c", true
                );
            });


            verificarConexion();

            // Posición flotante del semáforo
            const marco = window.frameElement;

            if (marco) {
                Object.assign(marco.style, {
                    position: "fixed",
                    top: "65px",
                    right: "25px",
                    width: "320px",
                    height: "150px",
                    zIndex: "99999",
                    border: "none",
                    background: "transparent"
                });
            }
        </script>

        <style>
            body {
                margin: 0;
                padding: 0;
                background: transparent;
            }
        </style>
        """,
        height=0,
        scrolling=False
    )


