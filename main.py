<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>PaintOS Estable</title>
    <style>
        * { box-sizing: border-box; font-family: 'Tahoma', sans-serif; font-size: 12px; user-select: none; }
        body, html { margin: 0; padding: 0; height: 100%; overflow: hidden; background-color: #008080; }
        #desktop { width: 100%; height: calc(100% - 40px); position: relative; padding: 20px; }
        .icon { width: 70px; text-align: center; color: white; cursor: pointer; float: left; margin-right: 20px; text-shadow: 1px 1px black; }
        .window { position: absolute; background: #c0c0c0; border: 2px solid; border-color: #fff #0a0a0a #0a0a0a #fff; padding: 3px; display: none; z-index: 10; }
        .title-bar { background: #000080; color: white; padding: 4px 6px; font-weight: bold; display: flex; justify-content: space-between; align-items: center; }
        .close-btn { background: #c0c0c0; color: black; border: 1px solid; border-color: #fff #0a0a0a #0a0a0a #fff; min-width: 16px; text-align: center; cursor: pointer; }
        .window-body { background: white; margin-top: 4px; border: 2px solid; border-color: #0a0a0a #fff #fff #0a0a0a; padding: 10px; }
        #canvas { border: 1px solid black; background: white; cursor: crosshair; display: block; }
        #notepad-text { width: 100%; height: 120px; resize: none; border: none; outline: none; user-select: text; }
        #calc-screen { width: 100%; text-align: right; margin-bottom: 10px; padding: 5px; background: white; border: 2px solid inset; font-family: monospace; font-size: 16px; }
        .calc-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5px; }
        .calc-grid button, .ie-btn { background: #c0c0c0; border: 2px solid; border-color: #fff #0a0a0a #0a0a0a #fff; padding: 5px; cursor: pointer; }
        .ie-container { display: flex; gap: 10px; height: 200px; }
        .ie-sidebar { width: 140px; display: flex; flex-direction: column; gap: 3px; overflow-y: auto; }
        .ie-content { flex: 1; background: #fff; padding: 10px; border: 1px solid #808080; overflow-y: auto; user-select: text; }
        #taskbar { position: absolute; bottom: 0; width: 100%; height: 40px; background: #c0c0c0; border-top: 2px solid #fff; display: flex; align-items: center; padding: 0 5px; justify-content: space-between; z-index: 100; }
        #start-btn, .ctrl-btn { font-weight: bold; background: #c0c0c0; border: 2px solid; border-color: #fff #0a0a0a #0a0a0a #fff; padding: 4px 12px; cursor: pointer; }
    </style>
</head>
<body>

<div id="desktop">
    <div class="icon" onclick="openWin('win-paint')">🎨<br>Paint</div>
    <div class="icon" onclick="openWin('win-notes')">📝<br>Notas</div>
    <div class="icon" onclick="openWin('win-calc')">🧮<br>Calculadora</div>
    <div class="icon" onclick="openWin('win-ie')">🌐<br>IE Explorer</div>

    <!-- PAINT -->
    <div id="win-paint" class="window" style="top:20px; left:150px; width:330px;">
        <div class="title-bar"><span>🎨 PaintOS</span><button class="close-btn" onclick="closeWin('win-paint')">X</button></div>
        <div class="window-body" style="background:#808080;">
            <canvas id="canvas" width="290" height="180"></canvas>
            <div style="margin-top:8px; display:flex; justify-content:space-between;">
                <button onclick="clearCanvas()" class="ie-btn">Borrar todo</button>
                <input type="color" id="paint-color" value="#000000">
            </div>
        </div>
    </div>

    <!-- BLOC DE NOTAS -->
    <div id="win-notes" class="window" style="top:60px; left:180px; width:280px;">
        <div class="title-bar"><span>📝 Bloc de Notas</span><button class="close-btn" onclick="closeWin('win-notes')">X</button></div>
        <div class="window-body"><textarea id="notepad-text" placeholder="Escribe libremente aquí..."></textarea></div>
    </div>

    <!-- CALCULADORA -->
    <div id="win-calc" class="window" style="top:100px; left:210px; width:200px;">
        <div class="title-bar"><span>🧮 Calculadora</span><button class="close-btn" onclick="closeWin('win-calc')">X</button></div>
        <div class="window-body">
            <input id="calc-screen" type="text" readonly value="0">
            <div class="calc-grid">
                <button onclick="pressCalc('7')">7</button><button onclick="pressCalc('8')">8</button><button onclick="pressCalc('9')">9</button><button onclick="pressCalc('/')">/</button>
                <button onclick="pressCalc('4')">4</button><button onclick="pressCalc('5')">5</button><button onclick="pressCalc('6')">6</button><button onclick="pressCalc('*')">*</button>
                <button onclick="pressCalc('1')">1</button><button onclick="pressCalc('2')">2</button><button onclick="pressCalc('3')">3</button><button onclick="pressCalc('-')">-</button>
                <button onclick="pressCalc('0')">0</button><button onclick="pressCalc('C')">C</button><button onclick="pressCalc('=')">=</button><button onclick="pressCalc('+')">+</button>
            </div>
        </div>
    </div>

    <!-- INTERNET EXPLORER -->
    <div id="win-ie" class="window" style="top:40px; left:250px; width:480px;">
        <div class="title-bar"><span>🌐 Internet Explorer (10 Opciones)</span><button class="close-btn" onclick="closeWin('win-ie')">X</button></div>
        <div class="window-body">
            <div class="ie-container">
                <div class="ie-sidebar" id="ie-menu"></div>
                <div class="ie-content" id="ie-viewport"><h3>Inicio del Navegador</h3><p>Elige un botón de la lista izquierda para cargar la información.</p></div>
            </div>
        </div>
    </div>
</div>

<div id="taskbar">
    <button id="start-btn" onclick="alert('PaintOS v1.0 - Hecho para emular')">Inicio</button>
    <button class="ctrl-btn" style="color:red;" onclick="location.reload()">🔄 Reiniciar Sistema</button>
</div>

<script>
    function openWin(id) { 
        document.querySelectorAll('.window').forEach(w => w.style.zIndex = "10");
        const w = document.getElementById(id); w.style.display = 'block'; w.style.zIndex = "20"; 
    }
    function closeWin(id) { document.getElementById(id).style.display = 'none'; }

    // Corrección Paint (Anti-congelamiento)
    const canvas = document.getElementById('canvas'); const ctx = canvas.getContext('2d'); let drawing = false;
    canvas.addEventListener('mousedown', () => drawing = true);
    window.addEventListener('mouseup', () => { drawing = false; ctx.beginPath(); });
    canvas.addEventListener('mousemove', (e) => { 
        if(!drawing) return; 
        ctx.lineWidth = 3; ctx.lineCap = 'round'; ctx.strokeStyle = document.getElementById('paint-color').value;
        ctx.lineTo(e.offsetX, e.offsetY); ctx.stroke(); ctx.beginPath(); ctx.moveTo(e.offsetX, e.offsetY);
    });
    function clearCanvas() { ctx.clearRect(0, 0, canvas.width, canvas.height); }

    // Calculadora
    let calcVal = "";
    function pressCalc(v) {
        let s = document.getElementById('calc-screen');
        if(v === 'C') { calcVal = ""; s.value = "0"; }
        else if(v === '=') { try { s.value = eval(calcVal) || 0; calcVal = s.value; } catch { s.value = "Error"; calcVal = ""; } }
        else { calcVal += v; s.value = calcVal; }
    }

    // Base de Datos Estática IE
    const db10 = [
        {t: "1. Píxeles", c: "<h3>Concepto</h3><p>Un píxel es la menor unidad de color en pantallas digitales.</p>"},
        {t: "2. Louvre", c: "<h3>Louvre</h3><p>Cargando datos virtuales de la Mona Lisa... Éxito.</p>"},
        {t: "3. BMP a PNG", c: "<h3>Formatos</h3><p>BMP no tiene compresión. PNG comprime sin perder calidad.</p>"},
        {t: "4. Windows 95", c: "<h3>Sistema</h3><p>Lanzado en 1995. Trajo la arquitectura de escritorio moderna.</p>"},
        {t: "5. Juegos Retro", c: "<h3>Diversión</h3><p>El Buscaminas evitaba el aburrimiento en oficinas antiguas.</p>"},
        {t: "6. El Disquete", c: "<h3>Hardware</h3><p>Discos magnéticos portátiles con espacio límite de 1.44 MB.</p>"},
        {t: "7. Geometría", c: "<h3>Ecuaciones</h3><p>Área de rectángulo = Base x Altura. Calcúlalo en la app de al lado.</p>"},
        {t: "8. Mecanografía", c: "<h3>Escritura</h3><p>Prueba escribir rápido en tu bloc de notas sin mirar las teclas.</p>"},
        {t: "9. Teoría Color", c: "<h3>Diseño</h3><p>Rojo, verde y azul arman el espectro de luz de tu monitor.</p>"},
        {t: "10. Gatos Pixel", c: "<h3>Arte</h3><p>=^..^=<br>Intenta dibujar este patrón con el pincel negro en Paint.</p>"}
    ];

    const menu = document.getElementById('ie-menu');
    db10.forEach(item => {
        let b = document.createElement('button'); b.className = 'ie-btn'; b.innerText = item.t;
        b.onclick = () => { document.getElementById('ie-viewport').innerHTML = item.c; };
        menu.appendChild(b);
    });

    // Movimiento simplificado seguro
    document.querySelectorAll('.title-bar').forEach(bar => {
        bar.addEventListener('mousedown', function(e) {
            if(e.target.className === 'close-btn') return;
            let win = bar.parentElement; openWin(win.id);
            let x = e.clientX - win.offsetLeft; let y = e.clientY - win.offsetTop;
            function m(e) { win.style.left = (e.clientX - x) + 'px'; win.style.top = (e.clientY - y) + 'px'; }
            document.addEventListener('mousemove', m);
            document.addEventListener('mouseup', () => document.removeEventListener('mousemove', m), {once:true});
        });
    });
</script>
</body>
</html>
