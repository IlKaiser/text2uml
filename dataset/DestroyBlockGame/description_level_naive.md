# DestroyBlock Application Specification

The DestroyBlock application first lets a game admin design a game, then lets players play it and compete for a place in the game's hall of fame.

## Users

- Each user has a unique **username** and a single **password**.
- Every user is always a **player** and may optionally be an **admin**.
- When logging in, a user selects either **admin mode** or **play mode**.

## Design Game

Only an admin may create a game.

**Game**
- Each game has a unique **name** and its own **hall of fame**.
- The admin designs a game by defining a set of **blocks**.

**Blocks**
- Each block has a **color** and a **point value** between 1 and 1000, set by the admin.

**Levels**
- A game has several levels, defined by the admin.
- Levels are numbered from **Level 1**, up to a maximum of **99** levels.
- For each level, the admin specifies the starting arrangement of blocks in a grid. Blocks occupy grid cells identified by column/row: the top-left cell is 1/1, the cell to its right is 2/1, the cell below it is 1/2, and so on.
- Alternatively, the admin may define a level as **random**, meaning its top blocks are randomly selected from the admin's defined block set.
- The number of blocks shown at the start of each level is the same and is set by the admin.

**Progression across levels**
- With each level, the **ball speed** increases (starting from the minimum speed) and the **paddle length** decreases gradually (from maximum toward minimum).
- The admin specifies the game's **minimum speed**, **speed increase factor**, **maximum paddle length**, and **minimum paddle length**.

## Play Game

A player can play a game once the admin has **published** it.

**Setup (start of game or level)**
- The application places the blocks at the top of the play area as designed by the admin.
- The ball starts in the center of the play area and drops straight down.
- The player's paddle starts centered at the bottom of the play area.

**Gameplay**
- The player moves the paddle left and right along the bottom, trying to bounce the ball toward the blocks.
- The ball moves at a given speed and direction, bouncing off the top wall and both side walls.
- When the ball hits a block, it bounces back, the block disappears, and the player scores that block's points.
- Destroying the last block advances the player to the next level.
- If the ball reaches the bottom wall, it goes out of bounds and the player loses one life.

**Lives and game end**
- A player starts a game with **three lives**.
- The game ends when the player loses all three lives or finishes the last level. The total score is then displayed in the game's hall of fame.

**Saving and resuming**
- The game is saved at the end of each level and whenever the player pauses.
- A paused game can be resumed by the player.
- The next level does not start automatically; it begins only upon player confirmation.

## Players, Admins, and Competition

- A user may be a player for one game and an admin for another, but never both for the **same** game.
- Each game has exactly **one admin**.
- Players compete against each other for the high score in the game's hall of fame.
- A player may play different games, and may play the same game multiple times.
- Only one game can be played at a time; games are never played in parallel.
