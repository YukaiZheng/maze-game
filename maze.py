#走迷宮

# ===== 匯入套件與初始化 =====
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

# ===== 隨機選一張地圖，並取出對應的鑰匙位置 =====
idx = random.randrange(len(maps))
maze = maps[idx]
key_row, key_col = key_positions[idx]

# ===== 遊戲狀態與設定（game_state 決定現在在哪個畫面） =====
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

# ===== 視窗大小：依地圖格數自動計算 =====
TILE = 30
screen = pygame.display.set_mode((len(maze[0]) * TILE, len(maze) * TILE))

# ===== 【AI 產生】顯示文字小工具 =====

# 依序找電腦裡有的中文字型：Windows 微軟正黑體 → 微軟雅黑 → Mac 蘋方 → Noto → 文泉驛
CHINESE_FONTS = "microsoftjhenghei,microsoftyahei,pingfangtc,notosanscjktc,notosanscjk,wenquanyizenhei"
FONT = pygame.font.SysFont(CHINESE_FONTS, 24)
BIG_FONT = pygame.font.SysFont(CHINESE_FONTS, 48)


def draw_text(text, x, y, color=(255, 255, 255), big=False):
    font = BIG_FONT if big else FONT
    image = font.render(str(text), True, color)
    screen.blit(image, (x, y))


# ===== 【AI 產生】半透明底板：讓文字在迷宮上面也看得清楚 =====
def draw_panel(x, y, w, h):
    panel = pygame.Surface((w, h), pygame.SRCALPHA)
    panel.fill((0, 0, 0, 170))
    screen.blit(panel, (x, y))


# ===== 各種格子的顏色 =====
WALL_COLOR = (60, 60, 60)
PATH_COLOR = (230, 230, 230)
EXIT_COLOR = (0, 200, 0)
KEY_COLOR = (240, 190, 0)
TRAP_COLOR = (180, 40, 180)
VISITED_COLOR = (185, 205, 235)
PLAYER_COLOR = (220, 50, 50)
FOG_COLOR = (0, 0, 0)

# ===== 【AI 產生】圖片：16×16 像素圖放大成一格的大小 =====
def load_image(name):
    image = pygame.image.load("images/" + name + ".png").convert_alpha()
    return pygame.transform.scale(image, (TILE, TILE))


WALL_IMAGE = load_image("wall")
FLOOR_IMAGE = load_image("floor")
PLAYER_IMAGE = load_image("player")
TILE_IMAGES = {
    VISITED_COLOR: load_image("footprint"),
    TRAP_COLOR: load_image("trap"),
    EXIT_COLOR: load_image("exit"),
    KEY_COLOR: load_image("key"),
}

# ===== 【AI 產生】音效：電腦沒有音效裝置時就不播 =====
sound_on = pygame.mixer.get_init() is not None


def load_sound(name):
    if sound_on:
        sound = pygame.mixer.Sound("sounds/" + name + ".wav")
        sound.set_volume(0.15)
        return sound
    return None


def play_sound(sound):
    if sound:
        sound.play()


KEY_SOUND = load_sound("key")
TRAP_SOUND = load_sound("trap")
WIN_SOUND = load_sound("win")
LOSE_SOUND = load_sound("lose")

# ===== 【AI 產生】背景音樂：一直重複播放，音量比音效小 =====
if sound_on:
    pygame.mixer.music.load("sounds/bgm.wav")
    pygame.mixer.music.set_volume(0.12)
    pygame.mixer.music.play(-1)

# ===== 出口、玩家起點、腳印（set 記錄走過的格子） =====
exit_row = 19
exit_col = 19

player_row = 1
player_col = 1
visited = {(player_row, player_col)}


# ===== 畫迷宮：決定每一格的種類，最後依視野範圍蓋上黑霧 =====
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
            # 【AI 產生】用圖片取代色塊：牆直接畫牆，其他先鋪地板再疊上腳印、陷阱、出口或鑰匙
            if color == WALL_COLOR:
                screen.blit(WALL_IMAGE, (col * TILE, row * TILE))
            else:
                screen.blit(FLOOR_IMAGE, (col * TILE, row * TILE))
                if color in TILE_IMAGES:
                    screen.blit(TILE_IMAGES[color], (col * TILE, row * TILE))
            if abs(row - player_row) > vision_radius or abs(col - player_col) > vision_radius:
                pygame.draw.rect(screen, FOG_COLOR, (col * TILE, row * TILE, TILE, TILE))


# 【AI 產生】玩家改用人物圖片（原本是紅色圓形）
def draw_player():
    screen.blit(PLAYER_IMAGE, (player_col * TILE, player_row * TILE))


# ===== 移動判斷：撞牆 → 陷阱 → 腳印 → 鑰匙 → 出口 =====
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
                play_sound(TRAP_SOUND)
                return
            visited.add((player_row, player_col))
            if not has_key and player_row == key_row and player_col == key_col:
                has_key = True
                print("拿到鑰匙了！")
                play_sound(KEY_SOUND)
            if player_row == exit_row and player_col == exit_col:
                if has_key:
                    game_state = "win"
                    save_history("win", elapsed)
                    play_sound(WIN_SOUND)
                    print("過關")
                else:
                    print("未獲得鑰匙，請先找到鑰匙！")


# ===== 歷史紀錄：寫入、讀取 history.txt，找出最快過關時間 =====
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
                # 【AI 修正】秒數不是數字（例如 win,abc）時跳過這一行，避免 int() 出錯當掉
                if len(parts) == 2 and parts[1].isdigit():
                    result, sec = parts[0], int(parts[1])
                    records.append((result, sec))
    except FileNotFoundError:
        pass
    return records


def get_fastest_win_time(records):
    win_times = [sec for result, sec in records if result == "win"]
    return min(win_times) if win_times else None


# ===== 【AI 產生】滑鼠點擊：算出滑鼠在哪一個選項上 =====
def option_at(pos, count):
    x, y = pos
    for i in range(count):
        top = 180 + i * 48
        if 130 <= x <= 390 and top <= y < top + 44:
            return i
    return None


# ===== 【AI 產生】滑鼠點擊：設定頁的 [-] [+] 按鈕 =====
def settings_button_at(pos):
    x, y = pos
    for i in range(2):
        top = 180 + i * 48
        if top <= y < top + 44:
            if 400 <= x < 450:
                return pygame.K_a
            if 460 <= x < 510:
                return pygame.K_d
    return None


# 把滑鼠點擊轉成鍵盤事件，讓滑鼠和鍵盤共用同一套處理程式
def press_key(key):
    pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=key))


# ===== 開始新的一局：重新抽地圖並重設所有遊戲狀態 =====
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


# ===== 遊戲主迴圈：① 處理事件 ② 更新計時 ③ 畫出畫面 =====
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # ===== 【AI 產生】滑鼠：移到選項上就選中，點左鍵等於按鍵盤 =====
        elif event.type == pygame.MOUSEMOTION:
            if game_state == "menu":
                i = option_at(event.pos, len(MENU_OPTIONS))
                if i is not None:
                    menu_index = i
            elif game_state == "settings":
                i = option_at(event.pos, len(SETTINGS_OPTIONS))
                if i is not None:
                    settings_index = i
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_state == "menu":
                i = option_at(event.pos, len(MENU_OPTIONS))
                if i is not None:
                    menu_index = i
                    press_key(pygame.K_RETURN)
            elif game_state == "settings":
                key = settings_button_at(event.pos)
                i = option_at(event.pos, len(SETTINGS_OPTIONS))
                if key is not None:
                    settings_index = (event.pos[1] - 180) // 48
                    press_key(key)
                elif i == 2:
                    settings_index = 2
                    press_key(pygame.K_RETURN)
            elif game_state in ("history", "win", "lose"):
                press_key(pygame.K_RETURN)
        # ===== 鍵盤：依目前畫面（game_state）決定按鍵的作用 =====
        elif event.type == pygame.KEYDOWN:
            # 主選單：W／S 選擇，Enter 確認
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
            # 設定畫面：W／S 選擇，A／D 調整數值（有上下限）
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
            # 遊戲中：P 暫停／繼續（暫停的時間補回 start_ticks），WASD 移動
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
            # 過關／失敗畫面：Enter 回主選單
            elif game_state in ("win", "lose"):
                if event.key == pygame.K_RETURN:
                    menu_index = 0
                    game_state = "menu"

    # ===== 畫面繪製：依 game_state 畫出對應的畫面 =====
    if game_state == "menu":
        screen.fill((25, 30, 45))
        draw_text("迷宮大冒險", 120, 90, (255, 230, 120), big=True)
        for i, option in enumerate(MENU_OPTIONS):
            color = (255, 220, 80) if i == menu_index else (200, 200, 210)
            prefix = "→ " if i == menu_index else "  "
            draw_text(f"{prefix}{option}", 140, 180 + i * 48, color)
    elif game_state == "settings":
        screen.fill((25, 30, 45))
        draw_text("設定", 120, 90, (255, 230, 120), big=True)
        for i, option in enumerate(SETTINGS_OPTIONS):
            color = (255, 220, 80) if i == settings_index else (200, 200, 210)
            prefix = "→ " if i == settings_index else "  "
            if i == 0:
                label = f"{prefix}{option}：{vision_radius}"
            elif i == 1:
                label = f"{prefix}{option}：{time_limit}"
            else:
                label = f"{prefix}{option}"
            draw_text(label, 140, 180 + i * 48, color)
            if i < 2:
                draw_text("[-]", 405, 180 + i * 48, (200, 200, 210))
                draw_text("[+]", 465, 180 + i * 48, (200, 200, 210))
    # 歷史紀錄畫面：最快過關時間與最近 5 局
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

        draw_text("按 Enter 或點滑鼠返回主選單", 80, 400, (255, 255, 255))
    # 遊戲畫面（playing／win／lose）
    else:
        # 計算剩餘時間；時間到就切換成失敗並寫入紀錄
        if game_state == "playing":
            current_ticks = pause_start_ticks if paused else pygame.time.get_ticks()
            elapsed = (current_ticks - start_ticks) // 1000
            remaining = time_limit - elapsed
            if not paused and remaining <= 0:
                game_state = "lose"
                elapsed_time = elapsed
                save_history("lose", elapsed_time)
                play_sound(LOSE_SOUND)
        else:
            remaining = max(0, time_limit - elapsed_time)

        if game_state == "win" and elapsed_time == 0:
            elapsed_time = elapsed

        # 依序畫迷宮、玩家，再畫文字（文字最後畫才在最上層）
        draw_maze()
        draw_player()
        draw_panel(5, 8, 210, 36)
        draw_text(f"剩餘時間: {max(0, remaining)} 秒", 10, 10, (255, 230, 0))
        if paused and game_state == "playing":
            draw_panel(5, 44, 90, 34)
            draw_text("暫停中", 10, 46, (255, 100, 100))

        # 過關／失敗結果
        if game_state in ("win", "lose"):
            draw_panel(100, 140, 430, 160)
        if game_state == "win":
            draw_text("過關！", 120, 150, (100, 255, 120), big=True)
            draw_text(f"花了 {elapsed_time} 秒", 120, 220, (255, 255, 255))
            draw_text("按 Enter 或點滑鼠回到選單", 120, 260, (200, 220, 255))
        elif game_state == "lose":
            draw_text("時間到，失敗！", 120, 150, (255, 100, 100), big=True)
            draw_text(f"花了 {elapsed_time} 秒", 120, 220, (255, 255, 255))
            draw_text("按 Enter 或點滑鼠回到選單", 120, 260, (200, 220, 255))

    pygame.display.flip()

pygame.quit()
