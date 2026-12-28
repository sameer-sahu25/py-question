"""
Question 246 (Medium)
Explain QApplication, QWidget, show() and exec_().

Solution for Python Logic-Building Question Bank

This is a conceptual "explain" question, so it prints a structured
explanation and also includes a tiny runnable demo of the concepts.
"""


def explain():
    print("=" * 70)
    print("QApplication")
    print("=" * 70)
    print("- Manages the GUI application's control flow and main settings.")
    print("- Exactly ONE instance must be created for any GUI program.")
    print("- It processes events (clicks, key presses, timers) from the OS.")
    print("- Created as: app = QApplication(sys.argv)\n")

    print("=" * 70)
    print("QWidget")
    print("=" * 70)
    print("- The base class of all user-interface objects in Qt.")
    print("- Everything visible (windows, labels, buttons, forms) is a widget.")
    print("- A QWidget with no parent is a top-level window.\n")

    print("=" * 70)
    print("show()")
    print("=" * 70)
    print("- Makes a widget visible on the screen.")
    print("- A newly created widget is hidden by default, so you MUST call")
    print("  show() or it will never appear.\n")

    print("=" * 70)
    print("exec_()")
    print("=" * 70)
    print("- Starts the application's event loop (main loop).")
    print("- It blocks until quit()/exit() is called (e.g. window closed).")
    print("- Returns the exit status, usually passed to sys.exit().")
    print("- In PyQt5 it is spelled 'exec_' (trailing underscore).\n")

    print("Typical lifecycle order:")
    print("  1. app = QApplication(sys.argv)")
    print("  2. window = SomeWidget()")
    print("  3. window.show()")
    print("  4. sys.exit(app.exec_())")


def demo():
    # Tiny non-GUI demonstration of the lifecycle order using prints,
    # so this script stays headless-safe for the question bank.
    print("\nLifecycle demo (simulated with prints):")
    steps = [
        "create QApplication",
        "create top-level QWidget",
        "call show() -> widget becomes visible",
        "call exec_() -> event loop runs until window closes",
    ]
    for i, step in enumerate(steps, 1):
        print(f"  step {i}: {step}")


if __name__ == "__main__":
    explain()
    demo()
