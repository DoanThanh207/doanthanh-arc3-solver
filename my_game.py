import random
import numpy as np
from arcengine import ARCBaseGame, Level, Sprite, GameAction, GameState, ActionInput

class SimpleGame(ARCBaseGame):
    def __init__(self):
        # Create a player sprite (color 1, blue)
        player = Sprite(pixels=[[1]], name="player", x=10, y=10)
        # Create a target sprite (color 2, red)
        target = Sprite(pixels=[[2]], name="target", x=20, y=20)
        
        # Create a level with these sprites
        level = Level(sprites=[player, target], grid_size=(64, 64))
        
        # Initialize the game
        super().__init__(game_id="simple_game-v1", levels=[level])

    def step(self):
        # Get current action
        action = self._action.id
        player = self.current_level.get_sprites_by_name("player")[0]
        target = self.current_level.get_sprites_by_name("target")[0]
        
        if action == GameAction.ACTION1: # Up
            player.move(0, -1)
        elif action == GameAction.ACTION2: # Down
            player.move(0, 1)
        elif action == GameAction.ACTION3: # Left
            player.move(-1, 0)
        elif action == GameAction.ACTION4: # Right
            player.move(1, 0)
        
        # Check win condition
        if player.x == target.x and player.y == target.y:
            self.win()
        
        # Complete the action
        self.complete_action()

if __name__ == "__main__":
    # Test the game locally
    game = SimpleGame()
    print(f"Game ID: {game.game_id}")
    player = game.current_level.get_sprites_by_name('player')[0]
    target = game.current_level.get_sprites_by_name('target')[0]
    print(f"Player at: ({player.x}, {player.y})")
    print(f"Target at: ({target.x}, {target.y})")
    
    # Move player to target
    for _ in range(10):
        game.perform_action(ActionInput(id=GameAction.ACTION2)) # Move down
        game.perform_action(ActionInput(id=GameAction.ACTION4)) # Move right
        
    player = game.current_level.get_sprites_by_name('player')[0]
    print(f"Player at: ({player.x}, {player.y})")
    if player.x == 20 and player.y == 20:
        print("Win condition met!")
