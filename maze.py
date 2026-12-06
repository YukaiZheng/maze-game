#走迷宮
import pygame
import random
pygame.init()
pygame.key.set_repeat(200, 100)

# ===== 三張迷宮地圖（1 是牆，0 是路 AI 產生） =====
map1 = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1],
    [1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1],
    [1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 2, 1],
    [1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 2, 1],
    [1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

map2 = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 2, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1],
    [1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]

map3 = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 1, 2, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 2, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1],
    [1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 2, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1],
    [1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]


maps = [map1, map2, map3]
key_positions = [(15, 7), (11, 5), (15, 13)]

idx = random.randrange(len(maps))
maze = maps[idx]
key_row, key_col = key_positions[idx]
has_key = False
paused = False
pause_start_ticks = 0
game_state = "menu"
MENU_OPTIONS = ["開始遊戲", "歷史紀錄", "設定", "離開遊戲"]
menu_index = 0
SETTINGS_OPTIONS = ["視野範圍", "倒數秒數", "返回"]
settings_index = 0
history_records = []
vision_radius = 3
time_limit = 120
elapsed_time = 0
elapsed = 0
start_ticks = pygame.time.get_ticks()

TILE = 30
screen = pygame.display.set_mode((len(maze[0]) * TILE, len(maze) * TILE))

# ===== 【AI 產生】顯示文字小工具 =====

# 用 Windows 內建的中文字型「微軟正黑體」，找不到就用 pygame 預設字型（預設字型不能顯示中文）
FONT = pygame.font.SysFont("microsoftjhenghei", 24)
BIG_FONT = pygame.font.SysFont("microsoftjhenghei", 48)


def draw_text(text, x, y, color=(255, 255, 255), big=False):
    font = BIG_FONT if big else FONT
    image = font.render(str(text), True, color)
    screen.blit(image, (x, y))


WALL_COLOR = (60, 60, 60)
PATH_COLOR = (230, 230, 230)
EXIT_COLOR = (0, 200, 0)
KEY_COLOR = (240, 190, 0)
TRAP_COLOR = (180, 40, 180)
VISITED_COLOR = (185, 205, 235)
PLAYER_COLOR = (220, 50, 50)
FOG_COLOR = (0, 0, 0)

exit_row = 19
exit_col = 19

player_row = 1
player_col = 1
visited = {(player_row, player_col)}


def draw_maze():
    for row in range(len(maze)):
        for col in range(len(maze[row])):
            color = WALL_COLOR if maze[row][col] == 1 else PATH_COLOR
            if (row, col) in visited:
                color = VISITED_COLOR
            if maze[row][col] == 2:
                color = TRAP_COLOR
            if row == exit_row and col == exit_col:
                color = EXIT_COLOR
            if not has_key and row == key_row and col == key_col:
                color = KEY_COLOR
            pygame.draw.rect(screen, color, (col * TILE, row * TILE, TILE, TILE))
            if abs(row - player_row) > vision_radius or abs(col - player_col) > vision_radius:
                pygame.draw.rect(screen, FOG_COLOR, (col * TILE, row * TILE, TILE, TILE))


def draw_player():
    center_x = player_col * TILE + TILE // 2
    center_y = player_row * TILE + TILE // 2
    radius = TILE // 3
    pygame.draw.circle(screen, PLAYER_COLOR, (center_x, center_y), radius)


def move_player(d_row, d_col):
    global player_row, player_col, has_key, game_state
    if game_state != "playing":
        return
    new_row = player_row + d_row
    new_col = player_col + d_col
    if 0 <= new_row < len(maze) and 0 <= new_col < len(maze[0]):
        if maze[new_row][new_col] in (0, 2):
            player_row = new_row
            player_col = new_col
            if maze[player_row][player_col] == 2:
                player_row = 1
                player_col = 1
                print("踩到陷阱，回到起點！")
                return
            visited.add((player_row, player_col))
            if not has_key and player_row == key_row and player_col == key_col:
                has_key = True
                print("拿到鑰匙了！")
            if player_row == exit_row and player_col == exit_col:
                if has_key:
                    game_state = "win"
                    save_history("win", elapsed)
                    print("過關")
                else:
                    print("未獲得鑰匙，請先找到鑰匙！")


def save_history(result, seconds):
    with open("history.txt", "a", encoding="utf-8") as f:
        f.write(f"{result},{seconds}\n")


def load_history():
    records = []
    try:
        with open("history.txt", "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) == 2:
                    result, sec = parts[0], int(parts[1])
                    records.append((result, sec))
    except FileNotFoundError:
        pass
    return records


def get_fastest_win_time(records):
    win_times = [sec for result, sec in records if result == "win"]
    return min(win_times) if win_times else None


def start_new_game():
    global maze, key_row, key_col, player_row, player_col
    global has_key, visited, paused, pause_start_ticks
    global elapsed_time, elapsed, start_ticks, game_state

    idx = random.randrange(len(maps))
    maze = maps[idx]
    key_row, key_col = key_positions[idx]
    player_row = 1
    player_col = 1
    has_key = False
    visited = {(player_row, player_col)}
    paused = False
    pause_start_ticks = 0
    elapsed_time = 0
    elapsed = 0
    start_ticks = pygame.time.get_ticks()
    game_state = "playing"


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if game_state == "menu":
                if event.key == pygame.K_w:
                    menu_index = max(0, menu_index - 1)
                elif event.key == pygame.K_s:
                    menu_index = min(len(MENU_OPTIONS) - 1, menu_index + 1)
                elif event.key == pygame.K_RETURN:
                    selected = MENU_OPTIONS[menu_index]
                    if selected == "開始遊戲":
                        start_new_game()
                    elif selected == "歷史紀錄":
                        history_records = load_history()
                        game_state = "history"
                    elif selected == "設定":
                        settings_index = 0
                        game_state = "settings"
                    elif selected == "離開遊戲":
                        running = False
            elif game_state == "history":
                if event.key == pygame.K_RETURN:
                    game_state = "menu"
            elif game_state == "settings":
                if event.key == pygame.K_w:
                    settings_index = max(0, settings_index - 1)
                elif event.key == pygame.K_s:
                    settings_index = min(len(SETTINGS_OPTIONS) - 1, settings_index + 1)
                elif event.key == pygame.K_a:
                    if settings_index == 0:
                        vision_radius = max(2, vision_radius - 1)
                    elif settings_index == 1:
                        time_limit = max(30, time_limit - 30)
                elif event.key == pygame.K_d:
                    if settings_index == 0:
                        vision_radius = min(6, vision_radius + 1)
                    elif settings_index == 1:
                        time_limit = min(300, time_limit + 30)
                elif event.key == pygame.K_RETURN:
                    if settings_index == 2:
                        game_state = "menu"
            elif game_state == "playing":
                if event.key == pygame.K_p:
                    if not paused:
                        paused = True
                        pause_start_ticks = pygame.time.get_ticks()
                    else:
                        paused = False
                        start_ticks += pygame.time.get_ticks() - pause_start_ticks
                elif not paused:
                    if event.key == pygame.K_w:
                        move_player(-1, 0)
                    elif event.key == pygame.K_s:
                        move_player(1, 0)
                    elif event.key == pygame.K_a:
                        move_player(0, -1)
                    elif event.key == pygame.K_d:
                        move_player(0, 1)
            elif game_state in ("win", "lose"):
                if event.key == pygame.K_RETURN:
                    menu_index = 0
                    game_state = "menu"

    if game_state == "menu":
        screen.fill((25, 30, 45))
        draw_text("迷宮大冒險", 120, 90, (255, 230, 120), big=True)
        for i, option in enumerate(MENU_OPTIONS):
            color = (255, 220, 80) if i == menu_index else (200, 200, 210)
            prefix = "▶ " if i == menu_index else "  "
            draw_text(f"{prefix}{option}", 140, 180 + i * 48, color)
    elif game_state == "settings":
        screen.fill((25, 30, 45))
        draw_text("設定", 120, 90, (255, 230, 120), big=True)
        for i, option in enumerate(SETTINGS_OPTIONS):
            color = (255, 220, 80) if i == settings_index else (200, 200, 210)
            prefix = "▶ " if i == settings_index else "  "
            if i == 0:
                label = f"{prefix}{option}：{vision_radius}"
            elif i == 1:
                label = f"{prefix}{option}：{time_limit}"
            else:
                label = f"{prefix}{option}"
            draw_text(label, 140, 180 + i * 48, color)
    elif game_state == "history":
        screen.fill((25, 30, 45))

        draw_text("歷史紀錄", 80, 50, (255, 230, 120), big=True)

        fastest = get_fastest_win_time(history_records)
        fastest_text = f"最快過關：{fastest} 秒" if fastest is not None else "最快過關：還沒有過關紀錄"
        draw_text(fastest_text, 80, 140, (255, 255, 255))

        recent = history_records[-5:]
        if not recent:
            draw_text("還沒有過關紀錄", 80, 190, (255, 255, 255))
        else:
            for i, (res, sec) in enumerate(reversed(recent)):
                label = "過關" if res == "win" else "時間到"
                draw_text(f"第 {i + 1} 筆：{label}（{sec} 秒）", 80, 190 + i * 36, (255, 255, 255))

        draw_text("按 Enter 返回主選單", 80, 400, (255, 255, 255))
    else:
        if game_state == "playing":
            current_ticks = pause_start_ticks if paused else pygame.time.get_ticks()
            elapsed = (current_ticks - start_ticks) // 1000
            remaining = time_limit - elapsed
            if not paused and remaining <= 0:
                game_state = "lose"
                elapsed_time = elapsed
                save_history("lose", elapsed_time)
        else:
            remaining = max(0, time_limit - elapsed_time)

        if game_state == "win" and elapsed_time == 0:
            elapsed_time = elapsed

        draw_maze()
        draw_player()
        draw_text(f"剩餘時間: {max(0, remaining)} 秒", 10, 10, (255, 230, 0))
        if paused and game_state == "playing":
            draw_text("暫停中", 10, 42, (255, 100, 100))

        if game_state == "win":
            draw_text("過關！", 120, 150, (100, 255, 120), big=True)
            draw_text(f"花了 {elapsed_time} 秒", 120, 220, (255, 255, 255))
            draw_text("按 Enter 回到選單", 120, 260, (200, 220, 255))
        elif game_state == "lose":
            draw_text("時間到，失敗！", 120, 150, (255, 100, 100), big=True)
            draw_text(f"花了 {elapsed_time} 秒", 120, 220, (255, 255, 255))
            draw_text("按 Enter 回到選單", 120, 260, (200, 220, 255))

    pygame.display.flip()

pygame.quit()
