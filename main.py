import pygame
from pygame.locals import *
import random
import math
import asyncio

async def main():

    pygame.init()

    SCREEN_WIDTH = 1280
    SCREEN_HEIGHT = 720

    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))

    apologies_list = ["Sorry!", "I'm really sorry.", "I apologize.", "My bad, tree.", 
        "Sorry about the whole... axe thing.", 
        "Please accept this apology, esteemed shrubbery.", 
        "I owe you one, Your Leafiness.", 
        "In my defense, I genuinely thought you were decorative.", 
        "I apologize for any emotional distress caused to your bark.", 
        "Words cannot express my sentiments - would you accept crocodile tears?",
        "I deeply regret our branch-related misunderstandings.", 
        "It has come to my attention that trees have feelings. This complicates things.", 
        "I recognize that \"it's just a tree\" was, in hindsight, an extremely poor take.", 
        "I am sorry for reducing your centuries of growth to approximately twelve planks and a crafting table.", 
        "I now understand that photosynthesis was not your invitation to be harvested.", 
        "I failed to consider that you had hopes, dreams, and at least several squirrels depending on you.", 
        "To the tree and its immediate family: I offer my sincerest apologies not only for my actions, but also for the confidence with which I committed them.",
        "I acknowledge that \"I needed wood for a pickaxe\" is not an ethically robust defense.",
        "In retrospect, entering the forest while carrying industrial-grade logging equipment sent the wrong message.",
        "I regret that our first interaction involved me measuring your height in units of potential lumber yield.",
        "After considerable self-reflection, I have concluded that the Lorax would probably be very disappointed in me.",
        "I offer my apologies to the tree, the surrounding wildlife, and whichever squirrel is currently drafting a strongly worded complaint.",
        "I recognize that planting one sapling afterward may have appeared less like restitution and more like an attempt to evade responsibility.",
        "Following extensive dialogue with experts in forestry, ethics, and public relations, I concede that my \"deforestation speedrun\" initiative lacked nuance.",
        "On behalf of myself, my ancestors, my descendants, and the entire carbon-producing branch of humanity, I extend my deepest apologies to all arboreal entities affected by my profoundly questionable decision-making.",
        "Esteemed representatives of the ancient woodland collective, after exhaustive introspection, several sleepless nights, three environmental impact assessments, two televised press conferences, and an embarrassingly expensive settlement paid entirely in premium fertilizer, I stand before you to acknowledge that transforming a magnificent, oxygen-producing monument of natural perseverance into forty-seven fence posts and a suspiciously mediocre treehouse may not have been my finest moment, and I humbly beg forgiveness from every root, leaf, acorn, squirrel, and mildly judgmental bird involved."]

    font = pygame.font.Font(None, 30)

    class Apology:
        def __init__(self, current_apology, mouse_pos, col = (255,255,255)):
            self.text = apologies_list[current_apology]
            lines = Apology.wrap_text(self.text, font, 1000)
            line_height = font.get_linesize()
            width = max(font.size(line)[0] for line in lines)
            height = line_height * len(lines)
            text_surface = pygame.Surface((width, height), pygame.SRCALPHA)

            for i, line in enumerate(lines):
                rendered = font.render(line, True, col)
                text_surface.blit(rendered, (0, i * line_height))

            angle = random.randint(-45, 45)
            rotated = pygame.transform.rotate(text_surface, angle)
            self.render = rotated
            self.rect = rotated.get_rect(center=mouse_pos)
            self.alpha = 255
        
        def draw(self, screen):
            self.render.set_alpha(self.alpha)
            screen.blit(self.render, self.rect)

        @staticmethod
        def wrap_text(text, font, max_width):
            words = text.split()
            lines = []
            current_line = ""

            for word in words:
                test_line = f"{current_line} {word}".strip()
                if font.size(test_line)[0] <= max_width:
                    current_line = test_line
                else:
                    lines.append(current_line)
                    current_line = word
            if current_line:
                lines.append(current_line)

            return lines

    class Button:
            def __init__(self, image, text, center_pos, price=None, size=80):
                self.image = pygame.transform.scale(pygame.image.load(image), (size, size))
                self.text = text
                self.price = price
                self.font = pygame.font.Font(None, 28)
                self.small_font = pygame.font.Font(None, 24)

                self.rect = self.image.get_rect(center=center_pos)

            def draw(self, screen):
                screen.blit(self.image, self.rect)
                pygame.draw.rect(screen, (80, 80, 80), self.rect, 3)

                label = self.font.render(self.text, True, (0, 0, 0))
                label_rect = label.get_rect(midtop=(self.rect.centerx, self.rect.bottom + 6))
                screen.blit(label, label_rect)

                if self.price is not None:
                    price_text = self.small_font.render(f"${self.price}", True, (0, 120, 0))
                    price_rect = price_text.get_rect(midtop=(self.rect.centerx, label_rect.bottom + 2))
                    screen.blit(price_text, price_rect)

            def clicked(self, pos):
                return self.rect.collidepoint(pos)

    class Bird(pygame.sprite.Sprite):
        def __init__(self):
            super().__init__()
            self.type = random.randint(1,2)
            if self.type == 1:
                self.dir = 1
                self.image = pygame.image.load("bird-right.png").convert_alpha()
                self.image = pygame.transform.scale(self.image, (64, 64))
                self.rect = self.image.get_rect(midright=(0, random.randint(50,670)))
            else:
                self.dir = -1
                self.image = pygame.image.load("bird-left.png").convert_alpha()
                self.image = pygame.transform.scale(self.image, (64, 64))
                self.rect = self.image.get_rect(midleft=(1280, random.randint(50,670)))
        def update(self):
            self.rect.move_ip(self.dir,0)
            if self.rect.right < 0 or self.rect.left > 1280:
                return True
        def draw(self, screen):
            screen.blit(self.image, self.rect)
    background = pygame.image.load("tree1.jpg")

    current_apology = 0
    per_click = 1
    auto = 0
    score = 1000000
    auto_time = 60
    frame = 0
    click_upgrade_button = Button("kowtow.jpeg", "Upgrade Click", (70, 50), 20)
    auto_upgrade_button = Button("auto.jpeg", "Upgrade Auto", (70, 180), 100)
    seedling_button = Button("seedling.png", "Plant a Seedling", (1185, 630), 1000000)
    buttons = [click_upgrade_button, auto_upgrade_button, seedling_button]
    current_seed = 0
    seeds = {0:0, 1:10, 2:36000, 3:108000}
    tree_images = ["tree1.jpg", "great_tree.png", "magnificient_tree.jpg","wondrous_tree.jpg"]
    growing = False
    grow_text_on = False
    grow_text_on_frame = 0
    multi = 1
    total_clicks = 0

    birds = pygame.sprite.Group()

    active_apologies = []

    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            elif event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    running = False
            elif event.type == MOUSEBUTTONDOWN:
                if event.button == 1:
                    for bird in birds:
                        if bird.rect.collidepoint(event.pos):
                            bird.rect.centerx = 5000
                            bird.kill()
                        for i in range(10):
                            new_apology = Apology(current_apology, event.pos, (255, 0, 0))
                            active_apologies.append(new_apology)
                            score += per_click * multi * 15

                    if click_upgrade_button.clicked(event.pos):
                        if score >= click_upgrade_button.price:
                            score -= click_upgrade_button.price
                            click_upgrade_button.price = round(click_upgrade_button.price * 3)
                            current_apology = min(24, current_apology + 1)
                            per_click *= 2
                    elif auto_upgrade_button.clicked(event.pos):
                        if score >= auto_upgrade_button.price:
                            score -= auto_upgrade_button.price
                            auto_upgrade_button.price = round(auto_upgrade_button.price * 8)
                            if auto == 0:
                                auto = 1
                            else:
                                auto = 10*auto
                    elif seedling_button.clicked(event.pos) and not growing and current_seed != 3:
                        if score >= seedling_button.price:
                            score -= seedling_button.price
                            seedling_button.price = 1000000*seedling_button.price
                            planted_frame = frame
                            current_seed += 1
                            time_to_grow = seeds[current_seed]
                            growing = True
                    elif seedling_button.clicked(event.pos) and growing:
                        grow_text_on = True
                        grow_text_on_frame = frame
                    else:
                        new_apology = Apology(current_apology, event.pos)
                        active_apologies.append(new_apology)
                        score += per_click * multi
                        total_clicks += 1
                        if current_seed >= 1:
                            if total_clicks % 50 == 0:
                                for i in range(10):
                                    new_apology = Apology(current_apology, event.pos, (0, 255, 0))
                                    active_apologies.append(new_apology)
                                    score += per_click * multi * 10
                
        if frame % auto_time == 0:
            score += auto * multi
        
        if current_seed >= 0:
            if random.random() < 0.001:
                new_bird = Bird()
                birds.add(new_bird)
            for bird in birds:
                bird.update()
        
        if growing:
            if frame - planted_frame >= time_to_grow:
                growing = False
                background = pygame.image.load(tree_images[current_seed])
                new_seed = True
                multi *= 1.5

        screen.blit(background, (0,0))
        if grow_text_on:
            grow_text = font.render("You have a growing seed!", True, (255,255,255))
            grow_rect = grow_text.get_rect(midtop=(1120, 550))
            screen.blit(grow_text, grow_rect)
            if frame - grow_text_on_frame >= 600:
                grow_text_on = False
        for button in buttons:
            button.draw(screen)
        for apology in active_apologies:
            apology.draw(screen)
            apology.alpha -= 2
            if apology.alpha <= 0:
                active_apologies.remove(apology)
        for bird in birds:
            bird.draw(screen)

        score_render = font.render("Apologies: " + str(score), True, (255,255,255))
        score_rect = score_render.get_rect(midtop=(SCREEN_WIDTH//2, 5))
        screen.blit(score_render, score_rect)

        pygame.display.flip()
        await asyncio.sleep(0)
        clock.tick(60)
        frame += 1

    pygame.quit()

asyncio.run(main())