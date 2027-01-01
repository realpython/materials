"""
Arcade Platformer

Demonstrating the capabilities of arcade in a platformer game
Supporting the Arcade Platformer article on https://realpython.com

All game artwork from kenney.nl
Game sounds and tile maps by author
"""

import math
import pathlib

import arcade
import constants as game

# Assets path
ASSETS_PATH = pathlib.Path(__file__).resolve().parent.parent / "assets"


class WalkingSprite(arcade.Sprite):
    """A sprite that animates as it walks and climbs"""

    def __init__(self, center_x: float = 0, center_y: float = 0) -> None:
        super().__init__(center_x=center_x, center_y=center_y)

        # Which way is the sprite facing?
        self.state = arcade.FACE_RIGHT

        # The textures for each activity
        self.stand_right_texture = None
        self.stand_left_texture = None
        self.walk_right_textures = []
        self.walk_left_textures = []
        self.climb_textures = []

        # Track the animation
        self.cur_texture_index = 0
        self.texture_change_distance = 20
        self.last_texture_change_position = (center_x, center_y)

    def update_animation(self, delta_time: float = 1 / 60) -> None:
        """Picks the next texture based on how the sprite is moving"""

        # Figure out which way the sprite is facing
        if self.change_x > 0:
            self.state = arcade.FACE_RIGHT
        elif self.change_x < 0:
            self.state = arcade.FACE_LEFT

        # A sprite that isn't moving just stands there
        if self.change_x == 0 and self.change_y == 0:
            if self.state == arcade.FACE_RIGHT:
                self.texture = self.stand_right_texture
            else:
                self.texture = self.stand_left_texture
            return

        # Pick the texture list for the current activity
        if self.change_x == 0 and self.climb_textures:
            textures = self.climb_textures
        elif self.state == arcade.FACE_RIGHT:
            textures = self.walk_right_textures
        else:
            textures = self.walk_left_textures

        # Only switch textures after the sprite has moved far enough
        distance = math.dist(self.position, self.last_texture_change_position)
        if distance >= self.texture_change_distance:
            self.last_texture_change_position = self.position
            self.cur_texture_index += 1

        self.texture = textures[self.cur_texture_index % len(textures)]


class Enemy(WalkingSprite):
    """An enemy sprite with basic walking movement"""

    def __init__(self, pos_x: int, pos_y: int) -> None:
        super().__init__(center_x=pos_x, center_y=pos_y)

        # Where are the enemy images stored?
        texture_path = ASSETS_PATH / "images" / "enemies"

        # Set up the appropriate textures
        walking_texture_paths = [
            texture_path / "slimePurple.png",
            texture_path / "slimePurple_move.png",
        ]

        # Load them all now
        self.walk_left_textures = [
            arcade.load_texture(texture) for texture in walking_texture_paths
        ]
        self.walk_right_textures = [
            texture.flip_left_right() for texture in self.walk_left_textures
        ]
        self.stand_left_texture = self.walk_left_textures[0]
        self.stand_right_texture = self.walk_right_textures[0]

        # Set the enemy defaults
        self.state = arcade.FACE_LEFT
        self.change_x = -game.PLAYER_MOVE_SPEED // 2

        # Set the initial texture
        self.texture = self.stand_left_texture


class OverlayView(arcade.View):
    """Shows the game view underneath a translucent layer with a message"""

    def __init__(self, game_view: arcade.View, *messages: str) -> None:
        # Initialize the parent
        super().__init__()

        # Store a reference to the underlying view
        self.game_view = game_view

        # Store a semitransparent color to use as an overlay
        self.fill_color = arcade.color.WHITE.replace(a=150)

        # Center each line of the message on the screen
        self.messages = [
            arcade.Text(
                message,
                x=game.SCREEN_WIDTH / 2,
                y=330 - 50 * index,
                color=arcade.color.INDIGO,
                font_size=40,
                anchor_x="center",
            )
            for index, message in enumerate(messages)
        ]

    def on_draw(self) -> None:
        """Draw the underlying screen, then the overlay and the messages"""

        # First, draw the underlying view
        # This also clears the screen, so no need to do it again
        self.game_view.on_draw()

        # Switch back to window coordinates for the overlay
        self.window.default_camera.use()

        # Now cover the whole window with the semitransparent color
        arcade.draw_rect_filled(self.window.rect, self.fill_color)

        # Now show the messages
        for message in self.messages:
            message.draw()


class TitleView(arcade.View):
    """Displays a title screen and prompts the user to begin the game.
    Provides a way to show instructions and start the game.
    """

    def __init__(self) -> None:
        super().__init__()

        # Find the title image in the images folder
        title_image_path = ASSETS_PATH / "images" / "title_image.png"

        # Load our title image
        self.title_image = arcade.load_texture(title_image_path)

        # The instructions to flash on the screen
        self.instructions = arcade.Text(
            "Enter to Start | I for Instructions",
            x=100,
            y=220,
            color=arcade.color.INDIGO,
            font_size=40,
        )

        # Set our display timer
        self.display_timer = 3.0

        # Are we showing the instructions?
        self.show_instructions = False

    def on_update(self, delta_time: float) -> None:
        """Manages the timer to toggle the instructions

        Arguments:
            delta_time -- time passed since last update
        """

        # First, count down the time
        self.display_timer -= delta_time

        # If the timer has run out, we toggle the instructions
        if self.display_timer < 0:
            # Toggle whether to show the instructions
            self.show_instructions = not self.show_instructions

            # And reset the timer so the instructions flash slowly
            self.display_timer = 1.0

    def on_draw(self) -> None:
        # Clear the screen
        self.clear()

        # Draw the title image so it fills the window
        arcade.draw_texture_rect(self.title_image, self.window.rect)

        # Should we show our instructions?
        if self.show_instructions:
            self.instructions.draw()

    def on_key_press(self, key: int, modifiers: int) -> None:
        """Start the game or show the instructions

        Arguments:
            key -- Which key was pressed
            modifiers -- What modifiers were active
        """
        if key == arcade.key.RETURN:
            game_view = PlatformerView()
            game_view.setup()
            self.window.show_view(game_view)
        elif key == arcade.key.I:
            instructions_view = InstructionsView()
            self.window.show_view(instructions_view)


class InstructionsView(arcade.View):
    """Show instructions to the player"""

    def __init__(self) -> None:
        """Create instructions screen"""
        super().__init__()

        # Find the instructions image in the image folder
        instructions_image_path = (
            ASSETS_PATH / "images" / "instructions_image.png"
        )

        # Load our instructions image
        self.instructions_image = arcade.load_texture(instructions_image_path)

    def on_draw(self) -> None:
        # Clear the screen
        self.clear()

        # Draw the instructions image so it fills the window
        arcade.draw_texture_rect(self.instructions_image, self.window.rect)

    def on_key_press(self, key: int, modifiers: int) -> None:
        """Start the game when the user presses Enter

        Arguments:
            key -- Which key was pressed
            modifiers -- What modifiers were active
        """
        if key == arcade.key.RETURN:
            game_view = PlatformerView()
            game_view.setup()
            self.window.show_view(game_view)

        elif key == arcade.key.ESCAPE:
            title_view = TitleView()
            self.window.show_view(title_view)


class PauseView(OverlayView):
    """Shown when the game is paused"""

    def __init__(self, game_view: arcade.View) -> None:
        """Create the pause screen"""
        super().__init__(game_view, "PAUSED - ESC TO CONTINUE")

    def on_key_press(self, key: int, modifiers: int) -> None:
        """Resume the game when the user presses ESC again

        Arguments:
            key -- Which key was pressed
            modifiers -- What modifiers were active
        """
        if key == arcade.key.ESCAPE:
            self.window.show_view(self.game_view)


class VictoryView(OverlayView):
    """Shown when a level is completed"""

    def __init__(
        self, game_view: arcade.View, victory_sound: arcade.Sound
    ) -> None:
        super().__init__(game_view, "SUCCESS! Press Enter for next level...")

        # Play the victory sound
        arcade.play_sound(victory_sound)

    def on_key_press(self, key: int, modifiers: int) -> None:
        """Start the next level when the user presses Enter

        Arguments:
            key -- Which key was pressed
            modifiers -- What modifiers were active
        """
        if key == arcade.key.ENTER:
            self.game_view.level += 1
            self.game_view.setup()
            self.window.show_view(self.game_view)


class GameOverView(OverlayView):
    """Shown when the player loses the game"""

    def __init__(self, game_view: arcade.View) -> None:
        """Create the game over screen"""
        super().__init__(
            game_view, "Game Over!", "Enter to restart, ESC to exit"
        )

    def on_key_press(self, key: int, modifiers: int) -> None:
        """Restart the current level when the user presses Enter

        Arguments:
            key -- Which key was pressed
            modifiers -- What modifiers were active
        """
        if key == arcade.key.ENTER:
            # Reset the current level
            self.game_view.setup()
            self.window.show_view(self.game_view)

        elif key == arcade.key.ESCAPE:
            arcade.exit()


class PlatformerView(arcade.View):
    def __init__(self) -> None:
        super().__init__()

        # These lists will hold different sets of sprites
        self.coins = None
        self.background = None
        self.walls = None
        self.ladders = None
        self.goals = None
        self.enemies = None
        self.moving_platforms = None

        # One sprite for the player, no more is needed
        self.player = None

        # We need a physics engine as well
        self.physics_engine = None

        # Someplace to keep score
        self.score = 0

        # Which level are we on?
        self.level = 1

        # Load up our sounds here
        self.coin_sound = arcade.load_sound(
            ASSETS_PATH / "sounds" / "coin.wav"
        )
        self.jump_sound = arcade.load_sound(
            ASSETS_PATH / "sounds" / "jump.wav"
        )
        self.victory_sound = arcade.load_sound(
            ASSETS_PATH / "sounds" / "victory.wav"
        )

        # A camera that scrolls around the game world
        self.camera = arcade.Camera2D()

        # Track the bottom left corner of the camera
        self.view_left = 0
        self.view_bottom = 0

        # A second camera that stays fixed, for the score
        self.gui_camera = arcade.Camera2D()

        # The score, drawn twice for a shadow effect
        self.score_shadow = arcade.Text(
            "Score: 0", x=10, y=10, color=arcade.csscolor.BLACK, font_size=40
        )
        self.score_text = arcade.Text(
            "Score: 0", x=15, y=15, color=arcade.csscolor.WHITE, font_size=40
        )

        # Check if a game controller is connected
        controllers = arcade.get_controllers()

        if controllers:
            # If so, get the first one
            self.controller = controllers[0]
            self.controller.open()
        else:
            # If not, flag it so we won't use it
            print("There are no game controllers")
            self.controller = None

        # Flag for entering view mode - allows super-user to skim around
        self.view_mode = False

    def setup(self) -> None:
        """Sets up the game for the current level"""

        # Get the current map based on the level
        map_name = f"platform_level_{self.level:02}.tmx"
        map_path = ASSETS_PATH / map_name

        # What are the names of the layers?
        wall_layer = "ground"
        coin_layer = "coins"
        goal_layer = "goal"
        background_layer = "background"
        ladders_layer = "ladders"
        moving_platforms_layer = "moving_platforms"
        synchronized_platforms_layer = "synch_platforms"

        # Load the current map
        game_map = arcade.load_tilemap(
            map_path,
            scaling=game.MAP_SCALING,
            layer_options={
                moving_platforms_layer: {"use_spatial_hash": False},
                synchronized_platforms_layer: {"use_spatial_hash": False},
            },
        )

        # Load the layers
        self.background = game_map.sprite_lists[background_layer]
        self.goals = game_map.sprite_lists[goal_layer]
        self.walls = game_map.sprite_lists[wall_layer]
        self.coins = game_map.sprite_lists[coin_layer]

        # Not every level has ladders, so use an empty list if there are none
        self.ladders = game_map.sprite_lists.get(
            ladders_layer, arcade.SpriteList()
        )

        # Moving platforms are optional as well
        self.moving_platforms = game_map.sprite_lists.get(
            moving_platforms_layer, arcade.SpriteList()
        )

        # Process synchronized platforms
        synchronized_platforms = game_map.sprite_lists.get(
            synchronized_platforms_layer, arcade.SpriteList()
        )

        # Create a dict of grouped sprites
        self.synchronized_groups = {}
        for sprite in synchronized_platforms:
            # Get the current group number
            current_group = sprite.properties["group"]
            # If this group number isn't in the dict, create a new list
            if current_group not in self.synchronized_groups:
                self.synchronized_groups[current_group] = []
            # Append the sprite to the given list
            self.synchronized_groups[current_group].append(sprite)

            # Set the initial position of each moving platform
            if "boundary_left" in sprite.properties:
                sprite.left = sprite.properties["boundary_left"]
            if "boundary_bottom" in sprite.properties:
                sprite.bottom = sprite.properties["boundary_bottom"]

            # Add each sprite to the moving platforms so collision works
            self.moving_platforms.append(sprite)

        # Set the background color
        background_color = arcade.color.FRESH_AIR
        if game_map.background_color:
            background_color = game_map.background_color
        self.background_color = background_color

        # Find the edge of the map to control camera scrolling
        self.map_width = game_map.width * game_map.tile_width

        # Create the player sprite if they're not already set up
        if self.player is None:
            self.player = self.create_player_sprite()

        # Move the player sprite back to the beginning
        self.player.center_x = game.PLAYER_START_X
        self.player.center_y = game.PLAYER_START_Y
        self.player.change_x = 0
        self.player.change_y = 0

        # Set up our enemies
        self.enemies = self.create_enemy_sprites()

        # Reset the camera
        self.view_left = 0
        self.view_bottom = 0

        # Load the physics engine for this map
        self.physics_engine = arcade.PhysicsEnginePlatformer(
            player_sprite=self.player,
            walls=self.walls,
            gravity_constant=game.GRAVITY,
            ladders=self.ladders,
            platforms=self.moving_platforms,
        )

    def create_enemy_sprites(self) -> arcade.SpriteList:
        """Creates enemy sprites appropriate for the current level

        Returns:
            A Sprite List of enemies
        """
        enemies = arcade.SpriteList()

        # Only enemies on level 2
        if self.level == 2:
            enemies.append(Enemy(1464, 320))

        return enemies

    def create_player_sprite(self) -> WalkingSprite:
        """Creates the animated player sprite

        Returns:
            The properly set up player sprite
        """
        # Where are the player images stored?
        texture_path = ASSETS_PATH / "images" / "player"

        # Set up the appropriate textures
        walking_paths = [
            texture_path / f"alienGreen_walk{x}.png" for x in (1, 2)
        ]
        climbing_paths = [
            texture_path / f"alienGreen_climb{x}.png" for x in (1, 2)
        ]
        standing_path = texture_path / "alienGreen_stand.png"

        # Load them all now
        walking_right_textures = [
            arcade.load_texture(texture) for texture in walking_paths
        ]
        walking_left_textures = [
            texture.flip_left_right() for texture in walking_right_textures
        ]
        climbing_textures = [
            arcade.load_texture(texture) for texture in climbing_paths
        ]
        standing_right_texture = arcade.load_texture(standing_path)
        standing_left_texture = standing_right_texture.flip_left_right()

        # Create the sprite
        player = WalkingSprite(
            center_x=game.PLAYER_START_X, center_y=game.PLAYER_START_Y
        )

        # Add the proper textures
        player.stand_right_texture = standing_right_texture
        player.stand_left_texture = standing_left_texture
        player.walk_right_textures = walking_right_textures
        player.walk_left_textures = walking_left_textures
        player.climb_textures = climbing_textures

        # Set the player defaults
        player.lives = game.PLAYER_LIVES

        # Set the initial texture
        player.texture = standing_right_texture

        return player

    def on_key_press(self, key: int, modifiers: int) -> None:
        """Arguments:
        key -- Which key was pressed
        modifiers -- Which modifiers were down at the time
        """

        # Check for player left or right movement
        if key in [arcade.key.LEFT, arcade.key.J]:
            if self.view_mode:
                self.view_left -= 20
            else:
                self.player.change_x = -game.PLAYER_MOVE_SPEED
        elif key in [arcade.key.RIGHT, arcade.key.L]:
            if self.view_mode:
                self.view_left += 20
            else:
                self.player.change_x = game.PLAYER_MOVE_SPEED

        # Check if player can climb up or down
        elif key in [arcade.key.UP, arcade.key.I]:
            if self.view_mode:
                self.view_bottom += 20
            elif self.physics_engine.is_on_ladder():
                self.player.change_y = game.PLAYER_MOVE_SPEED
        elif key in [arcade.key.DOWN, arcade.key.K]:
            if self.view_mode:
                self.view_bottom -= 20
            elif self.physics_engine.is_on_ladder():
                self.player.change_y = -game.PLAYER_MOVE_SPEED

        # Check if player can jump
        elif key == arcade.key.SPACE:
            if self.physics_engine.can_jump():
                self.player.change_y = game.PLAYER_JUMP_SPEED
                # Play the jump sound
                arcade.play_sound(self.jump_sound)

        # Did the user want to pause?
        elif key == arcade.key.ESCAPE:
            # Pass the current view to preserve this view's state
            pause = PauseView(self)
            self.window.show_view(pause)

        # Shortcut to end the game
        elif key == arcade.key.Q:
            # Show the game over screen
            gameover = GameOverView(self)
            self.window.show_view(gameover)

        elif key == arcade.key.V:
            # Toggle view mode
            self.view_mode = not self.view_mode

            # Either save or restore the old view parameters
            if self.view_mode:
                # Just turned it on, save the view parameters
                self.save_view_bottom = self.view_bottom
                self.save_view_left = self.view_left
            else:
                self.view_bottom = self.save_view_bottom
                self.view_left = self.save_view_left

    def on_key_release(self, key: int, modifiers: int) -> None:
        """Arguments:
        key -- The key which was released
        modifiers -- Which modifiers were down at the time
        """

        # Check for player left or right movement
        if key in [
            arcade.key.LEFT,
            arcade.key.J,
            arcade.key.RIGHT,
            arcade.key.L,
        ]:
            self.player.change_x = 0

        # Check if player can climb up or down
        elif key in [
            arcade.key.UP,
            arcade.key.I,
            arcade.key.DOWN,
            arcade.key.K,
        ]:
            if self.physics_engine.is_on_ladder():
                self.player.change_y = 0

    def scroll_camera(self) -> None:
        """Scrolls the camera when the player gets close to the edges"""
        # Scroll left
        # Find the current left boundary
        left_boundary = self.view_left + game.LEFT_CAMERA_MARGIN

        # Are we to the left of this boundary? Then we should scroll left.
        if self.player.left < left_boundary:
            self.view_left -= left_boundary - self.player.left
            # But don't scroll past the left edge of the map
            if self.view_left < 0:
                self.view_left = 0

        # Scroll right
        # Find the current right boundary
        right_boundary = (
            self.view_left + game.SCREEN_WIDTH - game.RIGHT_CAMERA_MARGIN
        )

        # Are we to the right of this boundary? Then we should scroll right.
        if self.player.right > right_boundary:
            self.view_left += self.player.right - right_boundary
            # Don't scroll past the right edge of the map
            if self.view_left > self.map_width - game.SCREEN_WIDTH:
                self.view_left = self.map_width - game.SCREEN_WIDTH

        # Scroll up
        top_boundary = (
            self.view_bottom + game.SCREEN_HEIGHT - game.TOP_CAMERA_MARGIN
        )
        if self.player.top > top_boundary:
            self.view_bottom += self.player.top - top_boundary

        # Scroll down
        bottom_boundary = self.view_bottom + game.BOTTOM_CAMERA_MARGIN
        if self.player.bottom < bottom_boundary:
            self.view_bottom -= bottom_boundary - self.player.bottom

        # Only scroll to integers. Otherwise we end up with pixels that
        # don't line up on the screen.
        self.view_bottom = int(self.view_bottom)
        self.view_left = int(self.view_left)

        # Do the scrolling
        self.camera.bottom_left = (self.view_left, self.view_bottom)

    def on_update(self, delta_time: float) -> None:
        """Updates the position of all screen objects

        Arguments:
            delta_time -- How much time since the last call
        """

        # Are we in view mode? If so, update nothing, but skew the view
        if self.view_mode:
            self.camera.bottom_left = (self.view_left, self.view_bottom)
            return

        # First, check for controller movement
        if self.controller:
            # Check if we're in the dead zone
            if abs(self.controller.leftx) > game.DEAD_ZONE:
                self.player.change_x = (
                    self.controller.leftx * game.PLAYER_MOVE_SPEED
                )
            else:
                self.player.change_x = 0

            # Pushing the stick up gives a negative value, so flip the sign
            if self.physics_engine.is_on_ladder():
                if abs(self.controller.lefty) > game.DEAD_ZONE:
                    self.player.change_y = (
                        -self.controller.lefty * game.PLAYER_MOVE_SPEED
                    )
                else:
                    self.player.change_y = 0

            # Did the user press the jump button?
            if self.controller.a:
                if self.physics_engine.can_jump():
                    self.player.change_y = game.PLAYER_JUMP_SPEED
                    # Play the jump sound
                    arcade.play_sound(self.jump_sound)

        # Update the player animation
        self.player.update_animation(delta_time)

        # Update the animations for our map objects as well
        self.background.update_animation(delta_time)

        # Are there enemies? Update them as well
        self.enemies.update_animation(delta_time)
        for enemy in self.enemies:
            enemy.center_x += enemy.change_x
            walls_hit = arcade.check_for_collision_with_list(
                sprite=enemy, sprite_list=self.walls
            )
            if walls_hit:
                enemy.change_x *= -1

        # Update player movement based on the physics engine
        self.physics_engine.update()

        # Restrict user movement so they can't walk off screen
        if self.player.left < 0:
            self.player.left = 0

        # Update the synchronized platforms
        for synch_group in self.synchronized_groups.values():
            # Check if any platform in the group hit a boundary
            reverse = False
            for sprite in synch_group:
                if sprite.boundary_left is not None:
                    if sprite.left <= sprite.boundary_left:
                        reverse = True
                if sprite.boundary_right is not None:
                    if sprite.right >= sprite.boundary_right:
                        reverse = True

            # If so, reverse the whole group
            if reverse:
                for sprite in synch_group:
                    sprite.change_x *= -1

        # Check if we've picked up a coin
        coins_hit = arcade.check_for_collision_with_list(
            sprite=self.player, sprite_list=self.coins
        )

        for coin in coins_hit:
            # Add the coin score to our score
            self.score += int(coin.properties["point_value"])

            # Play the coin sound
            arcade.play_sound(self.coin_sound)

            # Remove the coin
            coin.remove_from_sprite_lists()

            # Show the new score
            self.score_shadow.text = f"Score: {self.score}"
            self.score_text.text = f"Score: {self.score}"

        # Has Roz collided with an enemy?
        enemies_hit = arcade.check_for_collision_with_list(
            sprite=self.player, sprite_list=self.enemies
        )

        if enemies_hit:
            # Take away a life, and end the game if there are none left
            self.player.lives -= 1
            if self.player.lives <= 0:
                game_over = GameOverView(self)
                self.window.show_view(game_over)
            else:
                self.setup()

        # Now check if we're at the ending goal
        goals_hit = arcade.check_for_collision_with_list(
            sprite=self.player, sprite_list=self.goals
        )

        if goals_hit:
            # Show the victory screen, which plays the victory sound
            victory_view = VictoryView(self, self.victory_sound)
            self.window.show_view(victory_view)

        # Set the camera, scrolling if necessary
        self.scroll_camera()

    def on_draw(self) -> None:
        self.clear()

        # Draw the game world through the scrolling camera
        self.camera.use()

        # Draw all the sprites
        self.background.draw()
        self.walls.draw()
        self.coins.draw()
        self.goals.draw()
        self.ladders.draw()
        self.moving_platforms.draw()
        self.enemies.draw()
        arcade.draw_sprite(self.player)

        # Draw the score on top of everything, fixed to the window
        self.gui_camera.use()
        self.score_shadow.draw()
        self.score_text.draw()


if __name__ == "__main__":
    window = arcade.Window(
        width=game.SCREEN_WIDTH,
        height=game.SCREEN_HEIGHT,
        title=game.SCREEN_TITLE,
    )
    title_view = TitleView()
    window.show_view(title_view)
    arcade.run()
