"""
Game Manager - Main game loop and state management
"""
import pygame
from config import WindowConfig


class GameManager:
    """Manages the main game loop and state machine"""

    def __init__(self):
        """Initialize the game manager"""
        pygame.init()

        # Create display
        if WindowConfig.FULLSCREEN:
            self.screen = pygame.display.set_mode(
                (WindowConfig.WIDTH, WindowConfig.HEIGHT),
                pygame.FULLSCREEN
            )
        else:
            self.screen = pygame.display.set_mode(
                (WindowConfig.WIDTH, WindowConfig.HEIGHT)
            )

        pygame.display.set_caption(WindowConfig.TITLE)

        # Clock for FPS control
        self.clock = pygame.time.Clock()

        # Game state
        self.running = True
        self.dt = 0  # Delta time in seconds

        # State stack (for pause overlay)
        self.state_stack = []

        # Start with menu state
        from game.states.menu_state import MenuState
        self.change_state(MenuState(self))

    def push_state(self, state):
        """
        Push a new state onto the stack (for overlays like pause)

        Args:
            state: BaseState instance
        """
        state.enter()
        self.state_stack.append(state)

    def pop_state(self):
        """Pop the top state from the stack"""
        if len(self.state_stack) > 1:
            old_state = self.state_stack.pop()
            old_state.exit()

    def change_state(self, new_state):
        """
        Replace current state with a new state

        Args:
            new_state: BaseState instance
        """
        # Exit all states
        for state in self.state_stack:
            state.exit()

        # Clear stack and add new state
        self.state_stack = []
        new_state.enter()
        self.state_stack.append(new_state)

    def get_current_state(self):
        """Get the currently active state"""
        if self.state_stack:
            return self.state_stack[-1]
        return None

    def handle_events(self):
        """Process input events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False

            # Pass event to current state
            current_state = self.get_current_state()
            if current_state:
                current_state.handle_event(event)

    def update(self):
        """Update game logic"""
        current_state = self.get_current_state()
        if current_state:
            current_state.update(self.dt)

    def draw(self):
        """Render the game"""
        # Draw all states in stack (for pause overlay)
        for i, state in enumerate(self.state_stack):
            if i == 0 or i == len(self.state_stack) - 1:
                # Draw bottom state and top state
                state.draw(self.screen)

        # Update display
        pygame.display.flip()

    def run(self):
        """Main game loop"""
        while self.running:
            # Calculate delta time
            self.dt = self.clock.tick(WindowConfig.FPS) / 1000.0

            # Game loop steps
            self.handle_events()
            self.update()
            self.draw()

        # Cleanup
        pygame.quit()
