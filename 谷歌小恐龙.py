"""
谷歌小恐龙游戏 - Chrome Dino Game Clone
使用方向键上或空格键跳跃，躲避仙人掌障碍物
"""

import pygame
import random
import sys

# 初始化 Pygame
pygame.init()

# 游戏常量
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 400
FPS = 60

# 颜色定义（像素风格）
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (83, 83, 83)
LIGHT_GRAY = (175, 175, 175)

# 设置屏幕
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("谷歌小恐龙 - Chrome Dino Game")
clock = pygame.time.Clock()


class Dino:
    """恐龙类"""
    def __init__(self):
        self.x = 80
        self.y = SCREEN_HEIGHT - 100
        self.width = 44
        self.height = 48
        self.is_jumping = False
        self.jump_vel = 15  # 增加跳跃速度，让恐龙跳得更高
        self.gravity = 0.8
        self.vel_y = 0
        self.run_count = 0
        self.color = DARK_GRAY
        
    def jump(self):
        """跳跃"""
        if not self.is_jumping:
            self.is_jumping = True
            self.vel_y = -self.jump_vel
    
    def update(self):
        """更新恐龙状态"""
        # 处理跳跃物理
        if self.is_jumping:
            self.vel_y += self.gravity
            self.y += self.vel_y
            
            # 检查是否落地
            ground_y = SCREEN_HEIGHT - 100
            if self.y >= ground_y:
                self.y = ground_y
                self.is_jumping = False
                self.vel_y = 0
        
        # 更新跑步动画计数器
        self.run_count = (self.run_count + 1) % 10
    
    def draw(self, screen):
        """绘制恐龙（像素风格）"""
        # 身体（主躯干）
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
        
        # 头部
        pygame.draw.rect(screen, self.color, (self.x + 20, self.y - 20, 30, 25))
        
        # 眼睛
        pygame.draw.rect(screen, WHITE, (self.x + 38, self.y - 15, 8, 8))
        pygame.draw.rect(screen, BLACK, (self.x + 42, self.y - 13, 4, 4))
        
        # 腿部（跑步动画）
        if self.is_jumping:
            # 跳跃时腿部收起
            pygame.draw.rect(screen, self.color, (self.x + 10, self.y + 40, 8, 12))
            pygame.draw.rect(screen, self.color, (self.x + 26, self.y + 40, 8, 12))
        else:
            # 跑步动画
            if self.run_count < 5:
                pygame.draw.rect(screen, self.color, (self.x + 5, self.y + 48, 10, 12))
                pygame.draw.rect(screen, self.color, (self.x + 25, self.y + 48, 10, 12))
            else:
                pygame.draw.rect(screen, self.color, (self.x + 10, self.y + 48, 10, 12))
                pygame.draw.rect(screen, self.color, (self.x + 20, self.y + 48, 10, 12))
        
        # 尾巴
        pygame.draw.rect(screen, self.color, (self.x - 15, self.y + 10, 20, 12))
        
        # 小手臂
        pygame.draw.rect(screen, self.color, (self.x + 30, self.y + 15, 8, 12))
    
    def get_rect(self):
        """获取碰撞矩形"""
        return pygame.Rect(self.x, self.y, self.width, self.height)


class Cactus:
    """仙人掌障碍物类"""
    def __init__(self, x=None):
        self.x = x if x else SCREEN_WIDTH + random.randint(100, 300)
        self.y = SCREEN_HEIGHT - 100
        # 随机生成不同大小的仙人掌
        self.type = random.choice(['small', 'large', 'group'])
        if self.type == 'small':
            self.width = 20
            self.height = 40
        elif self.type == 'large':
            self.width = 25
            self.height = 55
        else:  # group
            self.width = 50
            self.height = 45
        self.color = DARK_GRAY
    
    def update(self, game_speed):
        """更新仙人掌位置"""
        self.x -= game_speed
    
    def draw(self, screen):
        """绘制仙人掌"""
        if self.type == 'small':
            # 小仙人掌
            pygame.draw.rect(screen, self.color, (self.x, self.y - self.height + 48, self.width, self.height))
            # 刺
            pygame.draw.rect(screen, self.color, (self.x - 5, self.y - self.height + 58, 5, 3))
            pygame.draw.rect(screen, self.color, (self.x + self.width, self.y - self.height + 55, 5, 3))
        elif self.type == 'large':
            # 大仙人掌
            pygame.draw.rect(screen, self.color, (self.x, self.y - self.height + 48, self.width, self.height))
            pygame.draw.rect(screen, self.color, (self.x - 8, self.y - self.height + 65, 8, 4))
            pygame.draw.rect(screen, self.color, (self.x + self.width, self.y - self.height + 60, 8, 4))
        else:
            # 仙人掌群
            pygame.draw.rect(screen, self.color, (self.x, self.y - 35, 15, 35))
            pygame.draw.rect(screen, self.color, (self.x + 17, self.y - 45, 16, 45))
            pygame.draw.rect(screen, self.color, (self.x + 35, self.y - 35, 15, 35))
    
    def get_rect(self):
        """获取碰撞矩形"""
        return pygame.Rect(self.x, self.y - self.height + 48, self.width, self.height)
    
    def off_screen(self):
        """检查是否离开屏幕"""
        return self.x < -self.width


class Cloud:
    """云朵类（装饰）"""
    def __init__(self):
        self.x = SCREEN_WIDTH + random.randint(50, 200)
        self.y = random.randint(50, 150)
        self.width = random.randint(40, 70)
        self.color = LIGHT_GRAY
    
    def update(self, game_speed):
        """更新云朵位置"""
        self.x -= game_speed * 0.3
    
    def draw(self, screen):
        """绘制云朵"""
        pygame.draw.ellipse(screen, self.color, (self.x, self.y, self.width, 25))
        pygame.draw.ellipse(screen, self.color, (self.x + 15, self.y - 10, self.width - 20, 25))
        pygame.draw.ellipse(screen, self.color, (self.x + 30, self.y, self.width - 25, 20))
    
    def off_screen(self):
        """检查是否离开屏幕"""
        return self.x < -self.width


class Ground:
    """地面类"""
    def __init__(self):
        self.y = SCREEN_HEIGHT - 52
        self.x1 = 0
        self.x2 = SCREEN_WIDTH
        self.color = DARK_GRAY
    
    def update(self, game_speed):
        """更新地面位置（滚动效果）"""
        self.x1 -= game_speed
        self.x2 -= game_speed
        
        if self.x1 <= -SCREEN_WIDTH:
            self.x1 = SCREEN_WIDTH
        if self.x2 <= -SCREEN_WIDTH:
            self.x2 = SCREEN_WIDTH
    
    def draw(self, screen):
        """绘制地面"""
        # 主地面线
        pygame.draw.line(screen, self.color, (0, self.y), (SCREEN_WIDTH, self.y), 2)
        
        # 地面纹理（小点）
        for i in range(0, SCREEN_WIDTH, 20):
            pygame.draw.rect(screen, self.color, (self.x1 + i, self.y + 5, 3, 2))
            pygame.draw.rect(screen, self.color, (self.x2 + i, self.y + 5, 3, 2))


class Game:
    """游戏主类"""
    def __init__(self):
        self.dino = Dino()
        self.obstacles = []
        self.clouds = []
        self.ground = Ground()
        self.score = 0
        self.high_score = 0
        self.game_speed = 7
        self.game_over = False
        self.game_started = False
        self.paused = False
        self.font = pygame.font.Font(None, 28)
        self.large_font = pygame.font.Font(None, 48)
        self.obstacle_timer = 0
        self.cloud_timer = 0
    
    def reset(self):
        """重置游戏"""
        self.dino = Dino()
        self.obstacles = []
        self.clouds = []
        self.ground = Ground()
        self.score = 0
        self.game_speed = 7
        self.game_over = False
        self.game_started = True
        self.paused = False
        self.obstacle_timer = 0
        self.cloud_timer = 0
    
    def update(self):
        """更新游戏状态"""
        if self.game_over or not self.game_started or self.paused:
            return
        
        # 更新恐龙
        self.dino.update()
        
        # 更新地面
        self.ground.update(self.game_speed)
        
        # 生成障碍物
        self.obstacle_timer += 1
        if self.obstacle_timer > random.randint(60, 120):
            self.obstacles.append(Cactus())
            self.obstacle_timer = 0
        
        # 生成云朵
        self.cloud_timer += 1
        if self.cloud_timer > random.randint(80, 150):
            self.clouds.append(Cloud())
            self.cloud_timer = 0
        
        # 更新障碍物
        for obstacle in self.obstacles[:]:
            obstacle.update(self.game_speed)
            if obstacle.off_screen():
                self.obstacles.remove(obstacle)
        
        # 更新云朵
        for cloud in self.clouds[:]:
            cloud.update(self.game_speed)
            if cloud.off_screen():
                self.clouds.remove(cloud)
        
        # 碰撞检测
        dino_rect = self.dino.get_rect()
        for obstacle in self.obstacles:
            if dino_rect.colliderect(obstacle.get_rect()):
                self.game_over = True
                if self.score > self.high_score:
                    self.high_score = self.score
        
        # 更新分数
        self.score += 1
        
        # 逐渐增加游戏速度
        if self.score % 500 == 0:
            self.game_speed += 0.5
    
    def draw(self, screen):
        """绘制游戏画面"""
        # 背景
        screen.fill(WHITE)
        
        # 绘制云朵
        for cloud in self.clouds:
            cloud.draw(screen)
        
        # 绘制地面
        self.ground.draw(screen)
        
        # 绘制障碍物
        for obstacle in self.obstacles:
            obstacle.draw(screen)
        
        # 绘制恐龙
        self.dino.draw(screen)
        
        # 绘制分数
        score_text = self.font.render(f"HI {self.high_score:05d}  {self.score:05d}", True, GRAY)
        screen.blit(score_text, (SCREEN_WIDTH - 200, 20))
        
        # 游戏未开始提示
        if not self.game_started:
            hint_text = self.large_font.render("Press SPACE to Start", True, GRAY)
            text_rect = hint_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(hint_text, text_rect)
        
        # 游戏结束画面
        if self.game_over:
            # 半透明遮罩
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(128)
            overlay.fill(WHITE)
            screen.blit(overlay, (0, 0))
            
            # 游戏结束文字
            game_over_text = self.large_font.render("GAME OVER", True, DARK_GRAY)
            text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
            screen.blit(game_over_text, text_rect)
            
            # 重新开始提示
            restart_text = self.font.render("Press SPACE to Restart", True, GRAY)
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
            screen.blit(restart_text, restart_rect)
        
        pygame.display.update()
    
    def handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.game_over or not self.game_started:
                        self.reset()
                    elif not self.paused:
                        self.dino.jump()
                
                if event.key == pygame.K_TAB:
                    if self.game_started and not self.game_over:
                        self.paused = not self.paused
                
                if event.key == pygame.K_ESCAPE:
                    return False
        
        return True
    
    def run(self):
        """运行游戏主循环"""
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw(screen)
            clock.tick(FPS)
        
        pygame.quit()
        sys.exit()


def main():
    """主函数"""
    print("=" * 50)
    print("  谷歌小恐龙游戏 - Chrome Dino Game Clone")
    print("=" * 50)
    print("\n操作说明:")
    print("  - 按空格键或上方向键跳跃")
    print("  - 按空格键或上方向键开始/重新开始游戏")
    print("  - 按ESC键退出游戏")
    print("\n游戏目标:")
    print("  - 躲避仙人掌障碍物")
    print("  - 尽可能获得更高分数")
    print("  - 游戏速度会逐渐加快")
    print("\n" + "=" * 50)
    print("正在启动游戏...")
    print("=" * 50 + "\n")
    
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
