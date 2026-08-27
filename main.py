from dataclasses import dataclass
from pathlib import Path
from typing import List
import random
import os

from datetime import datetime

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

# ============================================================
# CONFIGURATION
# ============================================================

@dataclass
class DorkConfig:
    sites_file: Path = Path("config/sites.txt")
    keywords_file: Path = Path("config/keywords.txt")
    page_types_file: Path = Path("config/page_types.txt")
    page_parameters_file: Path = Path("config/page_parameters.txt")
    search_functions_file: Path = Path("config/search_functions.txt")
    patterns_file: Path = Path("config/patterns.txt")
    output_folder: Path = Path("results")
    output_file = output_folder / f"dorks_{timestamp}.txt"
# ============================================================
# COLORS
# ============================================================

class Colors:
    RESET = "\033[0m"
    CYAN = "\033[96m"
    BLUE = "\033[94m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    WHITE = "\033[97m"
    GRAY = "\033[90m"


# ============================================================
# TERMINAL
# ============================================================

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input(
        f"\n{Colors.GRAY}"
        "Press Enter to continue..."
        f"{Colors.RESET}"
    )


# ============================================================
# LOGO
# ============================================================

def logo():

    print(
        Colors.CYAN +
        r"""
██████╗  ██████╗ ██████╗ ██╗  ██╗
██╔══██╗██╔═══██╗██╔══██╗██║ ██╔╝
██║  ██║██║   ██║██████╔╝█████╔╝
██║  ██║██║   ██║██╔══██╗██╔═██╗
██████╔╝╚██████╔╝██║  ██║██║  ██╗
╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝

███████╗ █████╗  ██████╗████████╗ ██████╗ ██████╗ ██╗   ██╗
██╔════╝██╔══██╗██╔════╝╚══██╔══╝██╔═══██╗██╔══██╗╚██╗ ██╔╝
█████╗  ███████║██║        ██║   ██║   ██║██████╔╝ ╚████╔╝
██╔══╝  ██╔══██║██║        ██║   ██║   ██║██╔══██╗  ╚██╔╝
██║     ██║  ██║╚██████╗   ██║   ╚██████╔╝██║  ██║   ██║
╚═╝     ╚═╝  ╚═╝ ╚═════╝   ╚═╝    ╚═════╝ ╚═╝  ╚═╝   ╚═╝

                     Telegram : @Imaaad_hk9
        """ +
        Colors.RESET
    )


# ============================================================
# FILE READER
# ============================================================

class FileReader:

    @staticmethod
    def read_lines(file_path: Path) -> List[str]:

        try:

            with open(
                file_path,
                "r",
                encoding="utf-8"
            ) as f:

                return [
                    line.strip()
                    for line in f
                    if line.strip()
                ]

        except FileNotFoundError:

            raise FileNotFoundError(
                f"Required file not found: {file_path}"
            )

        except Exception as e:

            raise Exception(
                f"Error reading {file_path}: {e}"
            )


# ============================================================
# DORK GENERATOR
# ============================================================

class DorkGenerator:

    def __init__(self, config: DorkConfig):

        self.config = config
        self.file_reader = FileReader()

    def _load_components(self):

        return (
            self.file_reader.read_lines(
                self.config.sites_file
            ),

            self.file_reader.read_lines(
                self.config.keywords_file
            ),

            self.file_reader.read_lines(
                self.config.page_types_file
            ),

            self.file_reader.read_lines(
                self.config.page_parameters_file
            ),

            self.file_reader.read_lines(
                self.config.search_functions_file
            ),

            self.file_reader.read_lines(
                self.config.patterns_file
            )
        )

    def _generate_dork(
        self,
        pattern: str,
        components: dict
    ) -> str:

        return (
            pattern
            .replace(
                "{site}",
                components["site"]
            )
            .replace(
                "{keyword}",
                components["keyword"]
            )
            .replace(
                "{page_type}",
                components["page_type"]
            )
            .replace(
                "{page_parameter}",
                components["page_parameter"]
            )
            .replace(
                "{search_function}",
                components["search_function"]
            )
        )

    def generate_dorks(self) -> List[str]:

        (
            sites,
            keywords,
            page_types,
            page_parameters,
            search_functions,
            patterns
        ) = self._load_components()

        dorks = []

        for pattern in patterns:

            for site in sites:

                for keyword in keywords:

                    for page_type in page_types:

                        for page_parameter in page_parameters:

                            for search_function in search_functions:

                                components = {
                                    "site": site,
                                    "keyword": keyword,
                                    "page_type": page_type,
                                    "page_parameter": page_parameter,
                                    "search_function": search_function
                                }

                                dork = self._generate_dork(
                                    pattern,
                                    components
                                )

                                dorks.append(dork)

        return dorks

    def save_dorks(
        self,
        dorks: List[str]
    ) -> None:

        random.shuffle(dorks)

        with open(
            self.config.output_file,
            "w",
            encoding="utf-8"
        ) as f:

            f.write("\n".join(dorks))


# ============================================================
# GENERATE DORKS
# ============================================================

def generate(config):

    clear()
    logo()

    print(
        Colors.YELLOW +
        "Generate Dorks\n" +
        Colors.RESET
    )

    while True:

        amount = input(
            f"{Colors.WHITE}"
            "How many dorks do you want to generate? "
            f"{Colors.GRAY}(example: 1000){Colors.RESET}\n"
            f"{Colors.CYAN}› {Colors.RESET}"
        ).strip()

        try:

            amount = int(amount)

            if amount <= 0:

                print(
                    f"{Colors.RED}"
                    "[!] Enter a number greater than 0."
                    f"{Colors.RESET}"
                )

                continue

            break

        except ValueError:

            print(
                f"{Colors.RED}"
                "[!] Please enter a valid number."
                f"{Colors.RESET}"
            )

    try:

        generator = DorkGenerator(config)

        print(
            f"\n{Colors.CYAN}"
            "[>] Loading components..."
            f"{Colors.RESET}"
        )

        all_dorks = generator.generate_dorks()

        available = len(all_dorks)

        if available == 0:

            print(
                f"{Colors.RED}"
                "[!] No dorks could be generated."
                f"{Colors.RESET}"
            )

            pause()
            return

        # Don't generate more than available
        amount_to_save = min(
            amount,
            available
        )

        random.shuffle(all_dorks)

        selected_dorks = all_dorks[
            :amount_to_save
        ]

        print(
            f"{Colors.CYAN}"
            f"[>] Available combinations: "
            f"{available}"
            f"{Colors.RESET}"
        )

        print(
            f"{Colors.CYAN}"
            f"[>] Requested: "
            f"{amount}"
            f"{Colors.RESET}"
        )

        print(
            f"{Colors.CYAN}"
            f"[>] Generating: "
            f"{amount_to_save}"
            f"{Colors.RESET}"
        )

        generator.save_dorks(
            selected_dorks
        )

        print(
            f"\n{Colors.GREEN}"
            f"[+] Successfully generated "
            f"{amount_to_save} dorks!"
            f"{Colors.RESET}"
        )

        print(
            f"{Colors.GREEN}"
            f"[+] Saved to: "
            f"{config.output_file}"
            f"{Colors.RESET}"
        )

        if amount > available:

            print(
                f"\n{Colors.YELLOW}"
                "[!] Requested amount was larger "
                "than the available combinations."
                f"{Colors.RESET}"
            )

    except Exception as e:

        print(
            f"\n{Colors.RED}"
            f"[!] Error: {e}"
            f"{Colors.RESET}"
        )

    pause()


# ============================================================
# ABOUT
# ============================================================

def about():

    clear()
    logo()

    print(
        Colors.WHITE +
        "\nDorkFactory v1.0\n\n"
        "A command-line dork generation utility.\n\n"
        "Credits: Imad @Imaaad_hk9\n"
        + Colors.RESET
    )

    pause()


# ============================================================
# MAIN MENU
# ============================================================

def main():

    config = DorkConfig()

    while True:

        clear()
        logo()

        print(
            Colors.BLUE +
            "╔══════════════════════════════════════════════╗"
            + Colors.RESET
        )

        print(
            Colors.BLUE +
            "║" +
            Colors.WHITE +
            "                 MAIN MENU                    " +
            Colors.BLUE +
            "║"
            + Colors.RESET
        )

        print(
            Colors.BLUE +
            "╠══════════════════════════════════════════════╣"
            + Colors.RESET
        )

        print(
            Colors.BLUE +
            "║" +
            Colors.GREEN +
            "  [1] " +
            Colors.WHITE +
            "Generate Dorks                           " +
            Colors.BLUE +
            "║"
            + Colors.RESET
        )

        print(
            Colors.BLUE +
            "║" +
            Colors.CYAN +
            "  [2] " +
            Colors.WHITE +
            "About                                   " +
            Colors.BLUE +
            "║"
            + Colors.RESET
        )

        print(
            Colors.BLUE +
            "║" +
            Colors.RED +
            "  [0] " +
            Colors.WHITE +
            "Exit                                    " +
            Colors.BLUE +
            "║"
            + Colors.RESET
        )

        print(
            Colors.BLUE +
            "╚══════════════════════════════════════════════╝"
            + Colors.RESET
        )

        choice = input(
            f"\n{Colors.CYAN}"
            "DorkFactory"
            f"{Colors.WHITE} › "
        ).strip()

        if choice == "1":

            generate(config)

        elif choice == "2":

            about()

        elif choice == "0":

            clear()

            print(
                f"\n{Colors.CYAN}"
                "Thank you for using DorkFactory!"
                f"{Colors.RESET}\n"
            )

            break

        else:

            print(
                f"\n{Colors.RED}"
                "[!] Invalid option."
                f"{Colors.RESET}"
            )

            pause()


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()