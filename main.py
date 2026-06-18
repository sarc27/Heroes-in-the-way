import pygame
import sys
import random
import Heroes as H
import skills as s
import bosses as b
import datetime


pygame.init()
pygame.display.set_caption("Heroes in the way")


screen = pygame.display.set_mode((1550, 800))
clock = pygame.time.Clock()
FPS = 60


def load_image(path, fallback_text="нет", size=(100, 100)):
    try:
        img = pygame.image.load(path).convert_alpha()
        img = pygame.transform.scale(img, size)
        return img
    except:
        surf = pygame.Surface(size, pygame.SRCALPHA)
        pygame.draw.rect(surf, (200, 200, 200), surf.get_rect(), 2)
        font = pygame.font.SysFont("Arial", 14)
        text = font.render(fallback_text, True, (255, 255, 255))
        text_pos = text.get_rect(center=(size[0]//2, size[1]//2))
        surf.blit(text, text_pos)
        return surf

#Спрайтики (TODO: избавиться от заглушеек, когда привяжу картинки)
background_menu = None
try:
    background_menu = pygame.image.load("assets/menu_background.png").convert()
except:
    pass

background_battle = None
try:
    background_battle = pygame.image.load("assets/battle_background.png").convert()
except:
    pass


knight_sprite = load_image("assets/knight.png", "Рыцарь", (150, 200))
rogue_sprite = load_image("assets/rogue.png", "Плут", (150, 200))
wizard_sprite = load_image("assets/wizard.png", "Волшебник", (150, 200))

boss_squid = load_image("assets/squid.png", "Кальмар", (200, 200))
boss_casino = load_image("assets/casino_spirit.png", "Дух казино", (200, 200))
boss_vielon = load_image("assets/vielon.png", "Виелон", (200, 200))
boss_turtle = load_image("assets/turtle.png", "Черепаха", (200, 200))
boss_demon_king = load_image("assets/demon_king.png", "Король демонов", (200, 200))

hand_knight = load_image("assets/knight_hand.png", "Рука рыцаря", (800, 800))
hand_rogue = load_image("assets/rogue_hand.png", "Рука плута", (800, 800))
hand_wizard = load_image("assets/wizard_hand.png", "Рука волшебника", (800, 800))

card_back = load_image("assets/card_back.png", "Карта", (500, 550))

#Шрифты
font_small = pygame.font.SysFont("Times New Roman", 18)
font_medium = pygame.font.SysFont("Times New Roman", 24)
font_big = pygame.font.SysFont("Times New Roman", 36)
font_huge = pygame.font.SysFont("Times New Roman", 52)


WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
GRAY = (100, 100, 100)


def draw_text(text, font, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

def draw_text_center(text, font, color, x, y):
    img = font.render(text, True, color)
    rect = img.get_rect(center=(x, y))
    screen.blit(img, rect)


#Мини-функция для кнопок
def draw_button(text, rect):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    if rect.collidepoint(mouse):
        pygame.draw.rect(screen, GREEN, rect, 2)
        if click[0]:
            return True
    else:
        pygame.draw.rect(screen, GRAY, rect, 2)
    draw_text(text, font_medium, WHITE, rect.x + 10, rect.y + 5)
    return False


#Игровое состояние (TODO: собрать всё в один класс)
game_state = "menu"
hero = None
hero_class = ""
bosses_list = []
current_boss = None
phase = "card"
battle_log = []
inventory_open = False
inventory_scroll = 0
selected_card = 0
confirm_quit = False

#Статистика для сохранеинй
cards_played = 0
cards_drawn = 0
damage_taken = 0
damage_dealt = 0
bosses_defeated = 0
stats_saved = False

#Анимация
anim_active = False
anim_phase = 0
anim_timer = 0
anim_hand_img = None
anim_hand_x = 600
anim_hand_y = 900
anim_card_x = 600
anim_card_y = 900
anim_speed = 10

def start_new_game(chosen_class):
    global hero, hero_class, bosses_list, current_boss
    global phase, battle_log, inventory_open
    global cards_played, cards_drawn, damage_taken, damage_dealt, bosses_defeated, stats_saved

    if chosen_class == "knight":
        hero = H.Hero(400, 20, 15, 100, 120)
    elif chosen_class == "rogue":
        hero = H.Hero(280, 30, 40, 150, 80)
    elif chosen_class == "wizard":
        hero = H.Hero(220, 40, 20, 100, 100)

    hero_class = chosen_class
    bosses_list = b.choice_bosses()
    current_boss = bosses_list.pop(0)
    phase = "card"
    battle_log = ["Бой с " + current_boss.boss_name + "!"]
    inventory_open = False
    hero.stamina_recover()

    cards_played = 0
    cards_drawn = 0
    damage_taken = 0
    damage_dealt = 0
    bosses_defeated = 0
    stats_saved = False

def switch_phase():
    global phase, battle_log, hero
    if phase == "card":
        phase = "attack"
        battle_log.append("Фаза атаки. Space - удар, Enter - завершить.")
    elif phase == "attack":
        phase = "enemy"
        battle_log.append("Ход " + current_boss.boss_name + ".")
    elif phase == "enemy":
        hero.stamina_recover()
        phase = "card"
        battle_log.append("Ваш ход. Стамина восстановлена.")

def pull_card():
    global anim_active, anim_phase, anim_timer, anim_hand_img
    global anim_hand_x, anim_hand_y, anim_card_x, anim_card_y
    global cards_drawn, battle_log

    if phase != "card":
        battle_log.append("Вы не можете тянуть карты.")
        return
    if anim_active:
        return

    # Механика Виелона
    if current_boss.boss_mechanics == 3:
        card = s.only_curses()
        battle_log.append("Виелон искажает магию: вы получили только проклятие!")
    else:
        card = hero.drawing_card()

    hero.add_card(card)
    battle_log.append("Вы получили карту: " + card.name)
    cards_drawn += 1

    # Анимация
    if hero_class == "knight":
        anim_hand_img = hand_knight
    elif hero_class == "rogue":
        anim_hand_img = hand_rogue
    elif hero_class == "wizard":
        anim_hand_img = hand_wizard

    anim_hand_x = 600
    anim_hand_y = 900
    anim_card_x = 600
    anim_card_y = 900
    anim_phase = 0
    anim_timer = 0
    anim_active = True

def use_inventory_card(index):
    global cards_played, battle_log, game_state
    if phase != "card":
        battle_log.append("Вы не можете импользовать карты.")
        return
    card = hero.use_card(index)
    if card:
        battle_log.append("Разыграна: " + card.name + " – " + card.description)
        cards_played += 1
        if hero.ending != 0:
            trigger_ending()
    else:
        battle_log.append("Нет такой карты.")

def player_attack():
    global damage_dealt, damage_taken, phase, battle_log, game_state, current_boss, bosses_defeated
    if phase != "attack":
        battle_log.append("Вы не можете атаковать.")
        return
    if hero.stamina < 20:
        battle_log.append("Недостаточно стамины (нужно 20). Нажмите Enter для завершения.")
        return
    max_hp = current_boss.boss_hp
    hero.stamina -= 20
    hero.dealing_damage(current_boss)
    dmg = max_hp - current_boss.boss_hp
    damage_dealt += dmg
    battle_log.append("Атака! Нанесено " + str(int(dmg)) + " урона. Босс HP: " + str(max(0, int(current_boss.boss_hp))))

    #Механика чепепашки
    if current_boss.boss_mechanics == 4 and dmg > 0:
        reflect = dmg * 0.2
        hero.hp -= reflect
        damage_taken += reflect
        battle_log.append("Черепаха отражает " + str(int(reflect)) + " урона! Ваше HP: " + str(int(hero.hp)))

    #Победа над боссом
    if current_boss.boss_hp <= 0:
        battle_log.append(current_boss.boss_name + " повержен!")
        bosses_defeated += 1
        if 0 < len(bosses_list):
            current_boss = bosses_list.pop(0)
            battle_log.append("Новый враг: " + current_boss.boss_name)
            phase = "card"
            hero.stamina_recover()
        else:
            game_state = "victory"

def enemy_turn():
    global damage_taken, battle_log, game_state

    #Механика кальмара
    if current_boss.boss_mechanics == 1: # Кальмар
        if hero.inventory:
            idx = random.randint(0, len(hero.inventory)-1)
            card = hero.inventory[idx]
            if card.type_of_skill == "curse":
                hero.add_effect(card)
                battle_log.append("Кальмар украл и применил проклятие: " + card.name)
            else:
                battle_log.append("Кальмар украл и выбросил карту: " + card.name)
            del hero.inventory[idx]

    #Механика духф
    elif current_boss.boss_mechanics == 2:
        hero.luck = max(0, hero.luck - 5)
        battle_log.append("Дух казино понижает вашу удачу на 5.")

    #Атака босса + доп эффекты
    old_hp = hero.hp
    hero.taking_damage(current_boss)
    dmg_taken = old_hp - hero.hp
    if dmg_taken > 0:
        damage_taken += dmg_taken
    battle_log.append("Враг наносит " + str(int(dmg_taken)) + " урона. Ваше HP: " + str(max(0, int(hero.hp))))

    hero.healing()
    hero.loose_stamina()
    hero.remove_effect()

    if hero.hp <= 0:
        battle_log.append("Вы погибли...")
        trigger_ending(0)

#Проверкк концовки
def trigger_ending(ending_code=None):
    global game_state, hero
    if ending_code is None:
        ending_code = hero.ending
    game_state = "ending"
    global current_ending_code
    current_ending_code = ending_code

def save_stats_to_file():
    global stats_saved
    if stats_saved:
        return
    score = (damage_dealt * 10 + bosses_defeated * 1000 -
             damage_taken * 5 - cards_drawn * 20 - cards_played * 30)
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("stats.txt", "a", encoding="utf-8") as f:
        f.write("[" + now + "] Класс: " + hero_class + "\n")
        f.write(" Вытянуто карт: " + str(cards_drawn) + "\n")
        f.write(" Сыграно карт: " + str(cards_played) + "\n")
        f.write(" Нанесено урона: " + str(int(damage_dealt)) + "\n")
        f.write(" Получено урона: " + str(int(damage_taken)) + "\n")
        f.write(" Побеждено боссов: " + str(bosses_defeated) + "\n")
        f.write(" Общий счёт: " + str(score) + "\n\n")
    stats_saved = True

def handle_keydown(key):
    global game_state, inventory_open, selected_card, inventory_scroll
    global confirm_quit, phase

    if confirm_quit and game_state == "battle":
        if key == pygame.K_y:
            trigger_ending(0)
        else:
            confirm_quit = False
        return

    if game_state == "menu":
        if key == pygame.K_1:
            start_new_game("knight")
            game_state = "battle"
        elif key == pygame.K_2:
            start_new_game("rogue")
            game_state = "battle"
        elif key == pygame.K_3:
            start_new_game("wizard")
            game_state = "battle"

    elif game_state == "battle":
        if inventory_open:
            if key == pygame.K_UP:
                selected_card = max(0, selected_card - 1)
                if selected_card < inventory_scroll:
                    inventory_scroll = selected_card
            elif key == pygame.K_DOWN:
                if len(hero.inventory) > 0:
                    selected_card = min(len(hero.inventory)-1, selected_card + 1)
                    if selected_card >= inventory_scroll + 8:
                        inventory_scroll = selected_card - 7
            elif key == pygame.K_RETURN:
                if len(hero.inventory) > 0:
                    use_inventory_card(selected_card)
                    if selected_card >= len(hero.inventory):
                        selected_card = max(0, len(hero.inventory)-1)
            elif key == pygame.K_TAB or key == pygame.K_ESCAPE:
                inventory_open = False
        else:
            if key == pygame.K_q:
                confirm_quit = True
            elif key == pygame.K_t:
                pull_card()
            elif key == pygame.K_TAB:
                if phase == "card":
                    inventory_open = True
                    inventory_scroll = 0
                    selected_card = 0
            elif key == pygame.K_SPACE:
                if phase == "card":
                    switch_phase()
                elif phase == "attack":
                    player_attack()
            elif key == pygame.K_RETURN:
                if phase == "attack":
                    switch_phase()
            elif key == pygame.K_ESCAPE:
                if phase == "card":
                    switch_phase()

    elif game_state in ("ending", "victory"):
        if key == pygame.K_s:
            save_stats_to_file()
            game_state = "menu"

def handle_mouse_click(pos):
    global game_state
    if game_state in ("ending", "victory"):
        btn_rect = pygame.Rect(1550//2 - 150, 550, 300, 50)
        if btn_rect.collidepoint(pos):
            save_stats_to_file()
            game_state = "menu"

def update_card_animation():
    global anim_active, anim_phase, anim_timer, anim_hand_x, anim_hand_y
    global anim_card_x, anim_card_y

    if not anim_active:
        return

    if anim_phase == 0: #Сначала рука вверх
        anim_hand_y -= anim_speed
        if anim_hand_y <= 300:
            anim_hand_y = 300
            anim_phase = 1
            anim_timer = 20
    elif anim_phase == 1: #Появление карты
        anim_card_x = anim_hand_x + 100
        anim_card_y = anim_hand_y - 150
        anim_timer -= 1
        if anim_timer <= 0:
            anim_phase = 2
    elif anim_phase == 2: #Возвращение вниз
        anim_hand_y += anim_speed
        anim_card_y += anim_speed
        if anim_hand_y >= 900:
            anim_active = False

#Сбор функций
def draw_menu():
    if background_menu is not None:
        screen.blit(background_menu, (0, 0))
    else:
        screen.fill(BLACK)

    draw_text_center("Heroes in the way", font_huge, WHITE, 1550//2, 80)

    knight_rect = pygame.Rect(1550//4 - 100, 250, 200, 250)
    rogue_rect = pygame.Rect(1550//2 - 100, 250, 200, 250)
    wizard_rect = pygame.Rect(3*1550//4 - 100, 250, 200, 250)

    pygame.draw.rect(screen, GRAY, knight_rect, 2)
    pygame.draw.rect(screen, GRAY, rogue_rect, 2)
    pygame.draw.rect(screen, GRAY, wizard_rect, 2)

    #Выбор рыцаря
    if knight_sprite is not None:
        knight_pos = knight_sprite.get_rect(center=knight_rect.center)
        screen.blit(knight_sprite, knight_pos)
        draw_text_center("HP:400 Урон:20", font_small, WHITE, knight_rect.centerx, knight_rect.bottom - 30)
    else:
        draw_text_center("Рыцарь", font_big, WHITE, knight_rect.centerx, knight_rect.centery - 40)
        draw_text_center("HP:400 Урон:20", font_small, WHITE, knight_rect.centerx, knight_rect.centery + 60)

    #Выбор плута
    if rogue_sprite is not None:
        rogue_pos = rogue_sprite.get_rect(center=rogue_rect.center)
        screen.blit(rogue_sprite, rogue_pos)
        draw_text_center("HP:280 Урон:30", font_small, WHITE, rogue_rect.centerx, rogue_rect.bottom - 30)
    else:
        draw_text_center("Плут", font_big, WHITE, rogue_rect.centerx, rogue_rect.centery - 40)
        draw_text_center("HP:280 Урон:30", font_small, WHITE, rogue_rect.centerx, rogue_rect.centery + 60)

    #Выбор волщебника
    if wizard_sprite is not None:
        wizard_pos = wizard_sprite.get_rect(center=wizard_rect.center)
        screen.blit(wizard_sprite, wizard_pos)
        draw_text_center("HP:220 Урон:35", font_small, WHITE, wizard_rect.centerx, wizard_rect.bottom - 30)
    else:
        draw_text_center("Волшебник", font_big, WHITE, wizard_rect.centerx, wizard_rect.centery - 40)
        draw_text_center("HP:220 Урон:35", font_small, WHITE, wizard_rect.centerx, wizard_rect.centery + 60)

    draw_text_center("Нажмите 1, 2 или 3 для выбора", font_medium, YELLOW, 1550//2, 580)

def draw_fight_screen():
    if background_battle is not None:
        screen.blit(background_battle, (0, 0))
    else:
        screen.fill(BLACK)

    #Миниспрайт персонажа
    if hero_class == "knight":
        screen.blit(knight_sprite, (80, 300))
    elif hero_class == "rogue":
        screen.blit(rogue_sprite, (80, 300))
    elif hero_class == "wizard":
        screen.blit(wizard_sprite, (80, 300))

    #Миниспрайт босса
    boss_img = None
    if current_boss.boss_name == "Кальмар переросток":
        boss_img = boss_squid
    elif current_boss.boss_name == "Дух казино":
        boss_img = boss_casino
    elif current_boss.boss_name == "Виелон":
        boss_img = boss_vielon
    elif current_boss.boss_name == "Шипастая черепаха":
        boss_img = boss_turtle
    elif current_boss.boss_name == "Король демонов (как оригинально)":
        boss_img = boss_demon_king

    if boss_img is not None:
        screen.blit(boss_img, (1250, 300))
    else:
        pygame.draw.rect(screen, GRAY, (1250, 300, 200, 200), 2)
        draw_text_center(current_boss.boss_name, font_small, WHITE, 1250+100, 300+100)

    #Инфа для босса и персонажа
    draw_text("Босс: " + current_boss.boss_name, font_medium, RED, 1200, 550)
    draw_text(" HP: " + str(max(0, int(current_boss.boss_hp))), font_medium, RED, 1200, 600)
    draw_text("Герой: HP " + str(int(hero.hp)) + "/" + str(hero.max_hp), font_medium, GREEN, 50, 100)
    draw_text(" Stamina " + str(int(hero.stamina)), font_medium, GREEN, 50, 150)
    draw_text(" Урон " + str(hero.base_damage), font_medium, GREEN, 50, 200)

    #Отображение эффектов
    y = 500
    for e in hero.effect:
        if e.duration > 0:
            draw_text(e.name + " (" + str(e.duration) + ")", font_small, YELLOW, 50, y)
            y += 20

    #Лог (TODO: избавиться от этого сразу как появятся анимации)
    log_surf = pygame.Surface((500, 140), pygame.SRCALPHA)
    pygame.draw.rect(log_surf, (0, 0, 0, 160), log_surf.get_rect())
    screen.blit(log_surf, (20, 630))
    draw_text("Лог:", font_small, WHITE, 30, 640)
    log_y = 665
    for msg in battle_log[-5:]:
        draw_text(msg, font_small, WHITE, 30, log_y)
        log_y += 22

    #ПРоверка для принудительного выхода
    if confirm_quit:
        draw_text_center("Завершить игру? (Y/N)", font_big, RED, 1550//2, 400)

    #Подсказки
    if phase == "card":
        phase_str = "Фаза карт: T - тянуть, Tab - инвентарь, Space/Esc - закончить"
    elif phase == "attack":
        phase_str = "Фаза атаки: Space - удар, Enter - закончить"
    elif phase == "enemy":
        phase_str = "Ход противника..."
    draw_text_center(phase_str, font_small, WHITE, 1550//2, 750)

    #Меню инвентаря
    if inventory_open:
        inv_rect = pygame.Rect(300, 100, 950, 500)
        pygame.draw.rect(screen, BLACK, inv_rect)
        pygame.draw.rect(screen, WHITE, inv_rect, 3)
        draw_text("Инвентарь (Tab/ESC - закрыть, Enter - разыграть)", font_medium, WHITE, 310, 110)

        inv = hero.inventory
        for i in range(inventory_scroll, min(len(inv), inventory_scroll + 8)):
            card = inv[i]
            if i == selected_card:
                col = YELLOW
            else:
                col = WHITE
            draw_text(str(i+1) + ". " + card.name, font_small, col, 320, 160 + (i-inventory_scroll)*35)
        if len(inv) == 0:
            draw_text("Пусто", font_small, WHITE, 320, 160)

        desc_rect = pygame.Rect(680, 150, 550, 300)
        pygame.draw.rect(screen, GRAY, desc_rect, 1)
        if 0 <= selected_card < len(inv):
            card = inv[selected_card]
            draw_text(card.name, font_medium, YELLOW, 700, 160)

    # Анимация
    if anim_active:
        if anim_phase >= 1 and card_back is not None:
            screen.blit(card_back, (anim_card_x, anim_card_y))
        if anim_hand_img is not None:
            screen.blit(anim_hand_img, (anim_hand_x, anim_hand_y))

def ending():
    screen.fill(BLACK)
    endings = {
        0: ("Вы погибли...", RED),
        2: ("Вы превратились в бессмертное чудовище.", GREEN),
        3: ("Философский камень + рак? Реальность разрушена.", YELLOW),
        4: ("Пояс взорвался. Конец.", RED),
        5: ("Вы отказались от насилия и обрели покой.", GREEN)
    }
    if current_ending_code in endings:
        text, color = endings[current_ending_code]
    else:
        text, color = "Концовка " + str(current_ending_code), WHITE

    draw_text_center(text, font_huge, color, 1550//2, 300)

    btn_rect = pygame.Rect(1550//2 - 150, 550, 300, 50)
    if draw_button("Сохранить статистику", btn_rect):
        save_stats_to_file()
        game_state = "menu"
    draw_text_center("Нажмите S или кликните для сохранения и выхода", font_small, WHITE, 1550//2, 620)

def draw_victory():
    screen.fill(BLACK)
    draw_text_center("Вы прошли игру!", font_huge, GREEN, 1550//2, 200)
    draw_text_center("Создатель: [Ваше Имя]", font_big, WHITE, 1550//2, 350)

    btn_rect = pygame.Rect(1550//2 - 150, 550, 300, 50)
    if draw_button("Сохранить статистику", btn_rect):
        save_stats_to_file()
        game_state = "menu"
    draw_text_center("Нажмите S или кликните для сохранения и выхода", font_small, WHITE, 1550//2, 620)

#Наконец сбор основного кода
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE and game_state in ("ending", "victory"):
                game_state = "menu"
            else:
                handle_keydown(event.key)
        if event.type == pygame.MOUSEBUTTONDOWN:
            handle_mouse_click(event.pos)

    if game_state == "battle" and phase == "enemy":
        enemy_turn()
        if game_state == "battle":
            hero.stamina_recover()
            phase = "card"
            battle_log.append("Ваш ход. Тяните карты.")

    if anim_active:
        update_card_animation()

    if game_state == "menu":
        draw_menu()
    elif game_state == "battle":
        draw_fight_screen()
    elif game_state == "ending":
        ending()
    elif game_state == "victory":
        draw_victory()

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()