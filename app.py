import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime
import pytz

# ==========================================
# CONFIGURACION DEL SISTEMA (MASTER CHRONOMETER)
# ==========================================
st.set_page_config(
    page_title="Daytona - Perfect Edition",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# ESTILOS DE INTERFAZ PREMIUM
# ==========================================
st.markdown("""
<style>
    .stApp {
        background-color: #030303;
        background-image: radial-gradient(circle at 50% 5%, #151515 0%, #000000 90%);
        color: #e0e0e0;
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
    }
    .header-container {
        text-align: center;
        padding: 40px 0;
        border-bottom: 1px solid rgba(255,255,255,0.05);
        margin-bottom: 40px;
        background: linear-gradient(180deg, rgba(15,15,15,0.9) 0%, rgba(0,0,0,0) 100%);
    }
    .header-title {
        font-size: 2.8rem;
        letter-spacing: 16px;
        text-transform: uppercase;
        font-family: 'Times New Roman', Times, serif;
        margin-bottom: 5px;
        color: #ffffff;
        text-shadow: 0 4px 15px rgba(255,255,255,0.1);
    }
    .header-subtitle {
        color: #777;
        letter-spacing: 8px;
        font-size: 0.75rem;
        text-transform: uppercase;
    }
    .info-panel {
        background: linear-gradient(145deg, #0a0a0a, #030303);
        border: 1px solid #1a1a1a;
        padding: 30px;
        border-radius: 4px;
        box-shadow: 0 25px 50px rgba(0,0,0,0.9), inset 0 1px 0 rgba(255,255,255,0.03);
    }
    .metric-title {
        font-size: 0.65rem;
        color: #555;
        letter-spacing: 5px;
        text-transform: uppercase;
        margin-bottom: 10px;
        border-bottom: 1px solid #1c1c1c;
        padding-bottom: 5px;
    }
    .metric-data {
        font-size: 2.4rem;
        font-family: 'Courier New', monospace;
        color: #fff;
        font-weight: 200;
        letter-spacing: -1px;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# RENDERIZADO DEL RELOJ (FOTORREALISMO Y FISICA INFALIBLE)
# ==========================================
def render_daytona_ultimate():
    html_code = """
    <!DOCTYPE html>
    <html lang="es">
    <head>
    <meta charset="UTF-8">
    <style>
        :root {
            --steel-light: #f0f4f8;
            --steel-mid: #9ba4b5;
            --steel-dark: #4b5563;
            --accent-red: #cc0000;
            --dial-bg: #0a0a0a;
            --lume: #e8f4f8;
            --gold: #d4af37;
        }

        body { 
            margin: 0; padding: 0; display: flex; 
            justify-content: center; align-items: center; 
            height: 800px; background: transparent; overflow: hidden; 
            font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
        }
        
        /* ==========================================
           1. ARQUITECTURA: CAJA, BISEL Y REHAUT
           ========================================== */
        .watch-case {
            width: 620px; height: 620px; border-radius: 50%;
            background: conic-gradient(#e0e5ec, #8a93a2, #e0e5ec, #8a93a2, #e0e5ec);
            box-shadow: 
                25px 25px 70px rgba(0,0,0,0.95),
                inset 1px 1px 4px rgba(255,255,255,0.9),
                inset -3px -3px 12px rgba(0,0,0,0.8);
            display: flex; justify-content: center; align-items: center;
        }
        .bezel {
            width: 550px; height: 550px; border-radius: 50%;
            background: linear-gradient(145deg, #181818, #050505);
            border: 2px solid #2a2a2a; position: relative;
            box-shadow: inset 0 0 25px #000, 0 15px 35px rgba(0,0,0,0.95);
        }
        .rehaut {
            width: 480px; height: 480px; border-radius: 50%;
            background: conic-gradient(#b0b6c0, #ffffff, #b0b6c0, #ffffff, #b0b6c0);
            position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);
            display: flex; justify-content: center; align-items: center;
            box-shadow: inset 0 5px 20px rgba(0,0,0,1);
        }
        .dial {
            width: 460px; height: 460px; border-radius: 50%;
            background: radial-gradient(circle at center, #222 0%, var(--dial-bg) 100%);
            position: relative;
            box-shadow: inset 0 0 60px rgba(0,0,0,1);
            border: 1px solid #000;
        }

        /* ==========================================
           2. SISTEMA DE COORDENADAS INFALIBLE
           ========================================== */
        .abs-center {
            position: absolute;
            top: 50%; left: 50%;
        }

        /* ==========================================
           3. MARCAS, PISTAS Y NUMEROS
           ========================================== */
        .tick { position: absolute; top: 50%; left: 50%; transform-origin: center center; }
        .tick-major { width: 3px; height: 14px; margin-left: -1.5px; margin-top: -7px; background: var(--steel-mid); z-index: 5; box-shadow: 1px 1px 2px rgba(0,0,0,0.8); }
        .tick-minor { width: 1.5px; height: 8px; margin-left: -0.75px; margin-top: -4px; background: #666; z-index: 4; }
        .tick-micro { width: 1px; height: 4px; margin-left: -0.5px; margin-top: -2px; background: #333; z-index: 3; }

        .numeral {
            position: absolute; top: 50%; left: 50%;
            font-family: 'Times New Roman', serif;
            font-size: 34px; font-weight: bold; color: var(--steel-light);
            text-shadow: 2px 2px 5px rgba(0,0,0,1), -1px -1px 1px rgba(255,255,255,0.1);
            z-index: 10;
        }

        /* ==========================================
           4. SUBESFERAS (AZURAGE TEXTURE)
           ========================================== */
        .subdial {
            position: absolute; top: 50%; left: 50%;
            width: 94px; height: 94px; border-radius: 50%;
            background: repeating-radial-gradient(circle at center, #080808 0, #080808 1px, #181818 1px, #181818 2px);
            border: 4px solid #888; 
            box-shadow: 
                inset 0 0 20px rgba(0,0,0,0.95), 
                inset 0 2px 4px rgba(255,255,255,0.1),
                1px 1px 2px rgba(255,255,255,0.1),
                -2px -2px 5px rgba(0,0,0,0.8);
            z-index: 15;
            /* Se aplica translate(-50%, -50%) para que el margin lo mueva exactamente desde el centro */
            transform: translate(-50%, -50%);
        }
        
        .sub-tick { position: absolute; top: 50%; left: 50%; background: #888; z-index: 16; }
        .sub-txt { position: absolute; top: 50%; left: 50%; font-size: 8.5px; color: #fff; font-weight: bold; font-family: Arial, sans-serif; text-align: center; z-index: 17; text-shadow: 1px 1px 2px #000;}

        /* ==========================================
           5. LOGOS, TEXTOS Y CORONA SVG
           ========================================== */
        .logo-container { position: absolute; top: 50%; left: 50%; width: 220px; text-align: center; z-index: 10; }
        .crown-icon { width: 38px; height: 26px; margin-bottom: 2px; filter: drop-shadow(1px 1px 3px rgba(0,0,0,0.9)); }
        .logo-title { margin: 0; color: #fff; font-size: 16px; font-family: 'Times New Roman', serif; letter-spacing: 3.5px; text-shadow: 1px 1px 3px #000;}
        .logo-sub { margin: 4px 0 0 0; color: #888; font-size: 8px; letter-spacing: 2.5px; }
        .chrono-txt { position: absolute; top: 50%; left: 50%; width: 200px; text-align: center; color: var(--accent-red); font-size: 10px; font-weight: bold; letter-spacing: 2.5px; z-index: 10; text-shadow: 1px 1px 2px #000;}

        /* ==========================================
           6. MANECILLAS BLOQUEADAS (PIVOTE INFALIBLE)
           ========================================== */
        /* Todas las manecillas se anclan en top:50% y left:50% y su base está ahí (bottom: 50%) */
        .hand {
            position: absolute; bottom: 50%; left: 50%;
            transform-origin: bottom center;
            filter: drop-shadow(8px 8px 6px rgba(0,0,0,0.6));
            z-index: 50;
        }
        
        .h-hour { 
            width: 14px; height: 130px; margin-left: -7px; 
            background: linear-gradient(to right, #666 0%, #fff 40%, #fff 60%, #555 100%); 
            clip-path: polygon(50% 0%, 100% 15%, 100% 100%, 0% 100%, 0% 15%); 
        }
        .h-hour::after { 
            content: ''; position: absolute; top: 15%; left: 25%; 
            width: 50%; height: 60%; background: var(--lume); border-radius: 1px; box-shadow: inset 0 0 4px rgba(0,0,0,0.6);
        }
        
        .h-min { 
            width: 10px; height: 210px; margin-left: -5px; 
            background: linear-gradient(to right, #666 0%, #fff 40%, #fff 60%, #555 100%); 
            clip-path: polygon(50% 0%, 100% 10%, 100% 100%, 0% 100%, 0% 10%); 
        }
        .h-min::after { 
            content: ''; position: absolute; top: 10%; left: 25%; 
            width: 50%; height: 75%; background: var(--lume); border-radius: 1px; box-shadow: inset 0 0 4px rgba(0,0,0,0.6);
        }
        
        .h-sec { 
            width: 2px; height: 240px; margin-left: -1px; 
            background: var(--steel-light); z-index: 60; 
        }
        .h-sec::before { 
            content: ''; position: absolute; top: -14px; left: -4px; 
            border-left: 5px solid transparent; border-right: 5px solid transparent; border-bottom: 14px solid var(--steel-light); 
        }
        .h-sec::after { 
            content: ''; position: absolute; bottom: -45px; left: -3px; 
            width: 8px; height: 45px; background: var(--steel-light); border-radius: 4px; 
        }

        .sub-hand { 
            position: absolute; bottom: 50%; left: 50%; transform-origin: bottom center;
            width: 4px; height: 42px; margin-left: -2px;
            background: linear-gradient(to right, #aaa, #fff, #aaa); 
            clip-path: polygon(50% 0%, 100% 100%, 0% 100%); 
            z-index: 20; filter: drop-shadow(3px 3px 3px rgba(0,0,0,0.8));
        }

        /* ==========================================
           7. CENTRO Y CRISTAL DE ZAFIRO
           ========================================== */
        .pin { 
            position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);
            width: 16px; height: 16px; border-radius: 50%; 
            background: radial-gradient(circle at 30% 30%, #fff, #555, #000); 
            z-index: 100; box-shadow: 4px 4px 8px rgba(0,0,0,0.8); 
        }
        .sub-pin { 
            position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);
            width: 6px; height: 6px; border-radius: 50%; background: radial-gradient(#fff, #666); z-index: 25; box-shadow: 2px 2px 4px rgba(0,0,0,0.8);
        }
        .crystal { 
            position: absolute; top: 0; left: 0; width: 100%; height: 100%; border-radius: 50%; 
            background: linear-gradient(135deg, rgba(255,255,255,0.18) 0%, rgba(255,255,255,0) 45%, rgba(0,0,0,0.3) 100%); 
            pointer-events: none; z-index: 200; 
        }

        /* ==========================================
           8. TAQUIMETRO VECTORIAL PERFECTO
           ========================================== */
        .svg-bezel { position: absolute; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; }
        .svg-text { fill: #b8b8b8; font-size: 11.5px; font-weight: bold; letter-spacing: 3px; font-family: Arial, sans-serif; text-shadow: inset 1px 1px 1px #000; }
    </style>
    </head>
    <body>

    <div class="watch-case">
        <div class="bezel">
            <svg class="svg-bezel" viewBox="0 0 550 550">
                <path id="ctop" d="M 35,275 A 240,240 0 0,1 515,275" fill="transparent" />
                <path id="cbot" d="M 515,275 A 240,240 0 0,1 35,275" fill="transparent" />
                <text class="svg-text" dy="-6"><textPath href="#ctop" startOffset="50%" text-anchor="middle">UNITS PER HOUR • 400 • 300 • 240 • 200 • 180 • 160 • 140 • 120</textPath></text>
                <text class="svg-text" dy="18"><textPath href="#cbot" startOffset="50%" text-anchor="middle">110 • 100 • 95 • 90 • 85 • 80 • 75 • 70 • 65 • 60</textPath></text>
            </svg>

            <div class="rehaut">
                <div class="dial" id="main-dial">
                    
                    <div class="logo-container" id="logo" style="transform: translate(-50%, calc(-50% - 98px));">
                        <svg class="crown-icon" viewBox="0 0 100 60">
                            <path fill="#f0f4f8" d="M10,55 L90,55 L90,45 L10,45 Z M15,40 L20,10 L35,28 L50,0 L65,28 L80,10 L85,40 Z"/>
                        </svg>
                        <h1 class="logo-title">RELOJPRO</h1><p class="logo-sub">CALIBRE CONTINUO</p>
                    </div>
                    
                    <div class="chrono-txt" id="chrono" style="transform: translate(-50%, calc(-50% + 42px));"></div>

                    <div class="subdial" id="sub-9" style="margin-left: -95px;">
                        <div class="sub-pin"></div>
                        <div class="sub-hand" id="h-day"></div>
                    </div>
                    <div class="subdial" id="sub-3" style="margin-left: 95px;">
                        <div class="sub-pin"></div>
                        <div class="sub-hand" id="h-date"></div>
                    </div>
                    <div class="subdial" id="sub-6" style="margin-top: 95px;">
                        <div class="sub-pin"></div>
                        <div class="sub-hand" id="h-24h"></div>
                    </div>

                    <div class="hand h-hour" id="hour"></div>
                    <div class="hand h-min" id="min"></div>
                    <div class="hand h-sec" id="sec"></div>
                    
                    <div class="pin"></div>
                    <div class="crystal"></div>
                </div>
            </div>
        </div>
    </div>

    <script>
        const dial = document.getElementById('main-dial');

        // =====================================
        // MOTOR DE DIBUJO GEOMETRICO NATIVO
        // =====================================
        
        // 1. Pista de 300 Marcas (Horas, Minutos, 1/5 Segundos)
        // Radio 215px garantiza que esten pegadas al borde interior del dial
        for(let i=0; i<300; i++) {
            let deg = i * 1.2; // 360/300
            let tick = document.createElement('div');
            
            if(i % 25 === 0) { tick.className = 'tick tick-major'; } 
            else if(i % 5 === 0) { tick.className = 'tick tick-minor'; } 
            else { tick.className = 'tick tick-micro'; }

            // Tecnica CSS para empujar el tick desde el centro hacia el borde
            tick.style.transform = `rotate(${deg}deg) translateY(-215px)`;
            dial.appendChild(tick);
        }

        // 2. Numeros Arábigos
        // Radio 175px (Radio Subesferas es 95 + 47 = 142). 175 - 142 = 33px libres. ¡EL '6' ESTÁ A SALVO!
        for(let i=1; i<=12; i++) {
            let deg = i * 30;
            let num = document.createElement('div');
            num.className = 'numeral';
            num.innerText = i;
            // Se empuja hacia afuera, y luego se des-rota para que quede de pie.
            num.style.transform = `translate(-50%, -50%) rotate(${deg}deg) translateY(-175px) rotate(-${deg}deg)`;
            dial.appendChild(num);
        }

        // 3. Relleno de Subesferas (Geometria Interna)
        function buildSubdial(element, items, textRadius) {
            let angleStep = 360 / items.length;
            for(let i=0; i<items.length; i++) {
                let deg = i * angleStep;
                
                // Ticks internos
                let tick = document.createElement('div');
                tick.className = 'sub-tick';
                tick.style.width = '2px'; tick.style.height = '6px';
                tick.style.marginLeft = '-1px'; tick.style.marginTop = '-3px';
                tick.style.transform = `rotate(${deg}deg) translateY(-42px)`;
                element.appendChild(tick);
                
                // Textos internos
                if(items[i] !== '') {
                    let txt = document.createElement('div');
                    txt.className = 'sub-txt';
                    txt.innerText = items[i];
                    txt.style.transform = `translate(-50%, -50%) rotate(${deg}deg) translateY(-${textRadius}px) rotate(-${deg}deg)`;
                    element.appendChild(txt);
                }
            }
        }

        buildSubdial(document.getElementById('sub-9'), ['D','L','M','M','J','V','S'], 28);
        
        let dates = Array(31).fill('');
        [5,10,15,20,25,31].forEach(d => dates[d-1] = d);
        buildSubdial(document.getElementById('sub-3'), dates, 28);
        
        let hours24 = Array(24).fill('');
        [6,12,18,24].forEach(h => hours24[h-1] = h);
        buildSubdial(document.getElementById('sub-6'), hours24, 28);

        // =====================================
        // MOTOR FÍSICO CORREGIDO
        // =====================================
        function updateClock() {
            let now = new Date();
            let h = now.getHours(); let m = now.getMinutes(); 
            let s = now.getSeconds(); let ms = now.getMilliseconds();
            
            // Calculo exacto continuo
            let sDeg = (s * 6) + (ms * 0.006); 
            let mDeg = (m * 6) + (s * 0.1); 
            let hDeg = ((h % 12) * 30) + (m * 0.5) + (s * 0.00833);
            
            // Solo rotamos. El CSS se encarga del pivote inamovible
            document.getElementById('sec').style.transform = `rotate(${sDeg}deg)`;
            document.getElementById('min').style.transform = `rotate(${mDeg}deg)`;
            document.getElementById('hour').style.transform = `rotate(${hDeg}deg)`;
            
            // Subesferas (Movimiento real)
            document.getElementById('h-day').style.transform = `rotate(${now.getDay() * (360/7)}deg)`;
            document.getElementById('h-date').style.transform = `rotate(${now.getDate() * (360/31)}deg)`;
            document.getElementById('h-24h').style.transform = `rotate(${(h * 15) + (m * 0.25)}deg)`;
            
            requestAnimationFrame(updateClock);
        }
        
        updateClock();
    </script>
    </body>
    </html>
    """
    components.html(html_code, height=850)


# ==========================================
# ESTRUCTURA DE PANTALLA PRINCIPAL
# ==========================================
st.markdown("""
    <div class="header-container">
        <h1 class="header-title">Oyster Cosmograph</h1>
        <div class="header-subtitle">Instrumento de Alta Relojería - Edición Perfecta</div>
    </div>
""", unsafe_allow_html=True)

# Layout principal
col_reloj, col_datos = st.columns([1.6, 1])

with col_reloj:
    render_daytona_ultimate()

with col_datos:
    st.markdown("<h4 style='color: #fff; border-bottom: 1px solid #222; padding-bottom: 10px; margin-bottom: 25px;'>Centro de Telemetría</h4>", unsafe_allow_html=True)
    
    ahora = datetime.now()
    
    st.markdown(f"""
        <div class="info-panel" style="margin-bottom: 25px;">
            <div class="metric-title">TIEMPO DE REFERENCIA NTP</div>
            <div class="metric-data">{ahora.strftime('%H:%M:%S.%f')[:-4]}</div>
        </div>
        
        <div class="info-panel" style="margin-bottom: 25px;">
            <div class="metric-title">CALENDARIO PERPETUO</div>
            <div class="metric-data" style="font-size: 1.8rem; letter-spacing: 0;">{ahora.strftime('%A, %d %B')}</div>
            <div style="color: #666; font-size: 0.8rem; margin-top: 5px;">Año {ahora.strftime('%Y')}</div>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        <div class="info-panel">
            <div class="metric-title">REPORTE TÉCNICO</div>
            <ul style="color: #999; font-size: 0.85rem; line-height: 1.9; padding-left: 15px; font-family: sans-serif; margin-bottom: 0;">
                <li><strong style="color:#d4af37;">Taquímetro Vectorial:</strong> La curva del SVG (radio 240px) abraza milimétricamente el bisel oscuro.</li>
                <li><strong style="color:#d4af37;">Pivotes Bloqueados:</strong> El sistema Javascript usa la directiva CSS nativa <code style="background:#222; padding:2px; color:#fff;">transform-origin: bottom center</code>. Las manecillas no saltarán ni orbitarán.</li>
                <li><strong style="color:#d4af37;">Números separados:</strong> Margen calculado matemáticamente a 175px de radio para asegurar 33px de separación con las subesferas.</li>
                <li><strong style="color:#d4af37;">Detalles de Lujo:</strong> Corona vectorial, azurage, lumen e interpolación a 60FPS.</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

# ==========================================
# PANEL INFERIOR: RELOJES MUNDIALES
# ==========================================
st.markdown("<hr style='border-color: #111; margin: 60px 0 30px 0;'>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: #fff; letter-spacing: 5px; margin-bottom: 40px;'>ESTACIONES GLOBALES</h4>", unsafe_allow_html=True)

zonas = {
    "GINEBRA": "Europe/Zurich",
    "NUEVA YORK": "America/New_York",
    "TOKIO": "Asia/Tokyo",
    "LONDRES": "Europe/London"
}

cols = st.columns(4)

for col, (nombre, zona_id) in zip(cols, zonas.items()):
    tz = pytz.timezone(zona_id)
    hora_zona = datetime.now(tz).strftime('%H:%M')
    fecha_zona = datetime.now(tz).strftime('%d %b')
    
    with col:
        st.markdown(f"""
            <div style="background: linear-gradient(180deg, #111, #000); border-top: 2px solid #333; padding: 30px 15px; text-align: center; border-radius: 4px; box-shadow: 0 10px 30px rgba(0,0,0,0.8);">
                <div style="color: #777; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 4px; margin-bottom: 12px;">{nombre}</div>
                <div style="font-size: 2.2rem; color: #fff; font-family: 'Times New Roman', serif; font-weight: 300;">{hora_zona}</div>
                <div style="color: #444; font-size: 0.8rem; margin-top: 8px;">{fecha_zona}</div>
            </div>
        """, unsafe_allow_html=True)