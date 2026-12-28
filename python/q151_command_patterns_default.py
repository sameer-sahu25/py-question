"""
Question 151 (Medium)
Handle multiple command patterns and a default case.
Solution for Python Logic-Building Question Bank
"""


def process_command(command):
    """Handle several command patterns with a default (wildcard) case."""
    match command:
        case "start" | "begin" | "run":
            return "Starting the program..."
        case "stop" | "halt" | "quit":
            return "Stopping the program..."
        case "help" | "?":
            return "Available commands: start, stop, help"
        case _:
            return f"Unknown command: {command!r}"


if __name__ == "__main__":
    # Non-interactive demo
    commands = ["start", "run", "stop", "help", "?", "dance", "quit"]
    for command in commands:
        print(f"{command!r:>9} -> {process_command(command)}")
