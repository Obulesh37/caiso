from django.shortcuts import render
from django.views.decorators.http import require_http_methods
import math

@require_http_methods(["GET", "POST"])
def home(request):
    return render(request, 'home.html')

@require_http_methods(["GET", "POST"])
def calculator(request):
    result = None
    if request.method == 'POST':
        try:
            n1 = float(request.POST['num1'])
            n2 = float(request.POST['num2'])
            op = request.POST['operation']

            if op == '+':
                result = n1 + n2
            elif op == '-':
                result = n1 - n2
            elif op == '*':
                result = n1 * n2
            elif op == '/':
                result = n1 / n2 if n2 != 0 else 'Error: ÷0'
        except Exception:
            result = 'Invalid input'

    return render(request, 'calculator.html', {'result': result})

@require_http_methods(["GET", "POST"])
def even_odd(request):
    result = None
    if request.method == 'POST':
        try:
            num = int(request.POST['number'])
            result = f"{num} is {'Even' if num % 2 == 0 else 'Odd'}"
        except ValueError:
            result = 'Please enter an integer'

    return render(request, 'evenodd.html', {'result': result})

@require_http_methods(["GET", "POST"])
def factorial(request):
    result = None
    if request.method == 'POST':
        try:
            n = int(request.POST.get('number', 0))
            if n < 0:
                result = 'Factorial not defined for negative numbers'
            else:
                result = math.factorial(n)
        except ValueError:
            result = 'Enter a valid integer'

    return render(request, 'factorial.html', {'result': result})
def fibonacci(request):
    result = 0
    if request.method == 'POST':
        try:
            n = int(request.POST.get('number', 0))
            if n < 0:
                result = 'Fibonacci not defined for negative numbers'
            else:
                a, b = 0, 1
                for _ in range(n):
                    a, b = b, a + b
                result = a
        except ValueError:
            result = 'Enter a valid integer'
    return render(request, 'fibonacci.html', {'result': result})
def bmi(request):
    bmi_r=0
    category=""
    if request.method == 'POST':
        try:
            weight = float(request.POST['weight'])
            height_cm = float(request.POST['height'])
            if height_cm <= 0 or weight <= 0:
                raise ValueError
            height_m = height_cm / 100
            bmi_r = round(weight / (height_m ** 2), 2)
            if bmi_r < 18.5:
                category = 'Underweight'
            elif bmi_r < 25:
                category = 'Normal'
            elif bmi_r < 30:
                category = 'Overweight'
            else:
                category = 'Obese'
        except:
            bmi_r = 'Invalid input'
            category = 'Error'

    return render(request, 'bmi.html', {
        'bmi': bmi_r,
        'category': category
    })

import math

@require_http_methods(["GET", "POST"])
def prime_checker(request):
    result = 0
    is_prime = ""

    if request.method == 'POST':
        try:
            num = int(request.POST['number'])
            if num <= 1:
                result = f"{num} is NOT a prime number"
                is_prime = False
            elif num == 2:
                result = f"{num} is a prime number"
                is_prime = True
            elif num % 2 == 0:
                result = f"{num} is NOT a prime number (divisible by 2)"
                is_prime = False
            else:
                # Check odd divisors up to sqrt(n)
                is_prime = True
                for i in range(3, int(math.sqrt(num)) + 1, 2):
                    if num % i == 0:
                        result = f"{num} is NOT a prime number (divisible by {i})"
                        is_prime = False
                        break
                if is_prime:
                    result = f"{num} is a prime number"
        except ValueError:
            result = "Error: Please enter a valid integer"
            is_prime = False

    return render(request, 'prime.html', {
        'result': result,
        'is_prime': is_prime
    })


from datetime import datetime
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
@require_http_methods(["GET", "POST"])
def age_calculator(request):
    age = None
    birth_date = None

    if request.method == 'POST':
        try:
            birth_str = request.POST['birth_date']
            birth_date = datetime.strptime(birth_str, '%Y-%m-%d').date()
            today = datetime.today().date()

            if birth_date > today:
                age = "Error: Birth date cannot be in the future"
            else:
                years = today.year - birth_date.year
                months = today.month - birth_date.month
                days = today.day - birth_date.day

                if days < 0:
                    months -= 1
                    days += (today.replace(day=1) - today.replace(day=1, month=today.month-1 if today.month > 1 else 12, year=today.year-1 if today.month == 1 else today.year)).days
                if months < 0:
                    years -= 1
                    months += 12

                age = f"{years} years, {months} months, {days} days"
        except ValueError as e:
            age = "Error: Please enter a valid date"

    return render(request, 'age.html', {
        'age': age,
        'birth_date': request.POST.get('birth_date') if request.method == 'POST' else ''
    })

def simple_interest(request):
    result = None
    principal = rate = time = None

    if request.method == 'POST':
        try:
            principal = float(request.POST.get('principal', 0))
            rate = float(request.POST.get('rate', 0))
            time = float(request.POST.get('time', 0))

            if principal <= 0 or rate <= 0 or time <= 0:
                result = {"error": "All values must be greater than 0"}
            elif rate > 100:
                result = {"error": "Rate cannot exceed 100%"}
            else:
                si = (principal * rate * time) / 100
                total = principal + si
                result = {
                    "si": round(si, 2),
                    "total": round(total, 2),
                    "formula": f"(${principal} × {rate}% × {time}) / 100"
                }
        except ValueError:
            result = {"error": "Please enter valid numbers only"}

    return render(request, 'simple_interest.html', {
        'result': result,
        'principal': principal,
        'rate': rate,
        'time': time
    })
from django.shortcuts import render
from django.views.decorators.http import require_http_methods

@require_http_methods(["GET", "POST"])
def table_generator(request):
    table = None
    number = rows = None

    if request.method == 'POST':
        try:
            number = int(request.POST.get('number', 0))
            rows = int(request.POST.get('rows', 10))

            if number <= 0 or rows <= 0:
                table = {"error": "Both number and rows must be positive"}
            elif number > 1000 or rows > 100:
                table = {"error": "Number ≤ 1000, Rows ≤ 100 for performance"}
            else:
                # Generate multiplication table
                table = {
                    "number": number,
                    "rows": rows,
                    "data": [
                        {"multiplier": i, "result": number * i}
                        for i in range(1, rows + 1)
                    ]
                }
        except ValueError:
            table = {"error": "Please enter valid integers"}

    return render(request, 'table.html', {
        'table': table,
        'number': number,
        'rows': rows
    })

def cube_calculator(request):
    result = None
    number = None

    if request.method == 'POST':
        try:
            number = float(request.POST.get('number', 0))
            if number == 0:
                result = {"cube": 0, "formula": "0³ = 0"}
            else:
                cube = number ** 3
                result = {
                    "number": number,
                    "cube": round(cube, 6),
                    "formula": f"{number}³ = {round(cube, 6)}"
                }
        except ValueError:
            result = {"error": "Please enter a valid number"}

    return render(request, 'cube.html', {
        'result': result,
        'number': number
    })
from django.shortcuts import render
from django.views.decorators.http import require_http_methods

@require_http_methods(["GET", "POST"])
def square_calculator(request):
    result = None
    number = None

    if request.method == 'POST':
        try:
            number = float(request.POST.get('number', 0))
            square = number ** 2
            result = {
                "number": number,
                "square": round(square, 6),
                "formula": f"{number}² = {round(square, 6)}"
            }
        except ValueError:
            result = {"error": "Please enter a valid number"}

    return render(request, 'square.html', {
        'result': result,
        'number': number
    })


# love/views.py
from django.shortcuts import render
import random

def love_calculator(request):
    result = None

    if request.method == "POST":
        name1 = request.POST.get("name1", "").strip()
        name2 = request.POST.get("name2", "").strip()

        if name1 and name2:
            # Make it fun & unpredictable
            random.seed(name1.lower() + name2.lower() + "love")  # Same names = same result
            percentage = random.randint(1, 100)

            # Fun messages based on percentage
            if percentage <= 20:
                message = "Oops! Better as friends"
                emoji = "confused"
                color = "danger"
            elif percentage <= 40:
                message = "There's a spark... maybe?"
                emoji = "thinking"
                color = "warning"
            elif percentage <= 60:
                message = "Good chemistry! Keep going"
                emoji = "smiling-face-with-hearts"
                color = "info"
            elif percentage <= 80:
                message = "Strong connection! So cute"
                emoji = "heart-eyes"
                color = "primary"
            else:
                message = "Perfect Match! Soulmates"
                emoji = "two-hearts"
                color = "success"

            result = {
                "name1": name1,
                "name2": name2,
                "percentage": percentage,
                "message": message,
                "emoji": emoji,
                "color": color,
            }

    return render(request, 'love_calculator.html', {
        'result': result
    })
def about(request):
    return render(request, 'about.html')

import math

def compound_interest(request):
    result = None

    if request.method == "POST":
        try:
            principal = float(request.POST.get("principal", 0))
            rate = float(request.POST.get("rate", 0))
            time = float(request.POST.get("time", 0))
            n = int(request.POST.get("n", 1))  # compounding frequency

            if principal > 0 and rate >= 0 and time > 0 and n > 0:
                amount = principal * math.pow((1 + rate/(n*100)), n*time)
                interest = amount - principal

                result = {
                    "principal": principal,
                    "rate": rate,
                    "time": time,
                    "n": n,
                    "interest": round(interest, 2),
                    "amount": round(amount, 2)
                }
        except:
            pass

    return render(request, 'compound_interest.html', {'result': result})

# sleep/views.py
from django.shortcuts import render
from datetime import datetime, timedelta

def sleep_calculator(request):
    result = None

    if request.method == "POST":
        wake_time = request.POST.get("wake_time")
        if wake_time:
            try:
                # Parse the wake-up time (e.g., "07:30")
                wake_hour, wake_min = map(int, wake_time.split(":"))
                wake_dt = datetime.now().replace(hour=wake_hour, minute=wake_min, second=0, microsecond=0)

                # Average time to fall asleep
                fall_asleep = timedelta(minutes=15)

                # Each sleep cycle ≈ 90 minutes. Best to wake up at the end of a cycle
                cycles = [6, 5, 4, 3]  # 9h, 7.5h, 6h, 4.5h (most popular)

                suggestions = []
                for cycle in cycles:
                    sleep_duration = timedelta(hours=cycle * 1.5)  # 1 cycle = 90 min
                    sleep_time = wake_dt - sleep_duration - fall_asleep

                    # Format nicely
                    suggestions.append({
                        "cycles": cycle,
                        "hours": cycle * 1.5,
                        "sleep_time": sleep_time.strftime("%I:%M %p").lstrip("0"),
                        "note": "Recommended" if cycle in [5, 6] else ""
                    })

                result = {
                    "wake_time": wake_time,
                    "suggestions": suggestions
                }
            except:
                pass

    return render(request, 'sleep_calculator.html', {'result': result})

# flames/views.py
from django.shortcuts import render

def flames(request):
    result = None

    if request.method == "POST":
        name1 = request.POST.get("name1", "").strip().lower().replace(" ", "")
        name2 = request.POST.get("name2", "").strip().lower().replace(" ", "")

        if name1 and name2 and name1 != name2:
            # Remove common letters
            for char in name1:
                if char in name2:
                    name1 = name1.replace(char, "", 1)
                    name2 = name2.replace(char, "", 1)

            count = len(name1) + len(name2)

            # FLAMES logic
            flames = list("FLAMES")
            while len(flames) > 1:
                index = (count % len(flames)) - 1
                if index >= 0:
                    flames = flames[index+1:] + flames[:index]
                else:
                    flames = flames[:len(flames)-1]

            relation = {
                'F': ('Friends', 'Best friends forever!', 'bg-info'),
                'L': ('Love', 'True love is in the air!', 'bg-danger'),
                'A': ('Affection', 'Sweet and caring bond', 'bg-pink'),
                'M': ('Marriage', 'Wedding bells soon?', 'bg-warning'),
                'E': ('Enemy', 'Stay away from each other!', 'bg-dark'),
                'S': ('Sibling', 'Like brother/sister', 'bg-primary')
            }

            key = flames[0]
            result = {
                "name1": request.POST.get("name1"),
                "name2": request.POST.get("name2"),
                "letter": key,
                "relation": relation[key][0],
                "message": relation[key][1],
                "color": relation[key][2],
                "count": count
            }

    return render(request, 'flames.html', {'result': result})