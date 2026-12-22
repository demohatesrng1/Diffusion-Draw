const canvas = document.getElementById('board');
    const ctx = canvas.getContext('2d');

    let drawing = false;
    let currentColor = '#e74c3c';

    ctx.lineWidth = 20;
    ctx.lineCap = 'round';

function setColor(color, btn) {
    currentColor = color;

    ctx.globalCompositeOperation = 'source-over';

    document.querySelectorAll('.toolbar button')
        .forEach(b => b.classList.remove('active'));

    btn.classList.add('active');
}

function clearCanvas() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
}

function setEraser(btn) {
    ctx.globalCompositeOperation = 'destination-out';
    ctx.lineWidth = 50;

    document.querySelectorAll('.toolbar button')
        .forEach(b => b.classList.remove('active'));

    btn.classList.add('active');
}


async function generate() {
    const canvas = document.getElementById("board");

    const image = canvas.toDataURL("image/png");

    const response = await fetch("http://localhost:5000/generate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ image: image })
    });

    const result = await response.json();

    console.log(result);
}


canvas.addEventListener('mousedown', (e) => {
    drawing = true;
    ctx.beginPath();
    ctx.moveTo(e.offsetX, e.offsetY);
});

canvas.addEventListener('mousemove', (e) => {
    if (!drawing) return;
    ctx.strokeStyle = currentColor;
    ctx.lineTo(e.offsetX, e.offsetY);
    ctx.stroke();
});

window.addEventListener('mouseup', () => {
    drawing = false;
});