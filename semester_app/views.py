from django.shortcuts import render

def home(request):

    timetable = [
        {
            'day': 'Monday',
            'subjects': ['Python', 'Maths', 'English', 'Physics', 'DLC']
        },
        {
            'day': 'Tuesday',
            'subjects': ['Maths', 'Python', 'DLC', 'English', 'Physics']
        },
        {
            'day': 'Wednesday',
            'subjects': ['Physics', 'DLC', 'Python', 'Maths', 'English']
        },
        {
            'day': 'Thursday',
            'subjects': ['English', 'Physics', 'Maths', 'Python', 'DLC']
        },
        {
            'day': 'Friday',
            'subjects': ['DLC', 'English', 'Physics', 'Python', 'Maths']
        },
    ]

    return render(request, 'semester_app/timetable.html', {
        'timetable': timetable
    })