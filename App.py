from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>🚜 ЭкскаваторСервис PRO</title>

<!-- Google Font -->
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;800&display=swap" rel="stylesheet">

<style>
body {
    font-family: 'Montserrat', sans-serif;
    margin: 0;
    background: #f7f8fa;
    color: #222;
}

header {
    background: linear-gradient(120deg, #111, #3a3a3a);
    color: white;
    text-align: center;
    padding: 70px 20px;
}

header h1 {
    margin: 0;
    font-size: 42px;
    font-weight: 800;
    letter-spacing: 1px;
}

header p {
    font-size: 18px;
    opacity: 0.85;
    margin-top: 10px;
}

.container {
    max-width: 1100px;
    margin: auto;
    padding: 30px 20px;
}

.card {
    background: white;
    padding: 30px;
    margin-top: 25px;
    border-radius: 18px;
    box-shadow: 0 10px 25px rgba(0,0,0,0.06);
    transition: 0.3s;
}

.card:hover {
    transform: translateY(-5px);
}

h2 {
    margin-top: 0;
    font-weight: 700;
}

.features {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 20px;
    margin-top: 15px;
}

.feature {
    background: #fff8ef;
    padding: 15px;
    border-radius: 12px;
    font-weight: 500;
}

.table-wrapper {
    overflow-x: auto;
}

table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 15px;
}

th, td {
    padding: 14px;
    border: 1px solid #eee;
    text-align: center;
}

th {
    background: #ff9800;
    color: white;
    font-weight: 600;
}

tr:hover {
    background: #fafafa;
}

.phone {
    font-size: 30px;
    font-weight: 800;
    color: #ff9800;
    margin: 10px 0;
}

.footer {
    text-align: center;
    padding: 25px;
    background: #111;
    color: white;
    margin-top: 40px;
    font-size: 14px;
}

</style>
</head>

<body>

<header>
<h1>🚜 ЭкскаваторСервис PRO</h1>
<p>Аренда спецтехники • Быстро • Надежно • 24/7</p>
</header>

<div class="container">

<div class="card">
<h2>📞 Связаться с нами</h2>
<p class="phone">+7 (999) 123-45-67</p>
<p>Звоните прямо сейчас — подберем технику за 5 минут</p>
</div>

<div class="card">
<h2>🏗 О компании</h2>
<p>Мы работаем более 10 лет и предоставляем профессиональную спецтехнику для любых задач.</p>
<div class="features">
<div class="feature">✔ Быстрая подача техники</div>
<div class="feature">✔ Опытные операторы</div>
<div class="feature">✔ Работаем 24/7</div>
<div class="feature">✔ Собственный автопарк</div>
</div>
</div>

<div class="card">
<h2>⚙️ Наши услуги</h2>
<ul>
<li>Земляные работы любой сложности</li>
<li>Копка траншей и котлованов</li>
<li>Погрузка и разгрузка</li>
<li>Перевозка техники и материалов</li>
</ul>
</div>

<div class="card">
<h2>💰 Прайс</h2>
<div class="table-wrapper">
<table>
<tr>
<th>Техника</th>
<th>Без НДС</th>
<th>С НДС</th>
<th>Описание</th>
</tr>

<tr>
<td>Телескопический погрузчик</td>
<td>100 руб/час</td>
<td>120 руб/час</td>
<td>3–4 т, вылет 13–16 м</td>
</tr>

<tr>
<td>Мини экскаватор</td>
<td>80 руб/час</td>
<td>100 руб/час</td>
<td>Для сложных участков</td>
</tr>

<tr>
<td>Трал</td>
<td colspan="2">По согласованию</td>
<td>Перевозка техники</td>
</tr>

<tr>
<td>Самосвал</td>
<td>3.8 руб/км</td>
<td>3.8 руб/км</td>
<td>20 м³</td>
</tr>

<tr>
<td>Вольво с манипулятором</td>
<td colspan="2">По согласованию</td>
<td>6 т, манипулятор 1.5 т</td>
</tr>

<tr>
<td>Автовышка</td>
<td>100 руб/час</td>
<td>120 руб/час</td>
<td>До 25 тонн</td>
</tr>

</table>
</div>
</div>

</div>

<div class="footer">
© 2026 ЭкскаваторСервис PRO
</div>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML)

if __name__ == '__main__':
    app.run(debug=True)
