const puzzles = {
  easy: [
    {
      puzzle: "530070000600195000098000060800060003400803001700020006060000280000419005000080079",
      solution: "534678912672195348198342567859761423426853791713924856961537284287419635345286179"
    },
    {
      puzzle: "000260701680070090190004500820100040004602900050003028009300074040050036703018000",
      solution: "435269781682571493197834562826195347374682915951743628519326874248957136763418259"
    }
  ],
  medium: [
    {
      puzzle: "000000907000420180000705026100904000050000040000507009920108000034059000507000000",
      solution: "462831957795426183381795426173984265659312748248567319926178534834259671517643892"
    },
    {
      puzzle: "300000000005009000200504000020000700160000058704310600000890100000067080000005437",
      solution: "397681524645279813218534976823956741169742358754318692472893165531467289986125437"
    }
  ],
  hard: [
    {
      puzzle: "000000010400000000020000000000050407008000300001090000300400200050100000000806000",
      solution: "693784512487512936125963874932651487568247391741398625319475268856129743274836159"
    },
    {
      puzzle: "100007090030020008009600500005300900010080002600004000300000010040000007007000300",
      solution: "162857493534129678789643521475312986913586742628794135356478219241935867897261354"
    }
  ]
};

const board = document.getElementById("sudokuBoard");
const pad = document.getElementById("numberPad");
const message = document.getElementById("message");
const timerEl = document.getElementById("timer");
const mistakesEl = document.getElementById("mistakes");
const levelLabel = document.getElementById("levelLabel");
const levelButtons = document.querySelectorAll(".level-btn");

let currentLevel = "easy";
let currentPuzzle;
let selectedCell = null;
let mistakes = 0;
let seconds = 0;
let timerId;

function startGame(level = currentLevel) {
  currentLevel = level;
  currentPuzzle = pickPuzzle(level);
  selectedCell = null;
  mistakes = 0;
  seconds = 0;
  mistakesEl.textContent = mistakes;
  levelLabel.textContent = capitalize(level);
  message.textContent = "Select a cell, then tap a number.";
  updateLevelButtons();
  renderBoard();
  renderPad();
  restartTimer();
}

function pickPuzzle(level) {
  const group = puzzles[level];
  return group[Math.floor(Math.random() * group.length)];
}

function renderBoard() {
  board.innerHTML = "";

  [...currentPuzzle.puzzle].forEach((value, index) => {
    const cell = document.createElement("input");
    cell.className = "cell";
    cell.inputMode = "numeric";
    cell.maxLength = 1;
    cell.dataset.index = index;
    cell.setAttribute("aria-label", `Sudoku cell ${index + 1}`);

    if (value !== "0") {
      cell.value = value;
      cell.disabled = true;
      cell.classList.add("given");
    }

    cell.addEventListener("click", () => selectCell(cell));
    cell.addEventListener("keydown", handleKeyInput);
    board.appendChild(cell);
  });
}

function renderPad() {
  pad.innerHTML = "";

  for (let value = 1; value <= 9; value++) {
    const button = document.createElement("button");
    button.className = "pad-btn";
    button.textContent = value;
    button.addEventListener("click", () => fillSelectedCell(String(value)));
    pad.appendChild(button);
  }

  const clearButton = document.createElement("button");
  clearButton.className = "pad-btn clear";
  clearButton.textContent = "Clear";
  clearButton.addEventListener("click", () => fillSelectedCell(""));
  pad.appendChild(clearButton);
}

function selectCell(cell) {
  selectedCell = cell;
  const selectedIndex = Number(cell.dataset.index);
  const selectedRow = Math.floor(selectedIndex / 9);
  const selectedCol = selectedIndex % 9;

  document.querySelectorAll(".cell").forEach((item) => {
    const index = Number(item.dataset.index);
    const row = Math.floor(index / 9);
    const col = index % 9;
    const sameBox = Math.floor(row / 3) === Math.floor(selectedRow / 3) && Math.floor(col / 3) === Math.floor(selectedCol / 3);

    item.classList.toggle("selected", item === cell);
    item.classList.toggle("related", item !== cell && (row === selectedRow || col === selectedCol || sameBox));
  });
}

function handleKeyInput(event) {
  if (/^[1-9]$/.test(event.key)) {
    event.preventDefault();
    fillSelectedCell(event.key);
  }

  if (event.key === "Backspace" || event.key === "Delete") {
    event.preventDefault();
    fillSelectedCell("");
  }
}

function fillSelectedCell(value) {
  if (!selectedCell || selectedCell.disabled) {
    message.textContent = "Pick an empty cell first.";
    return;
  }

  const index = Number(selectedCell.dataset.index);
  selectedCell.value = value;
  selectedCell.classList.remove("error", "correct");

  if (!value) {
    message.textContent = "Cell cleared.";
    return;
  }

  if (currentPuzzle.solution[index] === value) {
    selectedCell.classList.add("correct");
    message.textContent = "Nice placement.";
    checkWin();
  } else {
    selectedCell.classList.add("error");
    mistakes += 1;
    mistakesEl.textContent = mistakes;
    message.textContent = mistakes >= 5 ? "Five mistakes. Start a fresh puzzle and strike back." : "That number clashes with the solution.";
  }
}

function checkBoard() {
  const cells = [...document.querySelectorAll(".cell")];
  let empty = 0;
  let wrong = 0;

  cells.forEach((cell, index) => {
    cell.classList.remove("error", "correct");

    if (!cell.value) {
      empty += 1;
      return;
    }

    if (cell.value === currentPuzzle.solution[index]) {
      if (!cell.classList.contains("given")) cell.classList.add("correct");
    } else {
      wrong += 1;
      cell.classList.add("error");
    }
  });

  if (wrong) {
    message.textContent = `${wrong} cell${wrong > 1 ? "s" : ""} need another look.`;
  } else if (empty) {
    message.textContent = `No mistakes so far. ${empty} empty cell${empty > 1 ? "s" : ""} left.`;
  } else {
    celebrateWin();
  }
}

function checkWin() {
  const complete = [...document.querySelectorAll(".cell")].every((cell, index) => cell.value === currentPuzzle.solution[index]);

  if (complete) {
    celebrateWin();
  }
}

function celebrateWin() {
  clearInterval(timerId);
  message.textContent = `Solved in ${timerEl.textContent}. Brilliant grid work.`;
  document.querySelectorAll(".cell").forEach((cell) => cell.classList.add("correct"));
}

function restartTimer() {
  clearInterval(timerId);
  timerEl.textContent = "00:00";

  timerId = setInterval(() => {
    seconds += 1;
    const mins = String(Math.floor(seconds / 60)).padStart(2, "0");
    const secs = String(seconds % 60).padStart(2, "0");
    timerEl.textContent = `${mins}:${secs}`;
  }, 1000);
}

function updateLevelButtons() {
  levelButtons.forEach((button) => {
    button.classList.toggle("active", button.dataset.level === currentLevel);
  });
}

function capitalize(word) {
  return word.charAt(0).toUpperCase() + word.slice(1);
}

levelButtons.forEach((button) => {
  button.addEventListener("click", () => startGame(button.dataset.level));
});

document.getElementById("newGameBtn").addEventListener("click", () => startGame());
document.getElementById("checkBtn").addEventListener("click", checkBoard);

startGame("easy");

