import customtkinter as ctk


ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("600x600")
app.title("AI Assistant")

# ==========================================================
# 1. Заголовок внутри окна (по центру)
# ==========================================================
label_title = ctk.CTkLabel(
    app,
    text="AI Assistant Hub",
    font=("Arial", 28, "bold"),  # Крупный шрифт
)
label_title.pack(pady=(50, 5))  # Отступ сверху 50px, снизу 5px

label_subtitle = ctk.CTkLabel(
    app,
    text="Поработаем?",
    font=("Arial", 16),  # Шрифт поменьше
)
label_subtitle.pack(pady=(0, 30))  # Отступ снизу 30px

# ==========================================================
# 2. Контейнер для кнопок (чтобы центрировать вертикально)
# ==========================================================
# Создаем фрейм, который будет растягиваться и центрировать кнопки внутри себя
button_frame = ctk.CTkFrame(app, fg_color="transparent")
button_frame.pack(fill="both", expand=True, padx=20, pady=10)

# ==========================================================
# 3-5. Кнопки: одинаковый текст, размер, отступы
# ==========================================================
# Общие настройки для всех кнопок, чтобы не дублировать код
btn_kwargs = {
    "width": 400,  # Одинаковая ширина
    "height": 50,  # Одинаковая высота
    "corner_radius": 8,  # Скругление (чтобы не были слишком квадратными)
    "fg_color": "transparent",  # Прозрачный фон
    "border_width": 2,  # Толстая рамка
    "border_color": "#F5A623",  # Оранжевая рамка
    "text_color": "#F5A623",  # Оранжевый текст
    "hover_color": "#553A12",  # Темный фон при наведении
    "font": ("Arial", 14),  # Шрифт для кнопок
}

# Кнопка 1
btn_continue = ctk.CTkButton(button_frame, text="Продолжить", **btn_kwargs)
# pack(expand=True) позволяет фрейму и кнопкам занять свободное место
btn_continue.pack(pady=10, expand=True)

# Кнопка 2
btn_new = ctk.CTkButton(button_frame, text="Новый проект", **btn_kwargs)
btn_new.pack(pady=10, expand=True)

# Кнопка 3
btn_select = ctk.CTkButton(button_frame, text="Выбрать проект", **btn_kwargs)
btn_select.pack(pady=10, expand=True)

# Кнопка 4
btn_load = ctk.CTkButton(button_frame, text="Загрузить", **btn_kwargs)
btn_load.pack(pady=10, expand=True)

# Кнопка 5
btn_chat = ctk.CTkButton(button_frame, text="Чат", **btn_kwargs)
btn_chat.pack(pady=10, expand=True)

# Запуск
app.mainloop()
