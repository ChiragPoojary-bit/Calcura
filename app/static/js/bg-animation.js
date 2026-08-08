// bg-animation.js
// Creates an animated background with floating math symbols and geometric shapes

document.addEventListener("DOMContentLoaded", function () {
    const canvas = document.getElementById("bg-canvas");
    if (!canvas) return;
    const ctx = canvas.getContext("2d");

    let width, height;
    function resize() {
        width = canvas.width = window.innerWidth;
        height = canvas.height = window.innerHeight;
    }
    window.addEventListener("resize", resize);
    resize();

    const symbols = ["π", "∑", "∫", "√", "+", "-", "×", "÷"];
    const shapes = ["circle", "triangle", "hexagon", "cube"];

    const particles = [];
    // Adjust density based on screen size
    const numParticles = Math.floor((window.innerWidth * window.innerHeight) / 15000); 

    for (let i = 0; i < numParticles; i++) {
        particles.push(createParticle());
    }

    function createParticle() {
        const isSymbol = Math.random() > 0.5;
        return {
            x: Math.random() * width,
            y: Math.random() * height,
            size: Math.random() * 20 + 15, // 15 to 35
            speedX: (Math.random() - 0.5) * 1.5,
            speedY: (Math.random() - 0.5) * 1.5,
            rotation: Math.random() * Math.PI * 2,
            rotSpeed: (Math.random() - 0.5) * 0.05,
            opacity: Math.random() * 0.2 + 0.15, // 0.15 to 0.35
            isSymbol: isSymbol,
            content: isSymbol ? symbols[Math.floor(Math.random() * symbols.length)] : shapes[Math.floor(Math.random() * shapes.length)],
        };
    }

    function drawPolygon(ctx, x, y, radius, sides) {
        ctx.beginPath();
        for (let i = 0; i < sides; i++) {
            const angle = i * (Math.PI * 2) / sides - Math.PI / 2;
            const px = x + radius * Math.cos(angle);
            const py = y + radius * Math.sin(angle);
            if (i === 0) ctx.moveTo(px, py);
            else ctx.lineTo(px, py);
        }
        ctx.closePath();
        ctx.stroke();
    }

    function drawCube(ctx, x, y, size) {
        const radius = size;
        // Draw hexagon outline
        ctx.beginPath();
        for (let i = 0; i < 6; i++) {
            const angle = i * Math.PI / 3 + Math.PI / 6;
            const px = x + radius * Math.cos(angle);
            const py = y + radius * Math.sin(angle);
            if (i === 0) ctx.moveTo(px, py);
            else ctx.lineTo(px, py);
        }
        ctx.closePath();
        ctx.stroke();

        // Draw inner Y lines
        ctx.beginPath();
        ctx.moveTo(x, y);
        ctx.lineTo(x, y + radius); // bottom
        ctx.moveTo(x, y);
        ctx.lineTo(x + radius * Math.cos(7*Math.PI/6), y + radius * Math.sin(7*Math.PI/6)); // top left
        ctx.moveTo(x, y);
        ctx.lineTo(x + radius * Math.cos(11*Math.PI/6), y + radius * Math.sin(11*Math.PI/6)); // top right
        ctx.stroke();
    }

    function animate() {
        ctx.clearRect(0, 0, width, height);

        particles.forEach(p => {
            p.x += p.speedX;
            p.y += p.speedY;
            p.rotation += p.rotSpeed;

            // Wrap around edges
            if (p.x < -p.size * 2) p.x = width + p.size;
            if (p.x > width + p.size * 2) p.x = -p.size;
            if (p.y < -p.size * 2) p.y = height + p.size;
            if (p.y > height + p.size * 2) p.y = -p.size;

            ctx.save();
            ctx.translate(p.x, p.y);
            ctx.rotate(p.rotation);
            
            // Orange color base: #f97316 (rgb 249, 115, 22)
            const colorStr = `rgba(249, 115, 22, ${p.opacity})`;

            if (p.isSymbol) {
                ctx.fillStyle = colorStr;
                ctx.font = `${p.size}px "Times New Roman", Times, serif`;
                ctx.textAlign = "center";
                ctx.textBaseline = "middle";
                ctx.fillText(p.content, 0, 0);
            } else {
                ctx.strokeStyle = colorStr;
                ctx.lineWidth = 2;
                if (p.content === "circle") {
                    ctx.beginPath();
                    ctx.arc(0, 0, p.size / 2, 0, Math.PI * 2);
                    ctx.stroke();
                } else if (p.content === "triangle") {
                    drawPolygon(ctx, 0, 0, p.size / 2, 3);
                } else if (p.content === "hexagon") {
                    drawPolygon(ctx, 0, 0, p.size / 2, 6);
                } else if (p.content === "cube") {
                    drawCube(ctx, 0, 0, p.size / 2.5);
                }
            }

            ctx.restore();
        });

        requestAnimationFrame(animate);
    }

    animate();
});
