
import json
import os


class Task:
    def __init__(self, title, description, status="Yangi"):
        self.title = title
        self.description = description
        self.status = status

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "status": self.status
        }


class Board:
    def __init__(self):
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        if os.path.exists("tasks.json"):
            with open("tasks.json", "r", encoding="utf-8") as file:
                data = json.load(file)
                self.tasks = [
                    Task(t["title"], t["description"], t["status"])
                    for t in data
                ]

    def save_tasks(self):
        with open("tasks.json", "w", encoding="utf-8") as file:
            json.dump(
                [task.to_dict() for task in self.tasks],
                file,
                ensure_ascii=False,
                indent=4
            )

    def add_task(self):
        title = input("Vazifa nomi: ")
        description = input("Tavsifi: ")
        self.tasks.append(Task(title, description))
        self.save_tasks()
        print("Vazifa qo'shildi!")

    def show_tasks(self):
        if not self.tasks:
            print("Hozircha vazifalar yo'q.")
            return

        for i, task in enumerate(self.tasks, 1):
            print(f"\n{i}. {task.title}")
            print("Tavsif:", task.description)
            print("Holat:", task.status)

    def change_status(self):
        self.show_tasks()
        if not self.tasks:
            return

        try:
            number = int(input("Vazifa raqami: ")) - 1
            if number < 0 or number >= len(self.tasks):
                print("Noto'g'ri raqam!")
                return

            print("1. Yangi")
            print("2. Jarayonda")
            print("3. Tugadi")

            choice = input("Yangi holat: ")
            statuses = {
                "1": "Yangi",
                "2": "Jarayonda",
                "3": "Tugadi"
            }

            if choice in statuses:
                self.tasks[number].status = statuses[choice]
                self.save_tasks()
                print("Holat o'zgartirildi!")
            else:
                print("Noto'g'ri tanlov!")

        except ValueError:
            print("Raqam kiriting!")

    def delete_task(self):
        self.show_tasks()
        if not self.tasks:
            return

        try:
            number = int(input("O'chiriladigan vazifa raqami: ")) - 1
            if 0 <= number < len(self.tasks):
                self.tasks.pop(number)
                self.save_tasks()
                print("Vazifa o'chirildi!")
            else:
                print("Noto'g'ri raqam!")
        except ValueError:
            print("Raqam kiriting!")


def main():
    board = Board()

    while True:
        print("\n===== KANBAN DOSKASI =====")
        print("1. Vazifa qo'shish")
        print("2. Vazifalarni ko'rish")
        print("3. Holatni o'zgartirish")
        print("4. Vazifani o'chirish")
        print("0. Chiqish")

        choice = input("Tanlang: ")

        if choice == "1":
            board.add_task()
        elif choice == "2":
            board.show_tasks()
        elif choice == "3":
            board.change_status()
        elif choice == "4":
            board.delete_task()
        elif choice == "0":
            print("Dastur tugadi!")
            break
        else:
            print("Noto'g'ri tanlov!")


if __name__ == "__main__":
    main()
