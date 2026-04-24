
WIDTH = 600
HEIGHT = 300

import math
import time

game_started = False
game_won = False
sound_on = True

char = Actor("hero", (50, 200))
char.scale = 0.1

bee = Actor("bee_walkright_0", (200, 180))
bee.scale = 0.1
bee_dir = 2

bee_frame = 0
bee_timer = 0

flag = Actor("goal_animation_0", (560, 70))
flag.scale = 0.1
flag_frame = 0
flag_timer = 0
flag_wave = 0

gravity = 0.5
vel_y = 0
on_ground = False
facing = "right"

platforms = [
    Rect((520, 95), (90, 8)),
    Rect((440, 160), (70, 8))
]

melody = ["C4", "E4", "G4", "C5", "G4", "E4"]
note_index = 0


def play_music():
    global note_index
    if not sound_on:
        return
    tone.play(melody[note_index], 0.15)
    note_index = (note_index + 1) % len(melody)
    clock.schedule(play_music, 0.2)


def stop_music():
    clock.unschedule(play_music)


def reset_game():
    global vel_y, game_won
    char.pos = (50, 200)
    vel_y = 0
    game_won = False


def draw():
    screen.clear()
    screen.blit("background", (0, 0))

    if not game_started:
        screen.draw.filled_rect(Rect((0, 0), (WIDTH, HEIGHT)), (15, 15, 35))
        screen.draw.filled_rect(Rect((110, 50), (380, 200)), (30, 30, 70))
        screen.draw.rect(Rect((110, 50), (380, 200)), (120, 120, 255))

        screen.draw.text(
            "PLATFORM GAME",
            center=(300, 95),
            fontsize=50,
            color=(255, 230, 80),
            owidth=2,
            ocolor=(0, 0, 0)
        )

        screen.draw.text(
            "PRESSIONE ENTER PARA COMECAR",
            center=(300, 150),
            fontsize=24,
            color=(255, 255, 255),
            owidth=1,
            ocolor=(0, 0, 0)
        )

        pulse = int(120 + 120 * abs(math.sin(time.time() * 3)))
        color = (0, pulse, 0) if sound_on else (pulse, 0, 0)
        status = "ON" if sound_on else "OFF"

        screen.draw.text(
            f"SOM: {status} (M PARA MUDAR)",
            center=(300, 195),
            fontsize=20,
            color=color,
            owidth=1.5,
            ocolor=(0, 0, 0)
        )
        return

    if game_won:
        screen.draw.filled_rect(Rect((0, 0), (WIDTH, HEIGHT)), (0, 0, 0))

        screen.draw.text(
            "VOCE VENCEU!",
            center=(300, 120),
            fontsize=60,
            color=(255, 255, 0),
            owidth=2,
            ocolor=(0, 0, 0)
        )

        screen.draw.text(
            "PRESSIONE ENTER PARA REINICIAR",
            center=(300, 180),
            fontsize=25,
            color=(255, 255, 255),
            owidth=1,
            ocolor=(0, 0, 0)
        )
        return



    flag.draw()
    bee.draw()
    char.draw()


def update():
    global vel_y, on_ground, facing, bee_dir
    global bee_frame, bee_timer
    global flag_frame, flag_timer, flag_wave
    global game_started, sound_on, game_won

    if not game_started:
        if keyboard.RETURN:
            game_started = True
            if sound_on:
                play_music()

        if keyboard.m:
            sound_on = not sound_on
            if not sound_on:
                stop_music()
        return

    if game_won:
        if keyboard.RETURN:
            reset_game()
        return

    moving = False

    if keyboard.right:
        char.x += 5
        facing = "right"
        moving = True

    elif keyboard.left:
        char.x -= 5
        facing = "left"
        moving = True

    if keyboard.space and on_ground:
        vel_y = -12
        on_ground = False

    vel_y += gravity
    char.y += vel_y
    on_ground = False

    if char.bottom >= 230:
        char.bottom = 230
        vel_y = 0
        on_ground = True

    for p in platforms:
        if char.colliderect(p):
            if vel_y > 0 and char.bottom <= p.top + 10:
                char.bottom = p.top
                vel_y = 0
                on_ground = True

    bee.x += bee_dir

    bee_timer += 1
    if bee_timer >= 5:
        bee_frame = (bee_frame + 1) % 2
        bee_timer = 0

    if bee_dir > 0:
        bee.image = "bee_walkright_0" if bee_frame == 0 else "bee_walkright_1"
    else:
        bee.image = "bee_walkleft_0" if bee_frame == 0 else "bee_walkleft_1"

    if bee.left < 0 or bee.right > WIDTH:
        bee_dir *= -1

    if char.colliderect(bee):
        reset_game()

    if char.colliderect(flag):
        game_won = True

    flag_timer += 1
    if flag_timer >= 10:
        flag_frame = (flag_frame + 1) % 2
        flag.image = "goal_animation_0" if flag_frame == 0 else "goal_animation_1"
        flag_timer = 0

    flag_wave += 0.2
    flag.y = 70 + math.sin(flag_wave) * 3

    if not on_ground:
        char.image = "hero_jump_right" if facing == "right" else "hero_jump_left"
    else:
        if moving:
            char.image = "hero_walk_right_1" if facing == "right" else "hero_walk_left_0"
        else:
            char.image = "hero"

    if char.left < 0:
        char.left = 0
    if char.right > WIDTH:
        char.right = WIDTH