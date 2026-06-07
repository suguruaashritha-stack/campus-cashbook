const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");
const scoreEl = document.getElementById("score");
const lengthEl = document.getElementById("length");
const bestEl = document.getElementById("best");
const overlay = document.getElementById("overlay");
const startBtn = document.getElementById("startBtn");
const pauseBtn = document.getElementById("pauseBtn");

const world = { width: 3200, height: 3200 };
const pointer = { x: 0, y: 0, active: false };
const camera = { x: 0, y: 0 };
const food = [];
const bots = [];
const keys = new Set();

let player;
let running = false;
let paused = false;
let gameOver = false;
let lastTime = 0;
let score = 0;
let best = Number(localStorage.getItem("slitherBest") || 0);

bestEl.textContent = best;

const palette = ["#7ef0c1", "#ffcb69", "#ff6b8a", "#78c7ff", "#f7a9ff", "#b7f566"];

function resize() {
  const ratio = window.devicePixelRatio || 1;
  canvas.width = Math.floor(window.innerWidth * ratio);
  canvas.height = Math.floor(window.innerHeight * ratio);
  canvas.style.width = `${window.innerWidth}px`;
  canvas.style.height = `${window.innerHeight}px`;
  ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
  pointer.x = window.innerWidth / 2;
  pointer.y = window.innerHeight / 2;
}

function random(min, max) {
  return Math.random() * (max - min) + min;
}

function distance(a, b) {
  return Math.hypot(a.x - b.x, a.y - b.y);
}

function angleTo(from, to) {
  return Math.atan2(to.y - from.y, to.x - from.x);
}

function clamp(value, min, max) {
  return Math.max(min, Math.min(max, value));
}

function spawnFood(count, near) {
  for (let i = 0; i < count; i += 1) {
    const radius = random(4, 9);
    food.push({
      x: near ? clamp(near.x + random(-180, 180), 20, world.width - 20) : random(40, world.width - 40),
      y: near ? clamp(near.y + random(-180, 180), 20, world.height - 20) : random(40, world.height - 40),
      radius,
      value: Math.round(radius * 3),
      color: palette[Math.floor(Math.random() * palette.length)],
      phase: random(0, Math.PI * 2)
    });
  }
}

function makeSnake(x, y, color, isPlayer = false) {
  const segments = [];
  for (let i = 0; i < 24; i += 1) {
    segments.push({ x: x - i * 9, y });
  }

  return {
    x,
    y,
    angle: random(0, Math.PI * 2),
    targetAngle: 0,
    color,
    radius: isPlayer ? 12 : random(10, 14),
    speed: isPlayer ? 205 : random(135, 175),
    turnSpeed: isPlayer ? 7 : random(2.2, 3.6),
    segments,
    maxSegments: isPlayer ? 24 : Math.floor(random(26, 48)),
    dead: false,
    isPlayer,
    wanderTimer: 0,
    target: { x: random(0, world.width), y: random(0, world.height) }
  };
}

function resetGame() {
  food.length = 0;
  bots.length = 0;
  score = 0;
  gameOver = false;
  paused = false;
  running = true;
  player = makeSnake(world.width / 2, world.height / 2, "#7ef0c1", true);

  spawnFood(520);
  for (let i = 0; i < 8; i += 1) {
    bots.push(makeSnake(random(220, world.width - 220), random(220, world.height - 220), palette[i % palette.length]));
  }

  overlay.classList.remove("is-visible");
  pauseBtn.textContent = "Pause";
  updateHud();
}

function updateHud() {
  scoreEl.textContent = score;
  lengthEl.textContent = player ? player.maxSegments : 24;
  bestEl.textContent = best;
}

function wrapAngle(angle) {
  while (angle < -Math.PI) angle += Math.PI * 2;
  while (angle > Math.PI) angle -= Math.PI * 2;
  return angle;
}

function steerSnake(snake, targetAngle, dt) {
  const diff = wrapAngle(targetAngle - snake.angle);
  const maxTurn = snake.turnSpeed * dt;
  snake.angle += clamp(diff, -maxTurn, maxTurn);
}

function moveSnake(snake, dt) {
  snake.x += Math.cos(snake.angle) * snake.speed * dt;
  snake.y += Math.sin(snake.angle) * snake.speed * dt;
  snake.x = clamp(snake.x, snake.radius, world.width - snake.radius);
  snake.y = clamp(snake.y, snake.radius, world.height - snake.radius);

  const head = snake.segments[0];
  if (!head || Math.hypot(snake.x - head.x, snake.y - head.y) > 4) {
    snake.segments.unshift({ x: snake.x, y: snake.y });
  }

  while (snake.segments.length > snake.maxSegments) {
    snake.segments.pop();
  }
}

function updatePlayer(dt) {
  const target = {
    x: camera.x + pointer.x,
    y: camera.y + pointer.y
  };

  if (keys.has("ArrowUp") || keys.has("KeyW")) target.y -= 220;
  if (keys.has("ArrowDown") || keys.has("KeyS")) target.y += 220;
  if (keys.has("ArrowLeft") || keys.has("KeyA")) target.x -= 220;
  if (keys.has("ArrowRight") || keys.has("KeyD")) target.x += 220;

  steerSnake(player, angleTo(player, target), dt);
  moveSnake(player, dt);
}

function updateBots(dt) {
  bots.forEach((bot) => {
    bot.wanderTimer -= dt;
    const nearestFood = food.reduce((nearest, orb) => {
      const current = Math.hypot(orb.x - bot.x, orb.y - bot.y);
      return current < nearest.distance ? { orb, distance: current } : nearest;
    }, { orb: null, distance: 280 });

    if (nearestFood.orb) {
      bot.target = nearestFood.orb;
    } else if (bot.wanderTimer <= 0 || distance(bot, bot.target) < 80) {
      bot.target = { x: random(120, world.width - 120), y: random(120, world.height - 120) };
      bot.wanderTimer = random(1.2, 3.5);
    }

    steerSnake(bot, angleTo(bot, bot.target), dt);
    moveSnake(bot, dt);
  });
}

function eatFood(snake) {
  for (let i = food.length - 1; i >= 0; i -= 1) {
    const orb = food[i];
    if (Math.hypot(snake.x - orb.x, snake.y - orb.y) < snake.radius + orb.radius + 4) {
      snake.maxSegments += snake.isPlayer ? 2 : 1;
      if (snake.isPlayer) {
        score += orb.value;
        best = Math.max(best, score);
        localStorage.setItem("slitherBest", String(best));
      }
      food.splice(i, 1);
      spawnFood(1);
    }
  }
}

function hitsBody(headSnake, bodySnake) {
  const start = headSnake === bodySnake ? 18 : 7;
  for (let i = start; i < bodySnake.segments.length; i += 3) {
    const part = bodySnake.segments[i];
    if (Math.hypot(headSnake.x - part.x, headSnake.y - part.y) < headSnake.radius + bodySnake.radius * 0.72) {
      return true;
    }
  }
  return false;
}

function explodeSnake(snake) {
  snake.segments.forEach((part, index) => {
    if (index % 3 === 0) {
      food.push({
        x: clamp(part.x + random(-8, 8), 20, world.width - 20),
        y: clamp(part.y + random(-8, 8), 20, world.height - 20),
        radius: random(5, 10),
        value: 10,
        color: snake.color,
        phase: random(0, Math.PI * 2)
      });
    }
  });
}

function checkCollisions() {
  [player, ...bots].forEach(eatFood);

  if (player.x <= player.radius || player.x >= world.width - player.radius || player.y <= player.radius || player.y >= world.height - player.radius) {
    endGame();
    return;
  }

  if (hitsBody(player, player) || bots.some((bot) => hitsBody(player, bot))) {
    endGame();
  }

  for (let i = bots.length - 1; i >= 0; i -= 1) {
    const bot = bots[i];
    if (hitsBody(bot, player) || bots.some((other) => other !== bot && hitsBody(bot, other))) {
      explodeSnake(bot);
      bots.splice(i, 1);
      bots.push(makeSnake(random(220, world.width - 220), random(220, world.height - 220), palette[Math.floor(Math.random() * palette.length)]));
    }
  }
}

function endGame() {
  running = false;
  gameOver = true;
  explodeSnake(player);
  overlay.querySelector("h1").textContent = "Game Over";
  overlay.querySelector("p").textContent = `Final score: ${score}. Eat orbs, avoid bodies, and try to beat your best run.`;
  startBtn.textContent = "Play Again";
  overlay.classList.add("is-visible");
}

function drawGrid() {
  const spacing = 80;
  const left = Math.floor(camera.x / spacing) * spacing;
  const top = Math.floor(camera.y / spacing) * spacing;

  ctx.strokeStyle = "rgba(255, 255, 255, 0.055)";
  ctx.lineWidth = 1;
  ctx.beginPath();
  for (let x = left; x < camera.x + window.innerWidth + spacing; x += spacing) {
    ctx.moveTo(Math.round(x - camera.x), 0);
    ctx.lineTo(Math.round(x - camera.x), window.innerHeight);
  }
  for (let y = top; y < camera.y + window.innerHeight + spacing; y += spacing) {
    ctx.moveTo(0, Math.round(y - camera.y));
    ctx.lineTo(window.innerWidth, Math.round(y - camera.y));
  }
  ctx.stroke();
}

function drawFood(time) {
  food.forEach((orb) => {
    const x = orb.x - camera.x;
    const y = orb.y - camera.y;
    if (x < -30 || y < -30 || x > window.innerWidth + 30 || y > window.innerHeight + 30) return;

    const pulse = Math.sin(time * 0.006 + orb.phase) * 1.5;
    ctx.shadowBlur = 16;
    ctx.shadowColor = orb.color;
    ctx.fillStyle = orb.color;
    ctx.beginPath();
    ctx.arc(x, y, orb.radius + pulse, 0, Math.PI * 2);
    ctx.fill();
  });
  ctx.shadowBlur = 0;
}

function drawSnake(snake) {
  for (let i = snake.segments.length - 1; i >= 0; i -= 1) {
    const part = snake.segments[i];
    const fade = 1 - i / snake.segments.length;
    const radius = snake.radius * (0.68 + fade * 0.32);
    const x = part.x - camera.x;
    const y = part.y - camera.y;

    ctx.fillStyle = snake.color;
    ctx.globalAlpha = 0.46 + fade * 0.54;
    ctx.beginPath();
    ctx.arc(x, y, radius, 0, Math.PI * 2);
    ctx.fill();
  }

  const headX = snake.x - camera.x;
  const headY = snake.y - camera.y;
  ctx.globalAlpha = 1;
  ctx.fillStyle = snake.color;
  ctx.shadowBlur = snake.isPlayer ? 18 : 9;
  ctx.shadowColor = snake.color;
  ctx.beginPath();
  ctx.arc(headX, headY, snake.radius + 1, 0, Math.PI * 2);
  ctx.fill();
  ctx.shadowBlur = 0;

  const eyeOffset = snake.radius * 0.42;
  const side = snake.angle + Math.PI / 2;
  const noseX = Math.cos(snake.angle) * snake.radius * 0.45;
  const noseY = Math.sin(snake.angle) * snake.radius * 0.45;

  ctx.fillStyle = "#071018";
  [-1, 1].forEach((dir) => {
    ctx.beginPath();
    ctx.arc(
      headX + noseX + Math.cos(side) * eyeOffset * dir,
      headY + noseY + Math.sin(side) * eyeOffset * dir,
      2.5,
      0,
      Math.PI * 2
    );
    ctx.fill();
  });
}

function drawBounds() {
  ctx.strokeStyle = "rgba(255, 107, 138, 0.75)";
  ctx.lineWidth = 8;
  ctx.strokeRect(-camera.x, -camera.y, world.width, world.height);
}

function draw(time) {
  ctx.clearRect(0, 0, window.innerWidth, window.innerHeight);
  drawGrid();
  drawBounds();
  drawFood(time);
  bots.forEach(drawSnake);
  if (player) drawSnake(player);
  ctx.globalAlpha = 1;
}

function updateCamera() {
  camera.x = clamp(player.x - window.innerWidth / 2, 0, world.width - window.innerWidth);
  camera.y = clamp(player.y - window.innerHeight / 2, 0, world.height - window.innerHeight);
}

function loop(time = 0) {
  const dt = Math.min((time - lastTime) / 1000 || 0, 0.033);
  lastTime = time;

  if (running && !paused) {
    updatePlayer(dt);
    updateBots(dt);
    checkCollisions();
    updateCamera();
    updateHud();
  }

  draw(time);
  requestAnimationFrame(loop);
}

function setPointer(event) {
  const point = event.touches ? event.touches[0] : event;
  pointer.x = point.clientX;
  pointer.y = point.clientY;
  pointer.active = true;
}

function togglePause() {
  if (!running || gameOver) return;
  paused = !paused;
  pauseBtn.textContent = paused ? "Resume" : "Pause";
  overlay.querySelector("h1").textContent = "Paused";
  overlay.querySelector("p").textContent = "Catch your breath, then slip back into the arena.";
  startBtn.textContent = "Resume";
  overlay.classList.toggle("is-visible", paused);
}

window.addEventListener("resize", resize);
window.addEventListener("mousemove", setPointer);
window.addEventListener("touchstart", setPointer, { passive: true });
window.addEventListener("touchmove", setPointer, { passive: true });

window.addEventListener("keydown", (event) => {
  keys.add(event.code);
  if (event.code === "Space") {
    event.preventDefault();
    togglePause();
  }
  if (event.code === "KeyR") {
    resetGame();
  }
});

window.addEventListener("keyup", (event) => {
  keys.delete(event.code);
});

startBtn.addEventListener("click", () => {
  if (paused) {
    togglePause();
  } else {
    overlay.querySelector("h1").textContent = "Slither Arena";
    resetGame();
  }
});

pauseBtn.addEventListener("click", togglePause);

resize();
resetGame();
running = false;
overlay.classList.add("is-visible");
loop();
