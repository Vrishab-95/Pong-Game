# 🏓 Pong Game

A classic two-player Pong game built in Python using the Turtle graphics module. Players control paddles on opposite sides of the screen and compete to keep the ball in play while scoring points against their opponent.

This project was created as part of learning object-oriented programming (OOP), game development fundamentals, collision detection, and event handling in Python.

---

## 🎮 Features

- Two-player local multiplayer gameplay.
- Smooth paddle movement with keyboard controls.
- Ball collision detection with walls and paddles.
- Dynamic ball speed increase after each paddle hit.
- Automatic score tracking.
- Ball reset after a player scores.
- Object-oriented design using separate classes.

---

## 🛠 Technologies Used

- Python 3
- Turtle Graphics
- Object-Oriented Programming (OOP)

---

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/python-pong-game.git
cd python-pong-game
```

### 2. Ensure Python is Installed

Check your Python version:

```bash
python --version
```

or

```bash
python3 --version
```

Python 3.8+ is recommended.

---

## ▶️ Running the Game

Start the game using:

```bash
python main.py
```

A game window will open automatically.

---

## 🎮 Controls

### Left Player

| Key | Action |
|-------|----------|
| W | Move Up |
| S | Move Down |

### Right Player

| Key | Action |
|-------|----------|
| ↑ Up Arrow | Move Up |
| ↓ Down Arrow | Move Down |

---

## 📂 Project Structure

```text
Pong-Game/
│
├── main.py
├── paddle.py
├── ball.py
├── scoreboard.py
└── README.md
```

---

## 🧠 How It Works

### Paddle System

Each paddle is represented by a custom `Paddle` class that inherits from Turtle.

```python
class Paddle(Turtle):
```

Features:

- Custom paddle positioning
- Movement boundaries
- Keyboard controls
- Independent left/right paddle instances

---

### Ball Physics

The `Ball` class controls:

- Ball movement
- Wall collisions
- Paddle collisions
- Speed adjustments
- Position resets

Example:

```python
ball.move_ball()
```

The ball increases speed every time it hits a paddle:

```python
self.move_speed *= 0.9
```

This gradually makes gameplay more challenging.

---

### Collision Detection

#### Wall Collision

When the ball reaches the top or bottom edge:

```python
if ball.ycor() > 280 or ball.ycor() < -280:
    ball.bounce_y()
```

The vertical direction is reversed.

---

#### Paddle Collision

When the ball contacts a paddle:

```python
if ball.distance(r_paddle) < 50 and ball.xcor() > 320:
```

or

```python
if ball.distance(l_paddle) < 50 and ball.xcor() < -320:
```

The horizontal direction is reversed and the ball speed increases.

---

### Score Tracking

The `ScoreBoard` class maintains:

- Left player score
- Right player score
- On-screen score display

Scores are updated whenever a player misses the ball.

Example:

```python
scoreboard.update_scoreboard("l")
```

---

## 🏆 Scoring Rules

| Event | Result |
|---------|----------|
| Ball passes right paddle | Left player scores |
| Ball passes left paddle | Right player scores |
| Ball hits paddle | Ball bounces back |
| Ball hits wall | Ball bounces vertically |

---

## 📸 Gameplay Overview

```text
+---------------------------------------+
|                                       |
|               0     0                 |
|                                       |
|   █                               █   |
|   █             ●                 █   |
|   █                               █   |
|                                       |
+---------------------------------------+
```

- Left player controls the left paddle.
- Right player controls the right paddle.
- First player to consistently outplay their opponent wins.

---

## 📈 Future Improvements

### Gameplay

- Winning score limit.
- Game over screen.
- Pause functionality.
- Restart button.
- Single-player mode against AI.

### Visual Enhancements

- Sound effects.
- Animated score transitions.
- Particle effects.
- Improved UI design.

### Technical Improvements

- Delta-time movement.
- Difficulty settings.
- Settings menu.
- Save high scores.

---

## 🎯 Concepts Demonstrated

This project demonstrates:

- Object-Oriented Programming
- Class Inheritance
- Event-Driven Programming
- Collision Detection
- Game Loops
- State Management
- Turtle Graphics
- Keyboard Event Handling

---

## ⚠️ Known Limitations

- No AI opponent.
- Scores reset when the program closes.
- Two-player local gameplay only.

---

## 👨‍💻 Author

Created by Vrishab Naik while learning Python game development and object-oriented programming.

### Skills Practiced

- Python OOP
- Turtle Graphics
- Game Loops
- Collision Detection
- Modular Project Structure

If you found this project useful, consider giving the repository a ⭐ on GitHub.

---

## 📄 License

This project is open-source and available under the MIT License.
