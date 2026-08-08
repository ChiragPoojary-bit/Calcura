// main.js
// Shared JavaScript across the whole app.
// Every studio page reuses the tab-switching logic below, so this file
// only needs to be written once even though we have six studios.

document.addEventListener("DOMContentLoaded", function () {
    setupSidebar();
    setupSidebarDropdown();
    setupTabs();
    setupMatrixOperationFields();
    setupMatrixVisualization();
    setupVectorOperationFields();
    setupVectorVisualization();
    setupTransformationOperationFields();
    setupTransformVisualization();
    setupEquationVisualization();
    setupDarkMode();
});

// Handles Mobile Sidebar toggle
function setupSidebar() {
    const toggleBtn = document.getElementById("sidebarToggle");
    const sidebar = document.getElementById("sidebar");
    const overlay = document.getElementById("sidebarOverlay");

    if (!toggleBtn || !sidebar || !overlay) return;

    function openSidebar() {
        sidebar.classList.add("open");
        overlay.classList.add("open");
    }

    function closeSidebar() {
        sidebar.classList.remove("open");
        overlay.classList.remove("open");
    }

    toggleBtn.addEventListener("click", function () {
        if (sidebar.classList.contains("open")) {
            closeSidebar();
        } else {
            openSidebar();
        }
    });

    overlay.addEventListener("click", closeSidebar);
}

// Handles Math Studios Dropdown in Sidebar
function setupSidebarDropdown() {
    const toggleBtn = document.getElementById("studiosDropdownToggle");
    const submenu = document.getElementById("studiosSubmenu");
    if (!toggleBtn || !submenu) return;

    const chevron = toggleBtn.querySelector(".chevron-icon");

    toggleBtn.addEventListener("click", function (e) {
        e.preventDefault();
        submenu.classList.toggle("open");
        if (chevron) {
            chevron.classList.toggle("open");
        }
    });
}

// Handles Dark Mode toggle and persistence
function setupDarkMode() {
    const toggleBtn = document.getElementById("darkModeToggle");
    if (!toggleBtn) return;
    
    // Check local storage for preference
    if (localStorage.getItem("theme") === "dark") {
        document.body.classList.add("dark-mode");
    }
    
    toggleBtn.addEventListener("click", function() {
        document.body.classList.toggle("dark-mode");
        if (document.body.classList.contains("dark-mode")) {
            localStorage.setItem("theme", "dark");
        } else {
            localStorage.setItem("theme", "light");
        }
    });
}

// Handles the Learn / Solution / Visualization tabs
// used on every studio page.
function setupTabs() {
    const tabButtons = document.querySelectorAll(".tab-button");
    const tabPanels = document.querySelectorAll(".tab-panel");

    // Sync button active state with server-side rendered active panel
    const activePanel = document.querySelector(".tab-panel.active");
    if (activePanel) {
        const activeId = activePanel.id;
        tabButtons.forEach(function (btn) {
            if (btn.getAttribute("data-tab") === activeId) {
                btn.classList.add("active");
            } else {
                btn.classList.remove("active");
            }
        });
    }

    tabButtons.forEach(function (button) {
        button.addEventListener("click", function () {
            const targetId = button.getAttribute("data-tab");

            tabButtons.forEach(function (btn) {
                btn.classList.remove("active");
            });
            tabPanels.forEach(function (panel) {
                panel.classList.remove("active");
            });

            button.classList.add("active");
            const targetPanel = document.getElementById(targetId);
            if (targetPanel) {
                targetPanel.classList.add("active");
            }
        });
    });
}

// Matrix Studio: show/hide the Matrix B and Scalar fields depending on
// which operation is selected, so the form only asks for what it needs.
function setupMatrixOperationFields() {
    const operationSelect = document.getElementById("operation");
    if (!operationSelect) {
        return;
    }

    const matrixBGroup = document.getElementById("matrix-b-group");
    const scalarGroup = document.getElementById("scalar-group");

    function updateVisibleFields() {
        const operation = operationSelect.value;
        const needsMatrixB = ["add", "subtract", "multiply"].includes(operation);
        const needsScalar = operation === "scalar";

        if (matrixBGroup) {
            matrixBGroup.style.display = needsMatrixB ? "block" : "none";
        }
        if (scalarGroup) {
            scalarGroup.style.display = needsScalar ? "block" : "none";
        }
    }

    operationSelect.addEventListener("change", updateVisibleFields);
    updateVisibleFields();
}

// Matrix Studio: draws a simple heatmap of Matrix A on a canvas.
// Blue = positive value, red = negative value, darker = larger magnitude.
function setupMatrixVisualization() {
    const canvas = document.getElementById("matrix-canvas");
    if (!canvas) {
        return;
    }

    const matrix = JSON.parse(canvas.dataset.matrix);
    drawMatrixHeatmap(canvas, matrix);
}

function drawMatrixHeatmap(canvas, matrix) {
    const ctx = canvas.getContext("2d");
    const rows = matrix.length;
    const cols = matrix[0].length;

    let maxAbs = 0;
    matrix.forEach(function (row) {
        row.forEach(function (value) {
            maxAbs = Math.max(maxAbs, Math.abs(value));
        });
    });
    if (maxAbs === 0) {
        maxAbs = 1;
    }

    const cellWidth = canvas.width / cols;
    const cellHeight = canvas.height / rows;

    ctx.clearRect(0, 0, canvas.width, canvas.height);

    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            const value = matrix[r][c];
            const intensity = Math.abs(value) / maxAbs;
            const color = value >= 0
                ? `rgba(249, 115, 22, ${intensity.toFixed(2)})`
                : `rgba(220, 38, 38, ${intensity.toFixed(2)})`;

            ctx.fillStyle = color;
            ctx.fillRect(c * cellWidth, r * cellHeight, cellWidth, cellHeight);

            ctx.strokeStyle = "#e5e7eb";
            ctx.strokeRect(c * cellWidth, r * cellHeight, cellWidth, cellHeight);

            ctx.fillStyle = "#1f2937";
            ctx.font = "14px sans-serif";
            ctx.textAlign = "center";
            ctx.textBaseline = "middle";
            ctx.fillText(value.toFixed(1), c * cellWidth + cellWidth / 2, r * cellHeight + cellHeight / 2);
        }
    }
}

// Vector Studio: show/hide Vector B depending on the selected operation.
function setupVectorOperationFields() {
    const operationSelect = document.getElementById("operation");
    const vectorBGroup = document.getElementById("vector-b-group");
    if (!operationSelect || !vectorBGroup || !document.getElementById("vector_a")) {
        return;
    }
    // Only run on the Vector Studio page (it has a vector_a input, not matrix_a).
    if (document.getElementById("matrix_a")) {
        return;
    }

    function updateVisibleFields() {
        const needsB = ["add", "subtract", "dot", "cross"].includes(operationSelect.value);
        vectorBGroup.style.display = needsB ? "block" : "none";
    }

    operationSelect.addEventListener("change", updateVisibleFields);
    updateVisibleFields();
}

// Transformation Studio: show the transformation matrix field for "apply"
// and the basis-vectors field for "basis".
function setupTransformationOperationFields() {
    const operationSelect = document.getElementById("operation");
    const matrixGroup = document.getElementById("matrix-a-group");
    const basisGroup = document.getElementById("basis-group");
    if (!operationSelect || !matrixGroup || !basisGroup) {
        return;
    }

    function updateVisibleFields() {
        const isApply = operationSelect.value === "apply";
        matrixGroup.style.display = isApply ? "block" : "none";
        basisGroup.style.display = isApply ? "none" : "block";
    }

    operationSelect.addEventListener("change", updateVisibleFields);
    updateVisibleFields();
}

// Draws a set of coordinate axes centered on the canvas, scaled so that
// every point in `points` fits comfortably on screen. Returns a function
// that converts a math (x, y) coordinate to a canvas pixel coordinate.
function drawAxes(canvas, points) {
    const ctx = canvas.getContext("2d");
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    let maxAbs = 1;
    points.forEach(function (p) {
        maxAbs = Math.max(maxAbs, Math.abs(p[0]), Math.abs(p[1]));
    });
    maxAbs *= 1.3;

    const scale = (canvas.width / 2) / maxAbs;
    const originX = canvas.width / 2;
    const originY = canvas.height / 2;

    ctx.strokeStyle = "#e5e7eb";
    ctx.lineWidth = 1;
    ctx.beginPath();
    ctx.moveTo(0, originY);
    ctx.lineTo(canvas.width, originY);
    ctx.moveTo(originX, 0);
    ctx.lineTo(originX, canvas.height);
    ctx.stroke();

    return function toCanvas(x, y) {
        return [originX + x * scale, originY - y * scale];
    };
}

function drawArrow(ctx, toCanvas, x, y, color) {
    const [startX, startY] = toCanvas(0, 0);
    const [endX, endY] = toCanvas(x, y);

    ctx.strokeStyle = color;
    ctx.fillStyle = color;
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.moveTo(startX, startY);
    ctx.lineTo(endX, endY);
    ctx.stroke();

    const angle = Math.atan2(endY - startY, endX - startX);
    const headLength = 10;
    ctx.beginPath();
    ctx.moveTo(endX, endY);
    ctx.lineTo(endX - headLength * Math.cos(angle - Math.PI / 6), endY - headLength * Math.sin(angle - Math.PI / 6));
    ctx.lineTo(endX - headLength * Math.cos(angle + Math.PI / 6), endY - headLength * Math.sin(angle + Math.PI / 6));
    ctx.closePath();
    ctx.fill();
}

// Vector Studio: plot Vector A, optional Vector B, and optional result.
function setupVectorVisualization() {
    const canvas = document.getElementById("vector-canvas");
    if (!canvas) {
        return;
    }

    const a = JSON.parse(canvas.dataset.a);
    const b = canvas.dataset.b && canvas.dataset.b !== "null" ? JSON.parse(canvas.dataset.b) : null;
    const result = canvas.dataset.result && canvas.dataset.result !== "null" ? JSON.parse(canvas.dataset.result) : null;

    const points = [a];
    if (b) points.push(b);
    if (result) points.push(result);

    const toCanvas = drawAxes(canvas, points);
    const ctx = canvas.getContext("2d");

    drawArrow(ctx, toCanvas, a[0], a[1], "#f97316");
    if (b) drawArrow(ctx, toCanvas, b[0], b[1], "#eab308");
    if (result) drawArrow(ctx, toCanvas, result[0], result[1], "#16a34a");
}

// Transformation Studio: plot the original vector and its transformed result.
function setupTransformVisualization() {
    const canvas = document.getElementById("transform-canvas");
    if (!canvas) {
        return;
    }

    const vector = JSON.parse(canvas.dataset.vector);
    const result = canvas.dataset.result && canvas.dataset.result !== "null" ? JSON.parse(canvas.dataset.result) : null;

    const points = [vector];
    if (result) points.push(result);

    const toCanvas = drawAxes(canvas, points);
    const ctx = canvas.getContext("2d");

    drawArrow(ctx, toCanvas, vector[0], vector[1], "#f97316");
    if (result) drawArrow(ctx, toCanvas, result[0], result[1], "#16a34a");
}

// Equation Studio: plot each equation as a line, and mark the solution
// point if there is a unique one. Only used for 2-variable systems.
function setupEquationVisualization() {
    const canvas = document.getElementById("equation-canvas");
    if (!canvas) {
        return;
    }

    const equations = JSON.parse(canvas.dataset.equations);
    const solution = canvas.dataset.solution && canvas.dataset.solution !== "null" ? JSON.parse(canvas.dataset.solution) : null;

    const points = solution ? [solution] : [[5, 5]];
    const toCanvas = drawAxes(canvas, points);
    const ctx = canvas.getContext("2d");

    const colors = ["#f97316", "#eab308", "#16a34a", "#a855f7", "#dc2626"];
    const range = 10;

    equations.forEach(function (eq, index) {
        const [a1, a2, b] = eq;
        const color = colors[index % colors.length];
        ctx.strokeStyle = color;
        ctx.lineWidth = 2;
        ctx.beginPath();

        let firstPoint = true;
        for (let x = -range; x <= range; x += 0.5) {
            if (Math.abs(a2) < 1e-9) {
                continue;
            }
            const y = (b - a1 * x) / a2;
            const [px, py] = toCanvas(x, y);
            if (firstPoint) {
                ctx.moveTo(px, py);
                firstPoint = false;
            } else {
                ctx.lineTo(px, py);
            }
        }
        ctx.stroke();
    });

    if (solution) {
        const [sx, sy] = toCanvas(solution[0], solution[1]);
        ctx.fillStyle = "#1f2937";
        ctx.beginPath();
        ctx.arc(sx, sy, 5, 0, 2 * Math.PI);
        ctx.fill();
    }
}
