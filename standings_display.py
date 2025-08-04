import pygame, sys
import os
from data import get_main_league_clubs, get_league2_clubs

pygame.init()

SCREEN_WIDTH, SCREEN_HEIGHT = 1024, 768
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Standings")

# Colors
WHITE = (255, 255, 255)
LIGHT_GREY = (200, 200, 200)
DARK_BG = (30, 30, 30)
BUTTON_COLOR = (50, 50, 200)
BUTTON_HL = (100, 100, 250)
ACARISTAN_COLOR = (70, 130, 180)
RPL_COLOR = (255, 100, 100)
GREEN_TINT = (0, 255, 0)
RED_TINT = (255, 0, 0)
HIGHLIGHT = (255, 255, 0)
LEAGUE2_COLOR = (255, 165, 0)  # Orange for League 2

# Fonts
TITLE_FONT = pygame.font.SysFont("arial", 40)
TAB_FONT = pygame.font.SysFont("arial", 24)
LABEL_FONT = pygame.font.SysFont("arial", 20)
SMALL_FONT = pygame.font.SysFont("arial", 16)
BODY_FONT = pygame.font.SysFont("arial", 18)

ROW_HEIGHT = 31
MAX_VISIBLE_ROWS = 30
LOGO_SIZE = 24

# Club logo mapping
name_map = {
    "Acaristan City FC": "AcaristanCityFC.png",
    "Vanatori din Uta": "VanatoriDinUtaFC.png",
    "Tranqeville CF": "TranqevileCF.png",
    "Tranqeville FC": "TranqevileCF.png",
    "Kokoland FC": "KokolandFC.png",
    "El Secundo FC": "ElSecundoFC.png",
    "Pui la Mine FC": "PuiLaMineFC.png",
    "Trente FC": "TrenteFC.png",
    "New Ristan FC": "NewRistanFC.png",
    "Merkambe FC": "MerkambeFC.png",
    "Merkambe": "MerkambeFC.png",
    "Merkambre FC": "MerkambeFC.png",
    "Merkambre": "MerkambeFC.png",
    "El Treitum FC": "ElTreitumFC.png",
    "Cuferano FC": "CuferanoFC.png",
    "Dekro Palace": "DekroPalace.png",
    "Memento FC": "MementoFC.png",
    "South Gate City FC": "SouthGateCityFC.png",
    "South Gate City": "SouthGateCityFC.png",
    "SouthGate City FC": "SouthGateCityFC.png",
    "SouthGate City": "SouthGateCityFC.png",
    "South Gate": "SouthGateCityFC.png",
    "SouthGate": "SouthGateCityFC.png",
    "Barsekol FC": "BarsekolFC.png",
    "Cakpo FC": "CakpoFC.png",
    "New Ristan": "NewRistanFC.png",
    # League 2 teams
    "El Secundo II": "ElSecundoFC.png",
    "Gakry FC": "ElSecundoFC.png",
    "Depko FC": "ElSecundoFC.png",
    "Suncavilla CF": "ElSecundoFC.png",
    "AFC Mamaligaru": "ElSecundoFC.png",
    "Blazey FC": "ElSecundoFC.png",
    "El Secundo United": "ElSecundoFC.png",
    "Dinamo Acaristan": "ElSecundoFC.png",
    "Simulanta FC": "ElSecundoFC.png",
    "Tranqeville Forest": "TranqevileCF.png",
    "Bridge City": "ElSecundoFC.png",
}

def find_asset_folder(folder_name):
    """Find asset folder in common locations"""
    home = os.path.expanduser("~")
    candidates = [
        os.path.join(os.getcwd(), folder_name),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), folder_name),
        os.path.join(home, folder_name),
        os.path.join(home, "Desktop", folder_name),
        os.path.join(home, "Downloads", folder_name),
        os.path.join(home, "Documents", folder_name),
    ]
    for path in candidates:
        if path and os.path.exists(path) and os.path.isdir(path):
            return path
    return None

def find_logos_folder():
    return find_asset_folder('logos')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGOS_DIR = find_logos_folder()

def get_logo_path(club_name):
    filename = name_map.get(club_name, None)
    if filename and LOGOS_DIR:
        return os.path.join(LOGOS_DIR, filename)
    return None

def load_logos():
    logos = {}
    for club in name_map.keys():
        path = get_logo_path(club)
        if path and os.path.exists(path):
            try:
                img = pygame.image.load(path)
                img = pygame.transform.smoothscale(img, (LOGO_SIZE, LOGO_SIZE))
                logos[club] = img
            except:
                pass
    return logos

CLUB_LOGOS = load_logos()

DEFAULT_LOGO = pygame.Surface((LOGO_SIZE, LOGO_SIZE))
DEFAULT_LOGO.fill((80, 80, 80))

def draw_legend():
    """Draw legend for standings colors"""
    square_size = 20
    legend_x = SCREEN_WIDTH - 300
    legend_y = SCREEN_HEIGHT - 120

    green_rect = pygame.Rect(legend_x, legend_y, square_size, square_size)
    pygame.draw.rect(SCREEN, GREEN_TINT, green_rect)
    green_label = SMALL_FONT.render("Retardoper League Qualification", True, WHITE)
    SCREEN.blit(green_label, (legend_x + square_size + 10, legend_y))

    red_rect = pygame.Rect(legend_x, legend_y + square_size + 10, square_size, square_size)
    pygame.draw.rect(SCREEN, RED_TINT, red_rect)
    red_label = SMALL_FONT.render("Relegation", True, WHITE)
    SCREEN.blit(red_label, (legend_x + square_size + 10, legend_y + square_size + 10))

def get_scrollbar_rect():
    """Get scrollbar rectangle"""
    bar_x = 50 + 700 + 10
    bar_y = 200
    bar_width = 20
    bar_height = SCREEN_HEIGHT - 200 - 80
    return pygame.Rect(bar_x, bar_y, bar_width, bar_height)

def calculate_thumb_rect(scroll_offset, total_rows):
    """Calculate scrollbar thumb position"""
    scrollbar_rect = get_scrollbar_rect()
    if total_rows <= MAX_VISIBLE_ROWS:
        thumb_height = scrollbar_rect.height
        thumb_y = scrollbar_rect.y
    else:
        thumb_height = max(int(scrollbar_rect.height * (MAX_VISIBLE_ROWS / total_rows)), 32)
        max_offset = max(0, (total_rows - MAX_VISIBLE_ROWS) * ROW_HEIGHT)
        if max_offset == 0:
            thumb_y = scrollbar_rect.y
        else:
            thumb_y = scrollbar_rect.y + int((scrollbar_rect.height - thumb_height) * (scroll_offset / max_offset))
    return pygame.Rect(scrollbar_rect.x, thumb_y, scrollbar_rect.width, thumb_height)