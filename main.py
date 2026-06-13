import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: py main.py <command>")
        return
    print(f"Got command: {sys.argv[1]}")

if __name__ == "__main__":
    main()

    import sys
from todo.commands import add_task, list_tasks

def main():
    if len(sys.argv) < 2:
        print("Usage: py main.py <command> [args]")
        return
    cmd = sys.argv[1]
    if cmd == "add":
        if len(sys.argv) < 3:
            print("Need title: py main.py add 'купить хлеб'")
            return
        add_task(sys.argv[2])
    elif cmd == "list":
        list_tasks()
    else:
        print(f"Unknown command: {cmd}")

if __name__ == "__main__":
    main()

    import sys
from todo.commands import add_task, list_tasks

def main():
    if len(sys.argv) < 2:
        print("Usage: py main.py <command> [args]")
        return
    cmd = sys.argv[1]
    if cmd == "add":
        if len(sys.argv) < 3:
            print("Need title: py main.py add 'купить хлеб'")
            return
        add_task(sys.argv[2])
    elif cmd == "list":
        list_tasks()
    else:
        print(f"Unknown command: {cmd}")

if __name__ == "__main__":
    main()