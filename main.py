import sys
import pygame
import constants

from shot import *
from logger import *
from player import *
from asteroidfield import *

def main():

    game_state = MENU

    score = 0
    highest_score = 0

    pygame.init()

    # Game Font

    font = pygame.font.Font(None, 36)
    title_font = pygame.font.Font(None, 72)

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    player = Player(
        constants.SCREEN_WIDTH / 2,
        constants.SCREEN_HEIGHT / 2
        )

    asteroid_field = AsteroidField()

    clock = pygame.time.Clock()

    # Game Loop
    while True:

        log_state()

        dt = 0.0        

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return

            if event.type == pygame.KEYDOWN:

                # Start Menu
                if game_state == MENU:
                    if event.key == pygame.K_RETURN:
                        game_state = PLAYING

                # Playing 
                elif game_state == PLAYING:
                    if event.key == pygame.K_ESCAPE:
                        game_state = PAUSED

                # Paused
                elif game_state == PAUSED:
                    if event.key == pygame.K_ESCAPE:
                        game_state = PLAYING

                # Game Over
                elif game_state == GAME_OVER:
                    if event.key == pygame.K_ESCAPE:
                        return  

                    if event.key == pygame.K_RETURN:
                        # restart game
                        score = 0

                        player.kill()
                        asteroid_field.kill()

                        for asteroid in asteroids:
                            asteroid.kill()

                        for shot in shots:
                            shot.kill()

                        player = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)

                        asteroid_field = AsteroidField()

                        game_state = PLAYING

        dt = clock.tick(60) / 1000
        
        screen.fill("black")

        # Show Start Menu

        if game_state == MENU:
            title = title_font.render("ASTEROIDS", True, "white")
            start_text = font.render("Press ENTER to Start", True, "white")

            screen.blit(
                title,(
                    constants.SCREEN_WIDTH // 2 - title.get_width() // 2,
                    200
                )
            )

            screen.blit(
                start_text,(
                    constants.SCREEN_WIDTH // 2 - start_text.get_width() // 2,
                    300
                )
            )

        # Game Playing Menu

        elif game_state == PLAYING:

            updatable.update(dt)

            for asteroid in asteroids:
                if asteroid.collides_with(player):
                    log_event("player_hit")
                    game_state = GAME_OVER
                    highest_score = max(highest_score, score)
                    break
                
                for shot in shots:
                    if asteroid.collides_with(shot):
                        log_event("asteroid_shot")
                        score += asteroid.split()
                        highest_score = max(highest_score, score)
                        shot.kill()
                        break

            for drawable_object in drawable:
                        drawable_object.draw(screen)

            score_text = font.render(f"Score: {score}", True, "white")
            highest_score_text = font.render(f"Highest Score: {highest_score}", True,"white")
            pause_text = font.render(f"ESC: Pause",True,"white")
            screen.blit(score_text, (10,10))
            screen.blit(highest_score_text,(10,50))
            screen.blit(pause_text,(constants.SCREEN_WIDTH - pause_text.get_width() - 10, 10))

        # Paused Menu
        elif game_state == PAUSED:

            for drawable_object in drawable:
                drawable_object.draw(screen)

            overlay = pygame.Surface((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
            overlay.set_alpha(50)
            overlay.fill("black")
            screen.blit(overlay, (0,0))

            pause_title = title_font.render("PAUSED", True, "white")
            resume_text = font.render("ESC:    Resume", True, "white")
            quit_text = font.render("ENTER:    Quit to Menu", True, "white")

            screen.blit(pause_title,(constants.SCREEN_WIDTH // 2 - pause_title.get_width() // 2,200))
            screen.blit(resume_text,(constants.SCREEN_WIDTH // 2 - pause_title.get_width() // 2,300))
            screen.blit(quit_text,(constants.SCREEN_WIDTH // 2 - pause_title.get_width() // 2,400))


        # Game Over Menu

        elif game_state == GAME_OVER:
            game_over_text = title_font.render("GAME OVER", True, "white")
            score_text = font.render(f"Score: {score}", True, "white")
            restart_text = font.render("ENTER: Play Again      ESC: Quit", True, "white")

            screen.blit(
                game_over_text,(
                    constants.SCREEN_WIDTH // 2 - game_over_text.get_width() // 2,
                    200
                )
            )

            screen.blit(
                score_text,(
                    constants.SCREEN_WIDTH // 2 - score_text.get_width() // 2,
                    300
                )
            )

            screen.blit(
                restart_text,(
                    constants.SCREEN_WIDTH // 2 - restart_text.get_width() // 2,
                    350
                )
            )

        pygame.display.flip()

if __name__ == "__main__":
    main()