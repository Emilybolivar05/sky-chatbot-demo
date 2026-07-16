// ==========================
// ELEMENTOS
// ==========================

const skyBubble = document.getElementById("sky-bubble");

const chatButton = document.getElementById("chat-button");

const chatWindow = document.getElementById("chat-window");

const closeChat = document.getElementById("close-chat");

let saludoMostrado = false;


closeChat.onclick = function(){

    chatWindow.style.display="none";

    mostrarBurbuja();

};

const input = document.getElementById("user-input");

const messages = document.getElementById("messages");

// Evita que clicks dentro del chat
// cierren la ventana

chatWindow.addEventListener(
    "click",
    function(event){

        event.stopPropagation();

    }
);

// ==========================
// ABRIR / CERRAR CHAT
// ==========================

chatButton.onclick = function(){

     console.log("CLICK EN BOTÓN");

    if(chatWindow.style.display === "flex"){

        chatWindow.style.display = "none";

        mostrarBurbuja();

   }else{


    chatWindow.style.display = "flex";
    ocultarBurbuja();

    if(!saludoMostrado){
    renderWelcome();
    saludoMostrado = true;
    }

}

};


// ==========================
// ENVIAR MENSAJE
// ==========================

async function sendMessage(){

    const texto = input.value.trim();
    if(texto === "") return;

    // USER MESSAGE
    renderUser(texto);
    input.value = "";

// Mostrar indicador de escritura
    const typing = document.createElement("div");
    typing.className = "sky-message";

    typing.innerHTML = `
        <div class="sky-avatar-chat">
            <img src="/static/miniLogo.png" alt="SKY">
        </div>

        <div class="sky-bubble typing-bubble">
            <div class="typing-dots">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>
    `;

    messages.appendChild(typing);
    scrollToBottom();

    try {

        const respuesta = await fetch("/chat", {
            method:"POST",
            headers:{ "Content-Type":"application/json" },
            body: JSON.stringify({ mensaje: texto })
        });

        const data = await respuesta.json();

        typing.remove();

    if(Array.isArray(data.respuesta)){

    data.respuesta.forEach((mensaje, index)=>{

        setTimeout(()=>{

            renderBot(mensaje);

        }, index * 700);

    });


    if(data.fallback){

        setTimeout(()=>{

            agregarBotonesAyuda();

            agregarBotonRepresentante();

        }, data.respuesta.length * 700 + 300);

    }


}else{

    renderBot(data.respuesta);


    if(data.fallback){

        setTimeout(()=>{

            agregarBotonesAyuda();

            agregarBotonRepresentante();

        }, 500);

    }

}

    } catch (error) {

        typing.remove();

        renderBot("Error al conectar con SKY.");

        console.error(error);
    }
}

// ==========================
// MOSTRAR MENSAJES
// ==========================

// ==========================
// MENSAJES SKY
// ==========================
function crearMensajeSky(contenido){

    const div = document.createElement("div");

    div.className = "sky-message";

    div.innerHTML = `
        <div class="sky-avatar-chat">
            <img src="/static/miniLogo.png" alt="SKY">
        </div>

        ${contenido}
    `;

    messages.appendChild(div);

    scrollToBottom();

}

function renderUser(texto){
    const div = document.createElement("div");
    div.className = "sky-user-message";
    
    div.innerHTML = `
    <div class="sky-user-text">
        ${texto}
    </div>
`;

    messages.appendChild(div);
    scrollToBottom();
}

function renderBot(texto){

    texto = texto.trim();

    crearMensajeSky(`

        <div class="sky-bubble">

            ${texto.replace(/\n/g,"<br>")}

        </div>

    `);

}

function renderWelcome(){

    crearMensajeSky(`

        <div class="sky-bubble sky-welcome">

            <div class="sky-text">

                Hello, I'm SKY.<br><br>

                SANSA Airlines virtual assistant.<br><br>

                I can help you with:

            </div>


            <div class="quick-actions-inline">


                <button class="quick-chip" onclick="quickQuick('Reservas','Reservations / Reservas')">
                    Reservations / Reservas
                </button>


                <button class="quick-chip" onclick="quickQuick('Equipaje','Baggage / Equipaje')">
                    Baggage / Equipaje
                </button>


                <button class="quick-chip" onclick="quickQuick('Mascotas','Pets / Mascotas')">
                    Pets / Mascotas
                </button>


                <button class="quick-chip" onclick="quickQuick('Destinos','Destinations / Destinos')">
                    Destinations / Destinos
                </button>


            </div>


        </div>

    `);

}

// ==========================
// BOTÓN REPRESENTANTE
// ==========================

function agregarBotonRepresentante(){


    const boton = document.createElement(
        "button"
    );


    boton.innerText =
    "Contact SANSA representative";


    boton.className =
    "agent-button";



    boton.onclick = function(event){

         event.stopPropagation();


        mostrarFormulario();


        boton.remove();


    };



    messages.appendChild(
        boton
    );


    messages.scrollTop =
    messages.scrollHeight;

}

function agregarBotonesAyuda(){

    const botones = document.createElement("div");

botones.className = "sky-message";

botones.innerHTML = `
<div class="sky-avatar-chat">
    <img src="/static/miniLogo.png" alt="SKY">
</div>

<div class="sky-bubble sky-welcome">

    <div class="sky-text">
        Choose an option / Selecciona una opción:
    </div>

    <div class="quick-actions-inline">

        <button class="quick-chip"
        onclick="quickQuick('Reservas','Reservations / Reservas')">
            Reservations / Reservas
        </button>

        <button class="quick-chip"
        onclick="quickQuick('Equipaje','Baggage / Equipaje')">
            Baggage / Equipaje
        </button>

        <button class="quick-chip"
        onclick="quickQuick('Mascotas','Pets / Mascotas')">
            Pets / Mascotas
        </button>

        <button class="quick-chip"
        onclick="quickQuick('Destinos','Destinations / Destinos')">
            Destinations / Destinos
        </button>

    </div>

</div>
`;

    messages.appendChild(botones);
    scrollToBottom();

}

function mostrarFormulario(){


    const formulario = document.createElement(
        "div"
    );


    formulario.className =
    "contact-form";



    formulario.innerHTML = `


    <h3>
    Assistance Request ✈️
    </h3>


    <input
    id="nombre"
    type="text"
    placeholder="Name"
    >

    <input
    id="correo"
    type="email"
    placeholder="Email"
    >

    <input
    id="telefono"
    type="tel"
    placeholder="Phone number (include country code)"
    oninput="this.value=this.value.replace(/[^0-9+\-\s]/g,'')"
    >

    <textarea
    id="comentario"
    placeholder="How can we help you?"
    ></textarea>

    <div id="errorFormulario" class="error-formulario"></div>


    <button
    id="btnEnviar"
    >
    Send request
    </button>


    `;

    messages.appendChild(
    formulario
    );

    const botonEnviar =
    formulario.querySelector("#btnEnviar");

    botonEnviar.onclick = enviarFormulario;

    messages.scrollTop =
    messages.scrollHeight;


}


function enviarFormulario(){
    const nombre =
    document.getElementById("nombre").value.trim();

    const correo =
        document.getElementById("correo").value.trim();

    const telefono =
        document.getElementById("telefono").value.trim();

    const comentario =
        document.getElementById("comentario").value.trim();

    const error =
        document.getElementById("errorFormulario");

    if(!nombre || !correo || !telefono || !comentario){

        error.innerText =
        "Please complete all fields.";

        return;

}
  const correoValido =
    /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if(!correoValido.test(correo)){

    error.innerText =
    "Please enter a valid email address.";

    return;


}

    const formulario =
    document.querySelector(".contact-form");

formulario.remove();

renderBot(
    `
Your request has been submitted.

A SANSA representative will contact you soon.
`
);

setTimeout(() => {

    renderBot(
        `
Tu solicitud ha sido enviada.

Un representante de SANSA se pondrá en contacto contigo pronto.
`
    );

}, 700);

}

// ==========================
// ENVIAR CON ENTER
// ==========================

input.addEventListener(
    "keypress",
    function(event){

        if(event.key === "Enter"){

            sendMessage();

        }

    }
);

document.addEventListener(
"click",
function(event){


if(
chatWindow.style.display === "flex" &&
!chatWindow.contains(event.target) &&
!chatButton.contains(event.target)

){

chatWindow.style.display="none";

mostrarBurbuja();

}


});
function ocultarBurbuja(){

    skyBubble.style.display = "none";

}

function mostrarBurbuja(){


    setTimeout(function(){


        if(chatWindow.style.display !== "flex"){

            skyBubble.style.display = "block";

        }

    },3000);

}

// ==========================
// UTILIDADES
// ==========================

function quickQuick(valor, textoMostrar){

    renderUser(textoMostrar);

const respuestas = {
    "Reservas": {
        es: `
    Puedes gestionar tu reserva ingresando tu código de vuelo en SANSA.
        `,
        en: `
    You can manage your reservation using your booking code on SANSA.
    `
    },


    "Equipaje": {
        es: `
    Equipaje permitido:

    • Artículo personal: 30 x 50 x 20 cm
    • Peso máximo: 4.5 kg (10 libras)

    Exceso de peso puede generar cargos adicionales.
        `,
        en: `
    Allowed baggage:

    • Personal item: 30 x 50 x 20 cm
    • Maximum weight: 4.5 kg (10 lbs)

    Excess weight may have additional fees.
    `
    },


    "Mascotas": {
        es: `
    Viaje con mascotas:

    • Peso máximo: 40 kg
    • Vacunas y certificado de salud requeridos
    • Perros guía sin costo adicional
        `,
        en: `
    Traveling with pets:

    • Maximum weight: 40 kg
    • Vaccination records and health certificate required
    • Guide dogs travel free of charge
    `
    },


    "Destinos": {
        es: `
    SANSA ofrece vuelos nacionales y regionales.
        `,
        en: `
    SANSA offers domestic and regional flights.
    `
    }

};
    setTimeout(() => {

    if(respuestas[valor]){

    // Primero inglés
    renderBot(
        respuestas[valor].en
    );


    // Luego español
    setTimeout(() => {

        renderBot(
            respuestas[valor].es
        );

    }, 700);



} else {

    renderBot(
        "I can help you with flights, baggage, pets and reservations."
    );

}

    }, 300); 
}


function scrollToBottom(){

    messages.scrollTo({

        top: messages.scrollHeight,
        behavior: "smooth"

    });

}