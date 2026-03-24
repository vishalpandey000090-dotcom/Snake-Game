const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');
const scoreElement = document.getElementById('score');
const highScoreElement = document.getElementById('high-score');
const finalScoreElement = document.getElementById('final-score');
const overlay = document.getElementById('overlay');
const restartBtn = document.getElementById('restart-btn');

// Grid settings
const gridSize = 20;
const tileCount = canvas.width / gridSize;

// Game state
let snake = [{ x: 10, y: 10 }];
let food = { x: 15, y: 15 };
let dx = 1;
let dy = 0;
let score = 0;
let highScore = localStorage.getItem('snakeHighScore') || 0;
let gameSpeed = 100;
let gameLoop;
let isPaused = false;
let nextDx = 1;
let nextDy = 0;

highScoreElement.textContent = highScore;

function initGame() {
    snake = [{ x: 10, y: 10 }];
    generateFood();
    dx = 1;
    dy = 0;
    nextDx = 1;
    nextDy = 0;
    score = 0;
    gameSpeed = 100;
    scoreElement.textContent = score;
    overlay.classList.add('hidden');
    
    if (gameLoop) clearTimeout(gameLoop);
    draw();
}

function generateFood() {
    food = {
        x: Math.floor(Math.random() * tileCount),
        y: Math.floor(Math.random() * tileCount)
    };
    // Don't spawn food on snake body
    snake.forEach(part => {
        if (part.x === food.x && part.y === food.y) generateFood();
    });
}

function draw() {
    if (isPaused) return;

    // Update direction from buffer
    dx = nextDx;
    dy = nextDy;

    // Move snake
    const head = { x: snake[0].x + dx, y: snake[0].y + dy };

    // Wall collision (Wrap around like the Python version)
    if (head.x >= tileCount) head.x = 0;
    else if (head.x < 0) head.x = tileCount - 1;
    if (head.y >= tileCount) head.y = 0;
    else if (head.y < 0) head.y = tileCount - 1;

    // Self collision
    if (snake.some((part, index) => index !== 0 && part.x === head.x && part.y === head.y)) {
        gameOver();
        return;
    }

    snake.unshift(head);

    // Food collision
    if (head.x === food.x && head.y === food.y) {
        score += 10;
        scoreElement.textContent = score;
        if (score > highScore) {
            highScore = score;
            highScoreElement.textContent = highScore;
            localStorage.setItem('snakeHighScore', highScore);
        }
        generateFood();
        // Increase speed slightly
        if (gameSpeed > 50) gameSpeed -= 1;
    } else {
        snake.pop();
    }

    // Clear canvas
    ctx.fillStyle = '#1e293b';
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    // Draw Grid (Subtle)
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.03)';
    for(let i=0; i<tileCount; i++) {
        ctx.beginPath(); ctx.moveTo(i*gridSize, 0); ctx.lineTo(i*gridSize, canvas.height); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(0, i*gridSize); ctx.lineTo(canvas.width, i*gridSize); ctx.stroke();
    }

    // Draw Food
    ctx.fillStyle = '#10b981';
    ctx.shadowBlur = 15;
    ctx.shadowColor = '#10b981';
    ctx.beginPath();
    ctx.roundRect(food.x * gridSize + 2, food.y * gridSize + 2, gridSize - 4, gridSize - 4, 4);
    ctx.fill();
    ctx.shadowBlur = 0;

    // Draw Snake
    snake.forEach((part, index) => {
        ctx.fillStyle = index === 0 ? '#3b82f6' : '#60a5fa';
        if (index === 0) {
            ctx.shadowBlur = 10;
            ctx.shadowColor = '#3b82f6';
        } else {
            ctx.shadowBlur = 0;
        }
        ctx.beginPath();
        const r = index === 0 ? 6 : 4;
        ctx.roundRect(part.x * gridSize + 1, part.y * gridSize + 1, gridSize - 2, gridSize - 2, r);
        ctx.fill();
    });

    gameLoop = setTimeout(draw, gameSpeed);
}

function gameOver() {
    clearTimeout(gameLoop);
    finalScoreElement.textContent = score;
    overlay.classList.remove('hidden');
}

// Input handling
function handleInput(e) {
    const key = e.key;
    if ((key === 'ArrowUp' || key === 'w') && dy === 0) { nextDx = 0; nextDy = -1; }
    else if ((key === 'ArrowDown' || key === 's') && dy === 0) { nextDx = 0; nextDy = 1; }
    else if ((key === 'ArrowLeft' || key === 'a') && dx === 0) { nextDx = -1; nextDy = 0; }
    else if ((key === 'ArrowRight' || key === 'd') && dx === 0) { nextDx = 1; nextDy = 0; }
}

window.addEventListener('keydown', handleInput);

// Mobile controls
document.getElementById('up-btn').addEventListener('click', () => { if (dy === 0) { nextDx = 0; nextDy = -1; } });
document.getElementById('down-btn').addEventListener('click', () => { if (dy === 0) { nextDx = 0; nextDy = 1; } });
document.getElementById('left-btn').addEventListener('click', () => { if (dx === 0) { nextDx = -1; nextDy = 0; } });
document.getElementById('right-btn').addEventListener('click', () => { if (dx === 0) { nextDx = 1; nextDy = 0; } });

restartBtn.addEventListener('click', initGame);

// Start
initGame();
