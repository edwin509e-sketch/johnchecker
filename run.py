import sys
import utils
from colorama import init, Fore, Style


init(autoreset=True)

def wait_for_key(prompt="%%%\n\n%%%\n\n~~~ GHOST CRACKER V1 ~~~\n\n%%%\n\n%%%\n\nPress enter to launch"):
    input(f"{Fore.GREEN}{prompt}{Style.RESET_ALL}")

if __name__ == "__main__":
    utils.clear()

    wait_for_key("%%%\n\n%%%\n\n~~~ GHOST CRACKER V1 ~~~\n\n%%%\n\n%%%\n\n->>>Press enter to launch")

    import main
    app = main.MainApplicationCLI()
    app.work()

    wait_for_key("Click exit")
