from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = "super_secret_key"

# =======================
# Данные викторины
# =======================

quiz_data = {
    "Биология": [
        {"question": "Что изучает ботаника?", "answer": "Растения", "hint": "Живые организмы, но не животные"},
        {"question": "Главный орган дыхания человека?", "answer": "Легкие", "hint": "Внутри грудной клетки"},
        {"question": "Клетка – это?", "answer": "Единица жизни", "hint": "Основной строительный блок организма"},
        {"question": "Что такое хромосомы?", "answer": "Генетический материал", "hint": "ДНК"},
        {"question": "Кровь человека красная из-за?", "answer": "Гемоглобин", "hint": "Белок с железом"},
        {"question": "Что такое фотосинтез?", "answer": "Процесс превращения света в энергию", "hint": "Растения делают это"},
        {"question": "Органы чувств человека?", "answer": "Глаза, уши, нос, язык, кожа", "hint": "5 штук"},
        {"question": "Основной газ для дыхания?", "answer": "Кислород", "hint": "O2"},
        {"question": "Самый большой орган человека?", "answer": "Кожа", "hint": "Покрывает тело"},
        {"question": "Что изучает зоология?", "answer": "Животных", "hint": "Не растения"}
    ],
    "Литература": [
        {"question": "Автор 'Войны и мира'?", "answer": "Толстой", "hint": "Русский классик"},
        {"question": "Автор 'Евгений Онегин'?", "answer": "Пушкин", "hint": "Основоположник русской литературы"},
        {"question": "Что такое эпос?", "answer": "Поэма", "hint": "Длинное произведение"},
        {"question": "Главный герой 'Преступления и наказания'?", "answer": "Родион Раскольников", "hint": "Русский роман"},
        {"question": "Автор 'Мертвых душ'?", "answer": "Гоголь", "hint": "Сатирическая проза"},
        {"question": "Автор 'Анна Каренина'?", "answer": "Толстой", "hint": "Русский роман"},
        {"question": "Жанр 'Сказка'?", "answer": "Литературное произведение с вымышленными событиями", "hint": "Для детей"},
        {"question": "Автор 'Преступление и наказание'?", "answer": "Достоевский", "hint": "Психологический роман"},
        {"question": "Рифма – это?", "answer": "Созвучие концов слов", "hint": "Стихи"},
        {"question": "Основной герой 'Мцыри'?", "answer": "Мцыри", "hint": "Поэма Лермонтова"}
    ],
    "География": [
        {"question": "Самый большой океан?", "answer": "Тихий", "hint": "Самый большой"},
        {"question": "Столица Франции?", "answer": "Париж", "hint": "Эйфелева башня"},
        {"question": "Самая длинная река?", "answer": "Нил", "hint": "Африка"},
        {"question": "Самая высокая гора?", "answer": "Эверест", "hint": "Гималаи"},
        {"question": "Столица Японии?", "answer": "Токио", "hint": "Азия"},
        {"question": "Самый большой материк?", "answer": "Евразия", "hint": "2 части света"},
        {"question": "Пустыня в Африке?", "answer": "Сахара", "hint": "Очень жарко"},
        {"question": "Столица Германии?", "answer": "Берлин", "hint": "Европа"},
        {"question": "Самое глубокое озеро?", "answer": "Байкал", "hint": "Россия"},
        {"question": "Где находится Бразилия?", "answer": "Южная Америка", "hint": "Континент"}
    ],
"Информатика": [
    {
        "question": "Что делает функция print() в Python?",
        "options": ["Ввод данных", "Вывод данных", "Удаление данных", "Сохранение данных"],
        "hint": "Эта функция показывает результат на экране",
        "answer": "Вывод данных"
    },
    {
        "question": "Какой тип данных у числа 3.14?",
        "options": ["int", "float", "str", "bool"],
        "hint": "Это число с дробной частью",
        "answer": "float"
    },
    {
        "question": "Как создать список в Python?",
        "options": ["{}", "[]", "()", "<>"],
        "hint": "Используются квадратные скобки",
        "answer": "[]"
    },
    {
        "question": "Что выведет print(2 + 3 * 2)?",
        "options": ["10", "8", "12", "7"],
        "hint": "Сначала выполняется умножение",
        "answer": "8"
    },
    {
        "question": "Как обозначается комментарий в Python?",
        "options": ["//", "#", "/* */", "--"],
        "hint": "Один специальный символ в начале строки",
        "answer": "#"
    },
    {
        "question": "Какой оператор используется для сравнения?",
        "options": ["=", "==", "+", "*"],
        "hint": "Используется двойной знак равенства",
        "answer": "=="
    },
    {
        "question": "Что делает функция len()?",
        "options": ["Считает сумму", "Возвращает длину", "Удаляет элементы", "Сортирует"],
        "hint": "Показывает количество элементов",
        "answer": "Возвращает длину"
    },
    {
        "question": "Как создать переменную в Python?",
        "options": ["var x = 5", "x := 5", "x = 5", "let x = 5"],
        "hint": "Просто присваивание через =",
        "answer": "x = 5"
    },
    {
        "question": "Что выведет print('Hello' + 'World')?",
        "options": ["Hello World", "HelloWorld", "Ошибка", "Hello+World"],
        "hint": "Строки соединяются без пробела",
        "answer": "HelloWorld"
    },
    {
        "question": "Какой тип данных у True?",
        "options": ["int", "str", "bool", "float"],
        "hint": "Логическое значение",
        "answer": "bool"
    }
],

"English": [
    {
        "question": "She ___ a student.",
        "options": ["is", "are", "am", "be"],
        "hint": "Используется с she/he/it",
        "answer": "is"
    },
    {
        "question": "Переведи: I like programming",
        "options": ["Я люблю программирование", "Я программирую", "Я делаю программирование", "Я программист"],
        "hint": "Слово like означает 'любить'",
        "answer": "Я люблю программирование"
    },
    {
        "question": "___ apple",
        "options": ["a", "an", "the", "no article"],
        "hint": "Перед гласной используется особый артикль",
        "answer": "an"
    },
    {
        "question": "What does 'computer' mean?",
        "options": ["Компьютер", "Телефон", "Книга", "Учитель"],
        "hint": "Это техника для работы и игр",
        "answer": "Компьютер"
    },
    {
        "question": "Plural of 'child'?",
        "options": ["childs", "children", "childes", "childrens"],
        "hint": "Неправильная форма множественного числа",
        "answer": "children"
    },
    {
        "question": "They ___ playing football.",
        "options": ["is", "are", "am", "be"],
        "hint": "Используется с they",
        "answer": "are"
    },
    {
        "question": "He ___ a book.",
        "options": ["read", "reads", "reading", "is read"],
        "hint": "В Present Simple добавляется -s",
        "answer": "reads"
    },
    {
        "question": "I ___ to school every day.",
        "options": ["go", "goes", "going", "gone"],
        "hint": "С I используется базовая форма",
        "answer": "go"
    },
    {
        "question": "Opposite of 'big'?",
        "options": ["small", "long", "fast", "high"],
        "hint": "Противоположное значение — маленький",
        "answer": "small"
    },
    {
        "question": "Which is a noun?",
        "options": ["run", "quickly", "book", "happy"],
        "hint": "Это предмет",
        "answer": "book"
    }
]
}


# =======================
# Главная страница
# =======================

@app.route("/")
def index():
    return render_template("index.html", subjects=list(quiz_data.keys()))

# =======================
# Викторина
# =======================

@app.route("/quiz/<subject>", methods=["GET", "POST"])
def quiz(subject):

    if subject not in quiz_data:
        return redirect(url_for("index"))

    if "subject" not in session or session["subject"] != subject:
        session.clear()
        session["subject"] = subject

    if "stats" not in session:
        session["stats"] = {
            "correct": 0,
            "errors": 0,
            "attempts": {},
            "wrong_questions": [],
            "answered": []
        }

    if "current_question" not in session:
        remaining = [q for q in quiz_data[subject]
                     if q["question"] not in session["stats"]["answered"]]

        if not remaining:
            return redirect(url_for("result"))

        session["current_question"] = random.choice(remaining)

    question = session["current_question"]
    message = ""
    hint = ""

    if request.method == "POST":
        user_answer = request.form.get("answer", "").strip()
        correct_answer = question["answer"]
        q_text = question["question"]

        session["stats"]["attempts"][q_text] = session["stats"]["attempts"].get(q_text, 0) + 1

        if user_answer.lower() == correct_answer.lower():
            if q_text not in session["stats"]["answered"]:
                session["stats"]["correct"] += 1
                session["stats"]["answered"].append(q_text)

            message = "✅ Правильно!"
            session.pop("current_question", None)
            session.modified = True
            return redirect(url_for("quiz", subject=subject))

        else:
            session["stats"]["errors"] += 1
            hint = question["hint"]

            session["stats"]["wrong_questions"].append({
                "question": q_text,
                "your_answer": user_answer,
                "correct_answer": correct_answer,
                "hint": hint
            })

            message = f"❌ Неверно! Подсказка: {hint}"

            session["stats"]["answered"].append(q_text)
            session.pop("current_question", None)
            session.modified = True
            return redirect(url_for("quiz", subject=subject))

    return render_template("quiz.html",
                           subject=subject,
                           question=question,
                           message=message,
                           hint=question["hint"],
                           stats=session["stats"])

# =======================
# Результат
# =======================

@app.route("/result")
def result():
    return render_template("result.html", stats=session.get("stats", {}))

# =======================

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)