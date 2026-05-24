import tkinter as tk
from tkinter import ttk, messagebox
from cpisok import DoublyLinkedList
from cpp import CppListWrapper

from cpp_stl import CppListSTLWrapper

class DoublyLinkedListGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Д В У С В Я З Н Ы Й     С П И С О К")
        self.root.geometry("800x600")
        self.root.resizable(True, True)


        self.list_type = tk.StringVar(value="python")
        self.linked_list = DoublyLinkedList()

        self.setup_ui()
        self.update_display()

    def setup_ui(self):


        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)

        impl_frame = ttk.LabelFrame(main_frame, text="выбор модуля", padding="10")
        impl_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        ttk.Radiobutton(impl_frame, text="Python", variable=self.list_type,
                        value="python", command=self.change_implementation).pack(side=tk.LEFT, padx=5)

        ttk.Radiobutton(impl_frame, text="C++ (динамическая память)",
                        variable=self.list_type, value="cpp",
                        command=self.change_implementation).pack(side=tk.LEFT, padx=5)

        ttk.Radiobutton(impl_frame, text="C++ STL",
                        variable=self.list_type, value="cpp_stl",
                        command=self.change_implementation).pack(side=tk.LEFT, padx=5)

        operations_frame = ttk.LabelFrame(main_frame, text="операции", padding="10")
        operations_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        add_frame = ttk.Frame(operations_frame)
        add_frame.grid(row=0, column=0, columnspan=2, pady=5, sticky=(tk.W, tk.E))

        ttk.Label(add_frame, text="добавить:").grid(row=0, column=0, padx=5)
        self.add_value = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.add_value, width=10).grid(row=0, column=1, padx=5)

        ttk.Button(add_frame, text="в начало", command=self.add_to_begin).grid(row=0, column=2, padx=5)
        ttk.Button(add_frame, text="в конец", command=self.add_to_end).grid(row=0, column=3, padx=5)

        ttk.Label(add_frame, text="позиция:").grid(row=1, column=0, padx=5, pady=5)
        self.position_add = tk.StringVar()
        ttk.Entry(add_frame, textvariable=self.position_add, width=10).grid(row=1, column=1, padx=5)
        ttk.Button(add_frame, text="на позицию", command=self.add_at_position).grid(row=1, column=2, columnspan=1,
                                                                                    padx=5)

        remove_frame = ttk.Frame(operations_frame)
        remove_frame.grid(row=1, column=0, columnspan=2, pady=5, sticky=(tk.W, tk.E))

        ttk.Label(remove_frame, text="удалить:").grid(row=0, column=0, padx=5)
        ttk.Button(remove_frame, text="с начала", command=self.remove_from_begin).grid(row=0, column=1, padx=5)
        ttk.Button(remove_frame, text="с конца", command=self.remove_from_end).grid(row=0, column=2, padx=5)

        ttk.Label(remove_frame, text="позиция:").grid(row=1, column=0, padx=5, pady=5)
        self.position_remove = tk.StringVar()
        ttk.Entry(remove_frame, textvariable=self.position_remove, width=10).grid(row=1, column=1, padx=5)
        ttk.Button(remove_frame, text="с позиции", command=self.remove_at_position).grid(row=1, column=2, padx=5)

        clear_frame = ttk.Frame(operations_frame)
        clear_frame.grid(row=2, column=0, columnspan=2, pady=5)
        ttk.Button(clear_frame, text="очистить список", command=self.clear_list).grid(row=0, column=0)

        display_frame = ttk.LabelFrame(main_frame, text="содержимое списка", padding="10")
        display_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        display_frame.columnconfigure(0, weight=1)
        display_frame.rowconfigure(0, weight=1)

        self.list_display = tk.Text(display_frame, height=20, wrap=tk.WORD)
        self.list_display.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        scrollbar = ttk.Scrollbar(display_frame, orient=tk.VERTICAL, command=self.list_display.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.list_display.configure(yscrollcommand=scrollbar.set)

        info_frame = ttk.Frame(main_frame)
        info_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E))

        self.info_label = ttk.Label(info_frame, text="(͡° ͜ʖ ͡°)", relief=tk.SUNKEN)
        self.info_label.grid(row=0, column=0, sticky=(tk.W, tk.E))
        info_frame.columnconfigure(0, weight=1)

    def change_implementation(self):
        try:
            if self.list_type.get() == "python":
                self.linked_list = DoublyLinkedList()
                self.show_info("Переключено на реализацию на Python")
            elif self.list_type.get() == "cpp":
                self.linked_list = CppListWrapper()
                self.show_info("Переключено на реализацию на C++ (динамическая память)")

            elif self.list_type.get() == "cpp_stl":
                self.linked_list = CppListSTLWrapper()
                self.show_info("Переключено на C++ STL")

            self.update_display()
        except Exception as e:
            self.show_error(f"ошибка смены реализации: {str(e)}")

    def add_to_begin(self):
        try:
            value = int(self.add_value.get())
            if self.linked_list.add_to_begin(value):
                self.add_value.set("")
                self.update_display()
                self.show_info(f"элемент {value} добавлен в начало")
            else:
                self.show_error("не удалось добавить элемент")
        except ValueError:
            self.show_error("введите целое число")
        except Exception as e:
            self.show_error(str(e))

    def add_to_end(self):
        try:
            value = int(self.add_value.get())
            if self.linked_list.add_to_end(value):
                self.add_value.set("")
                self.update_display()
                self.show_info(f"элемент {value} добавлен в конец")
            else:
                self.show_error("не удалось добавить элемент")
        except ValueError:
            self.show_error("введите целое число")
        except Exception as e:
            self.show_error(str(e))

    def add_at_position(self):
        try:
            value = int(self.add_value.get())
            position = int(self.position_add.get())

            if self.linked_list.add_at_position(value, position):
                self.add_value.set("")
                self.position_add.set("")
                self.update_display()
                self.show_info(f"элемент {value} добавлен на позицию {position}")
            else:
                self.show_error("не удалось добавить элемент")
        except ValueError:
            self.show_error("введите корректоное число")
        except IndexError as e:
            self.show_error(str(e))
        except Exception as e:
            self.show_error(str(e))

    def remove_from_begin(self):
        try:
            if self.linked_list.remove_from_begin():
                self.update_display()
                self.show_info("элемент удален с начала")
        except IndexError as e:
            self.show_error(str(e))
        except Exception as e:
            self.show_error(str(e))

    def remove_from_end(self):
        try:
            if self.linked_list.remove_from_end():
                self.update_display()
                self.show_info("элемент удален с конца")
        except IndexError as e:
            self.show_error(str(e))
        except Exception as e:
            self.show_error(str(e))

    def remove_at_position(self):
        try:
            position = int(self.position_remove.get())
            if self.linked_list.remove_at_position(position):
                self.position_remove.set("")
                self.update_display()
                self.show_info(f"элемент удален с позиции {position}")
        except ValueError:
            self.show_error("введите корректное число")
        except IndexError as e:
            self.show_error(str(e))
        except Exception as e:
            self.show_error(str(e))

    def clear_list(self):
        try:
            if self.linked_list.clear():
                self.update_display()
                self.show_info("список очищен")
        except Exception as e:
            self.show_error(str(e))

    def update_display(self):
        self.list_display.delete(1.0, tk.END)

        if self.linked_list.size == 0:
            self.list_display.insert(1.0, "список пуст")
        else:
            elements = self.linked_list.get_list()
            display_text = f"список ({self.linked_list.size} элементов):\n\n"
            for i, value in enumerate(elements, 1):
                display_text += f"{i}. {value}\n"
            self.list_display.insert(1.0, display_text)

    def show_info(self, message):
        self.info_label.config(text=message)
        self.root.after(3000, lambda: self.info_label.config(text="с богом"))

    def show_error(self, message):
        messagebox.showerror("ошибка", message)
        self.info_label.config(text=f"ошибка: {message}")
        self.root.after(3000, lambda: self.info_label.config(text="верю в тебя брат"))


def main():
    root = tk.Tk()
    app = DoublyLinkedListGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()