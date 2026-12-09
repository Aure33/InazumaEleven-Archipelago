import os
from typing import Any, ClassVar

from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld, World

from . import client as client  # importing the module registers the BizHawk client
from . import items, locations, regions, rules
from .options import InazumaElevenOptions
from .rom import InazumaElevenProcedurePatch, InazumaElevenSettings


class InazumaElevenWebWorld(WebWorld):
    game = items.GAME_NAME
    theme = "grass"
    tutorials = [
        Tutorial(
            "Multiworld Setup Guide",
            "A guide to setting up Inazuma Eleven for Archipelago.",
            "English",
            "setup_en.md",
            "setup/en",
            ["Aure33"],
        ),
        Tutorial(
            "Multiworld Setup Guide",
            "Un guide pour installer Inazuma Eleven pour Archipelago.",
            "Français",
            "setup_fr.md",
            "setup/fr",
            ["Aure33"],
        ),
    ]


class InazumaElevenWorld(World):
    """
    Inazuma Eleven is a football RPG for the Nintendo DS. Mark Evans has to rebuild the Raimon Jr High football club,
    win the Football Frontier and find out the truth about his grandfather's legendary team.
    """

    game = items.GAME_NAME
    web = InazumaElevenWebWorld()
    options_dataclass = InazumaElevenOptions
    options: InazumaElevenOptions
    settings_key = "inazuma_eleven_settings"
    settings: ClassVar[InazumaElevenSettings]

    item_name_to_id = items.ITEM_NAME_TO_ID
    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_groups = items.ITEM_NAME_GROUPS
    location_name_groups = locations.LOCATION_NAME_GROUPS

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def set_rules(self) -> None:
        rules.set_all_rules(self)

    def create_items(self) -> None:
        items.create_all_items(self, locations.original_contents(self) + items.included_techniques(self)
                               + items.included_chapter_items(self))

    def create_item(self, name: str) -> items.InazumaElevenItem:
        return items.create_item(self, name)

    def get_filler_item_name(self) -> str:
        return items.FILLER_ITEM

    def generate_output(self, output_directory: str) -> None:
        # The patch holds no change to the game: opening it starts BizHawk with the ROM and the BizHawk Client.
        patch = InazumaElevenProcedurePatch(player=self.player, player_name=self.player_name)
        patch.write(os.path.join(output_directory,
                                 f"{self.multiworld.get_out_file_name_base(self.player)}{patch.patch_file_ending}"))

    def fill_slot_data(self) -> dict[str, Any]:
        return {
            "goal_chapter": self.options.last_chapter(),
            # The client sends the goal when StoryFlag reaches this value (0: the whole story, milestone 255 instead).
            "goal_story_flag": locations.goal_story_flag(self.options.last_chapter()),
            # After the end: the client sends the goal on a win against each of these Top Match nodes (none: no such
            # goal). goal_top_match (one node) is kept for the clients of games generated before goal_top_matches.
            "goal_top_matches": locations.goal_top_nodes(self),
            "goal_top_match": next(iter(locations.goal_top_nodes(self)), 0),
            # The client holds each new chapter until its Progressive Chapter item is received (chapters.py).
            "progressive_chapters": self.options.progressive_chapters.value,
            # The PopTracker pack shows the friendly matches only when they are in the slot.
            "friendly_matches": self.options.friendly_matches.value,
            # Same for their ranks: 0 none, 1 rank A, 2 ranks A and S.
            "friendly_match_grades": self.options.friendly_match_grades.value if self.options.friendly_matches else 0,
            # The PopTracker pack shows this many challenge tiers (none before the goal chapter 2).
            "challenge_wins": len(locations.included_challenges(self)),
            # Same for the recruit tiers.
            "recruits": len(locations.included_recruits(self)),
            # The PopTracker pack shows the special recruits only when they are in the slot.
            "special_recruits": self.options.special_recruits.value,
            # Goods per shop that are checks (shops.py); the PopTracker pack shows those.
            "shop_checks": self.options.shop_checks.value,
            # Experience in percent: the client patches the game's gain instruction (experience.py).
            "exp_multiplier": self.options.exp_multiplier.value,
            # The client takes story techniques back until their item is received (techniques.py).
            "story_techniques": self.options.story_techniques.value,
            # DeathLink: a lost match is a death; a received death loses the match, or else applies the penalty.
            "death_link": self.options.death_link.value,
            "death_link_penalty": self.options.death_link_penalty.value,
        }
