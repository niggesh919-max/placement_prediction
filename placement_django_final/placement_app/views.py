from django.shortcuts import render
import os, pickle

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_FILE = os.path.join(BASE_DIR, 'model.pkl')

with open(MODEL_FILE, 'rb') as f:
    MODEL = pickle.load(f)

THR = MODEL['thresholds']  # cgpa, skills, attendance

def index(request):
    return render(request, 'home.html', {'thr': THR})

def predict(request):
    if request.method == 'POST':
        try:
            cgpa = float(request.POST.get('cgpa', 6.0))
            skills = float(request.POST.get('skills', 5.0))
            attendance = float(request.POST.get('attendance', 6.0))
            placed = (cgpa >= THR['cgpa'] and skills >= THR['skills'] and attendance >= THR['attendance'])
            result = "Placed" if placed else "Not Placed"
            score = (
                (cgpa / (THR['cgpa'] or 1)) * 0.4 +
                (skills / (THR['skills'] or 1)) * 0.3 +
                (attendance / (THR['attendance'] or 1)) * 0.3
            )
            score = round(min(score, 2.0) / 2.0 * 100, 2)
            ctx = {'result': result, 'score': score, 'thr': THR, 'inp': {'cgpa': cgpa, 'skills': skills, 'attendance': attendance}}
            return render(request, 'result.html', ctx)
        except Exception as e:
            return render(request, 'result.html', {'result': f'Error: {e}', 'thr': THR})
    return render(request, 'home.html', {'thr': THR})
