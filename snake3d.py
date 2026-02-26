import pygame
import random

# Inicializar o Pygame
pygame.init()

# Configurações da tela
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Jogo da Cobra 3D")

# Cores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Configurações do jogo
clock = pygame.time.Clock()
# Ajustei o FPS de 60 para 10. A cobra a 60 FPS ficaria incrivelmente rápida sem um `delta_time`.
FPS = 10 
GRID_SIZE = 20
GRID_WIDTH = WIDTH // GRID_SIZE
GRID_HEIGHT = HEIGHT // GRID_SIZE
FONT = pygame.font.SysFont('Arial', 20)

def draw_3d_cube(surface, x, y, width, height, depth, color):
    """
    Desenha um cubo pseudo-3D.
    Refizemos a lógica de polígonos para realmente desenhar faces superior
    e laterais, criando um efeito de profundidade (isométrico simples).
    """
    scale = 5
    depth_offset = depth * scale
    
    # Cores escurecidas para simular sombra/iluminação nas faces
    color_top = (max(0, color[0]-30), max(0, color[1]-30), max(0, color[2]-30))
    color_side = (max(0, color[0]-60), max(0, color[1]-60), max(0, color[2]-60))
    
    # Pontos da face frontal
    f_tl = (x, y)                         # Top-Left
    f_tr = (x + width, y)                 # Top-Right
    f_br = (x + width, y + height)        # Bottom-Right
    f_bl = (x, y + height)                # Bottom-Left
    
    # Pontos da face traseira (deslocada para cima e para a esquerda)
    b_tl = (x - depth_offset, y - depth_offset)
    b_tr = (x + width - depth_offset, y - depth_offset)
    b_bl = (x - depth_offset, y + height - depth_offset)
    
    # Desenhar Face Superior
    pygame.draw.polygon(surface, color_top, [f_tl, f_tr, b_tr, b_tl])
    pygame.draw.polygon(surface, BLACK, [f_tl, f_tr, b_tr, b_tl], 1)
    
    # Desenhar Face Lateral Esquerda
    pygame.draw.polygon(surface, color_side, [f_tl, f_bl, b_bl, b_tl])
    pygame.draw.polygon(surface, BLACK, [f_tl, f_bl, b_bl, b_tl], 1)
    
    # Desenhar Face Frontal
    rect = pygame.Rect(x, y, width, height)
    pygame.draw.rect(surface, color, rect)
    pygame.draw.rect(surface, BLACK, rect, 1)

class Snake:
    def __init__(self):
        self.positions = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = (1, 0)
        self.grow = False
        
    def move(self):
        head_x, head_y = self.positions[0]
        dir_x, dir_y = self.direction
        new_head = ((head_x + dir_x) % GRID_WIDTH, (head_y + dir_y) % GRID_HEIGHT)
        
        if not self.grow:
            self.positions.pop()
        else:
            self.grow = False
            
        self.positions.insert(0, new_head)
    
    def grow_snake(self):
        self.grow = True
    
    def change_direction(self, new_direction):
        # Corrigido: Multiplicar por -1 para evitar que a cobra ande na direção oposta instantaneamente.
        if (new_direction[0] * -1, new_direction[1] * -1) != self.direction:
            self.direction = new_direction
    
    def check_collision(self):
        return self.positions[0] in self.positions[1:]
    
    def draw(self, surface):
        # Desenhando em ordem reversa para o efeito 3D (a cauda fica atrás da cabeça visualmente)
        for i, (gx, gy) in reversed(list(enumerate(self.positions))):
            color = GREEN if i == 0 else BLUE
            x = gx * GRID_SIZE
            y = gy * GRID_SIZE
            draw_3d_cube(surface, x, y, GRID_SIZE, GRID_SIZE, 1, color)

class Food:
    def __init__(self):
        self.position = (0, 0)
        self.spawn()
    
    def spawn(self):
        self.position = (
            random.randint(1, GRID_WIDTH - 2),
            random.randint(1, GRID_HEIGHT - 2)
        )
    
    def draw(self, surface):
        x = self.position[0] * GRID_SIZE
        y = self.position[1] * GRID_SIZE
        draw_3d_cube(surface, x, y, GRID_SIZE, GRID_SIZE, 1, RED)

def draw_grid(surface):
    # Clareando a grade para não poluir tanto o cenário 3D
    for y in range(0, HEIGHT, GRID_SIZE):
        for x in range(0, WIDTH, GRID_SIZE):
            rect = pygame.Rect(x, y, GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(surface, (230, 230, 230), rect, 1)

def main():
    snake = Snake()
    food = Food()
    score = 0
    game_over = False
    
    while not game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    snake.change_direction((0, -1))
                elif event.key == pygame.K_DOWN:
                    snake.change_direction((0, 1))
                elif event.key == pygame.K_LEFT:
                    snake.change_direction((-1, 0))
                elif event.key == pygame.K_RIGHT:
                    snake.change_direction((1, 0))
        
        if not game_over:
            snake.move()
            
            # Verificar colisão com comida
            if snake.positions[0] == food.position:
                snake.grow_snake()
                food.spawn()
                score += 10
            
            # Verificar colisão com si mesmo
            if snake.check_collision():
                game_over = True
        
        screen.fill(WHITE)
        draw_grid(screen)
        food.draw(screen)
        snake.draw(screen)
        
        # Exibir pontuação (com um fundo branco sutil para legibilidade)
        score_text = FONT.render(f'Score: {score}', True, BLACK)
        pygame.draw.rect(screen, WHITE, (8, 8, score_text.get_width() + 4, score_text.get_height() + 4))
        screen.blit(score_text, (10, 10))
        
        pygame.display.update()
        clock.tick(FPS)
    
    # Game Over Menu
    game_over_text = FONT.render('Game Over! Pressione R para reiniciar.', True, RED)
    bg_rect = game_over_text.get_rect(center=(WIDTH//2, HEIGHT//2))
    
    # Caixa branca em volta do texto de game over
    pygame.draw.rect(screen, WHITE, bg_rect.inflate(40, 40))
    pygame.draw.rect(screen, BLACK, bg_rect.inflate(40, 40), 2)
    screen.blit(game_over_text, bg_rect)
    pygame.display.update()
    
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                waiting = False
                main()

if __name__ == "__main__":
    main()
