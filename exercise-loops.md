# 🔄 Loops Exercises

## 🎯 Number Guessing Game Requirements

> **Objective:** Build an interactive command-line game that uses a `while` loop to guide a player toward a hidden number.

---

### 📋 Core Specifications

* **🎲 Setup:** The computer generates a secret, random target number.
* **⌨️ User Input:** The system prompts the player to enter their guess.
* **🔁 Feedback Loop:** Keep asking for guesses until the player finds the right number:
  * ⬆️ **Too Low:** If the guess is less than the secret number, inform the player that the target is **higher**.
  * ⬇️ **Too High:** If the guess is greater than the secret number, inform the player that the target is **lower**.
* **🏆 Win Condition:** Once the player guesses the exact number, display a **congratulatory message** and end the game.

---

### 💡 Example Gameplay Flow

```text
System: I'm thinking of a secret number. Take a guess!
User:   50
System: Too low! Try a higher number.
User:   75
System: Too high! Try a lower number.
User:   63
System: 🎉 Congratulations! You guessed the secret number!
```