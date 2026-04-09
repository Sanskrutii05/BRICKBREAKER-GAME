import pygame

# Initialize Pygame
pygame.init()

# Game Constants
WIDTH, HEIGHT = 600, 800
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BRICK_COLOR = (200, 100, 50)
BRICK_ROWS = 5
BRICK_COLS = 10
PADDLE_WIDTH = 100
PADDLE_HEIGHT = 10
BALL_RADIUS = 10

# Screen setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Brick Breaker")

# Font setup
font = pygame.font.Font(None, 36)

# Game variables
user_name = ""
input_active = True
start_game = False
paused = False
ball_speed = [4, -4]
paddle_speed = 6
bricks = []
score = 0
game_over = False

# Paddle and ball setup
paddle = pygame.Rect(WIDTH // 2 - PADDLE_WIDTH // 2, HEIGHT - 50, PADDLE_WIDTH, PADDLE_HEIGHT)
ball = pygame.Rect(WIDTH // 2 - BALL_RADIUS, HEIGHT // 2 - BALL_RADIUS, BALL_RADIUS * 2, BALL_RADIUS * 2)

def create_bricks():
    """Create bricks for the game."""
    brick_width = WIDTH // BRICK_COLS
    brick_height = 20
    for row in range(BRICK_ROWS):
        for col in range(BRICK_COLS):
            bricks.append(pygame.Rect(col * brick_width, row * brick_height, brick_width, brick_height))

def draw():
    """Draw game elements on the screen."""
    screen.fill(WHITE)  # Changed background color to white
    pygame.draw.rect(screen, BLUE, paddle)
    pygame.draw.ellipse(screen, RED, ball)
    for brick in bricks:
        pygame.draw.rect(screen, BRICK_COLOR, brick)

    # Display score
    score_text = font.render(f'Score: {score}', True, BLACK)  # Changed text color to black
    screen.blit(score_text, (20, 20))

    # Display Game Over message
    if game_over:
        if not bricks:
            game_over_text = font.render('Game Over, You Win!', True, BLACK)  # Changed text color to black
        else:
            game_over_text = font.render('Game Over, You Lost!', True, BLACK)  # Changed text color to black
        screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 20))
        score_display = font.render(f'Final Score: {score}', True, BLACK)  # Changed text color to black
        screen.blit(score_display, (WIDTH // 2 - score_display.get_width() // 2, HEIGHT // 2 + 20))
        restart_exit_text = font.render('Press R to Restart or Esc to Exit', True, BLACK)  # Changed text color to black
        screen.blit(restart_exit_text, (WIDTH // 2 - restart_exit_text.get_width() // 2, HEIGHT // 2 + 60))

    # Display pause message
    if paused:
        pause_text = font.render('Game Paused! Press SPACE to Resume', True, BLACK)  # Changed text color to black
        screen.blit(pause_text, (WIDTH // 2 - pause_text.get_width() // 2, HEIGHT // 2 - 60))

    pygame.display.flip()

def draw_name_input():
    """Draw the name input screen."""
    screen.fill(WHITE)  # Changed background color to white
    input_text = font.render(f'Enter your name: {user_name}', True, BLACK)  # Changed text color to black
    screen.blit(input_text, (WIDTH // 2 - input_text.get_width() // 2, HEIGHT // 2 - 20))
    pygame.display.flip()

def draw_start_screen():
    """Draw the start screen."""
    screen.fill(WHITE)  # Changed background color to white
    welcome_text = font.render(f'Welcome, {user_name}!', True, BLACK)  # Changed text color to black
    start_text = font.render('Press Enter to Start', True, BLACK)  # Changed text color to black
    screen.blit(welcome_text, (WIDTH // 2 - welcome_text.get_width() // 2, HEIGHT // 2 - 60))
    screen.blit(start_text, (WIDTH // 2 - start_text.get_width() // 2, HEIGHT // 2))
    pygame.display.flip()

def reset_game():
    """Reset game variables to restart the game."""
    global ball, score, bricks, game_over
    ball.x, ball.y = WIDTH // 2 - BALL_RADIUS, HEIGHT // 2 - BALL_RADIUS
    ball_speed[1] = -4
    score = 0
    bricks.clear()
    create_bricks()
    game_over = False

# Create initial bricks
create_bricks()

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif input_active and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN and user_name.strip():
                input_active = False
            elif event.key == pygame.K_BACKSPACE:
                user_name = user_name[:-1]
            else:
                user_name += event.unicode
        elif not input_active and not start_game and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                start_game = True
        elif game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                reset_game()
            elif event.key == pygame.K_ESCAPE:
                running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                paused = not paused  # Toggle pause state

    if input_active:
        draw_name_input()
    elif not start_game:
        draw_start_screen()
    else:
        if not paused:  # Only update game state if not paused
            # Move paddle
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] and paddle.left > 0:
                paddle.move_ip(-paddle_speed, 0)
            if keys[pygame.K_RIGHT] and paddle.right < WIDTH:
                paddle.move_ip(paddle_speed, 0)

            # Move ball if game is not over
            if not game_over:
                ball.move_ip(ball_speed)
                if ball.left <= 0 or ball.right >= WIDTH:
                    ball_speed[0] = -ball_speed[0]
                if ball.top <= 0:
                    ball_speed[1] = -ball_speed[1]
                if ball.colliderect(paddle):
                    ball_speed[1] = -ball_speed[1]

                # Ball collision with bricks
                for brick in bricks[:]:
                    if ball.colliderect(brick):
                        ball_speed[1] = -ball_speed[1]
                        bricks.remove(brick)
                        score += 1
                        break

                # Check if all bricks are broken
                if not bricks and not game_over:
                    game_over = True
                    draw()  # Draw the final state to show the win message immediately

                # Ball out of bounds
                if ball.bottom >= HEIGHT:
                    game_over = True

        # Draw everything
        draw()
        pygame.time.delay(10)

pygame.quit()