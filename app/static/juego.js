const panel = document.querySelector("#juego-memoria");

if (panel) {
  const actividadId = panel.dataset.actividadId;
  const tablero = document.querySelector("#tablero");
  const mensaje = document.querySelector("#mensaje-juego");
  const resultado = document.querySelector("#resultado-juego");
  const contador = document.querySelector("#contador-cartas");
  const seleccionadas = [];
  const descubiertas = new Set();
  const parejasFallidas = new Set();
  let totalParejas = 0;
  let parejasAlPrimerIntento = 0;
  let inicio = Date.now();
  let bloqueado = false;

  async function enviar(url, datos) {
    const respuesta = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(datos),
    });
    if (!respuesta.ok) throw new Error(`No se pudo guardar el resultado (${respuesta.status}).`);
    return respuesta.json();
  }

  function barajar(cartas) {
    for (let indice = cartas.length - 1; indice > 0; indice -= 1) {
      const otro = Math.floor(Math.random() * (indice + 1));
      [cartas[indice], cartas[otro]] = [cartas[otro], cartas[indice]];
    }
    return cartas;
  }

  function crearCarta(pareja, tipo, indice) {
    const boton = document.createElement("button");
    boton.type = "button";
    boton.className = "memory-card is-hidden";
    boton.dataset.preguntaId = pareja.pregunta_id;
    boton.dataset.tipo = tipo;
    boton.dataset.pareja = indice;
    boton.textContent = "?";
    boton.setAttribute("aria-label", "Carta oculta");
    boton.addEventListener("click", () => {
      voltear(boton).catch((error) => {
        mensaje.textContent = error.message;
        bloqueado = false;
      });
    });
    return boton;
  }

  async function registrarResultado(preguntaId, primerIntento) {
    await enviar("/api/memoria/resultado", {
      pregunta_id: Number(preguntaId),
      primer_intento: primerIntento,
    });
  }

  async function completarSiTermino() {
    if (descubiertas.size !== totalParejas * 2) return;
    contador.textContent = "¡Tablero completado!";
    mensaje.textContent = "¡Encontraste todas las parejas!";
    const segundos = Math.max(0, Math.floor((Date.now() - inicio) / 1000));
    const intento = await enviar("/api/intentos", {
      actividad_id: Number(actividadId),
      aciertos: parejasAlPrimerIntento,
      total: totalParejas,
      duracion_segundos: segundos,
    });
    resultado.hidden = false;
    resultado.textContent = `¡Terminaste! ${intento.aciertos} de ${intento.total} parejas al primer intento.`;
  }

  async function voltear(carta) {
    if (bloqueado || carta.disabled || seleccionadas.includes(carta)) return;
    carta.classList.remove("is-hidden");
    carta.textContent = carta.dataset.tipo === "pregunta"
      ? carta.dataset.enunciado
      : carta.dataset.respuesta;
    carta.setAttribute("aria-label", carta.textContent);
    seleccionadas.push(carta);
    if (seleccionadas.length !== 2) return;

    bloqueado = true;
    const [primera, segunda] = seleccionadas;
    const esPareja = primera.dataset.preguntaId === segunda.dataset.preguntaId
      && primera.dataset.tipo !== segunda.dataset.tipo;

    if (esPareja) {
      primera.disabled = true;
      segunda.disabled = true;
      primera.classList.add("is-matched");
      segunda.classList.add("is-matched");
      descubiertas.add(primera);
      descubiertas.add(segunda);
      const preguntaId = primera.dataset.preguntaId;
      const primerIntento = !parejasFallidas.has(preguntaId);
      if (primerIntento) parejasAlPrimerIntento += 1;
      await registrarResultado(preguntaId, primerIntento);
      mensaje.textContent = primerIntento ? "¡Muy bien, pareja al primer intento!" : "¡Pareja encontrada!";
      seleccionadas.length = 0;
      bloqueado = false;
      await completarSiTermino();
      return;
    }

    mensaje.textContent = "No coinciden. ¡Intenta otra vez!";
    const idsFallidos = seleccionadas.map((cartaActual) => cartaActual.dataset.preguntaId);
    idsFallidos.forEach((id) => parejasFallidas.add(id));
    await Promise.all(idsFallidos.map((id) => registrarResultado(id, false)));
    window.setTimeout(() => {
      seleccionadas.forEach((cartaActual) => {
        cartaActual.classList.add("is-hidden");
        cartaActual.textContent = "?";
        cartaActual.setAttribute("aria-label", "Carta oculta");
      });
      seleccionadas.length = 0;
      bloqueado = false;
    }, 850);
  }

  async function iniciar() {
    const respuesta = await fetch(`/api/actividades/${actividadId}/tablero`);
    if (!respuesta.ok) throw new Error(`No se pudo cargar el tablero (${respuesta.status}).`);
    const datos = await respuesta.json();
    totalParejas = datos.parejas.length;
    contador.textContent = `${totalParejas} parejas · 0 encontradas`;
    const cartas = [];
    datos.parejas.forEach((pareja, indice) => {
      const pregunta = crearCarta(pareja, "pregunta", indice);
      const respuestaCarta = crearCarta(pareja, "respuesta", indice);
      pregunta.dataset.enunciado = pareja.enunciado;
      respuestaCarta.dataset.respuesta = pareja.respuesta;
      cartas.push(pregunta, respuestaCarta);
    });
    barajar(cartas).forEach((carta) => tablero.append(carta));
    if (!totalParejas) {
      mensaje.textContent = "Esta actividad todavía no tiene parejas.";
      return;
    }
    tablero.addEventListener("click", () => {
      contador.textContent = `${totalParejas} parejas · ${descubiertas.size / 2} encontradas`;
    });
  }

  iniciar().catch((error) => {
    mensaje.textContent = error.message;
    mensaje.classList.add("notice");
  });
}
