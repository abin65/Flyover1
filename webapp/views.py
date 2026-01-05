from django.shortcuts import render, redirect
from django.contrib import messages
from .models import registrationdb, contactdb, Favorite, Feedback
from adminapp.models import institutionsdb
from institution_app.models import Course, Jobdb, Internshipdb, Programdb
from django.db.models import Count



# Create your views here.
def home_page(request):
    institutions = institutionsdb.objects.all()

    favorites_count = 0
    top_courses = []
    top_jobs = []
    top_programs = []
    top_internships = []

    if 'reg_username' in request.session:
        username = request.session['reg_username']

        favorites_count = Favorite.objects.filter(user_name=username).count()

        top_courses = Course.objects.annotate(fav_count=Count('favorite')).filter(fav_count__gt=5).order_by('-fav_count')[:3]

        top_jobs = Jobdb.objects.annotate(
            fav_count=Count('favorite')
        ).filter(
            fav_count__gt=5
        ).order_by('-fav_count')[:3]

        top_programs = Programdb.objects.annotate(
            fav_count=Count('favorite')
        ).filter(
            fav_count__gt=5
        ).order_by('-fav_count')[:3]

        top_internships = Internshipdb.objects.annotate(
            fav_count=Count('favorite')
        ).filter(
            fav_count__gt=5
        ).order_by('-fav_count')[:3]

    return render(request, "home_page.html", {
        "institutions": institutions,
        "favorites_count": favorites_count,
        "top_courses": top_courses,
        "top_jobs": top_jobs,
        "top_programs": top_programs,
        "top_internships": top_internships,
    })


def about_page(request):
    favorites_count = 0
    uname = request.session.get('reg_username')

    if uname:
        favorites_count = Favorite.objects.filter(
            user_name=uname
        ).count()
    return render(request, "about_us.html", {'favorites_count': favorites_count})

def institution_page(request):
    institutions = institutionsdb.objects.all()
    favorites_count = 0
    uname = request.session.get('reg_username')

    if uname:
        favorites_count = Favorite.objects.filter(
            user_name=uname
        ).count()
    return render(request, "institution_page.html", {"institutions": institutions,'favorites_count': favorites_count})

def signup_user(request):
    return render(request,"signup_user.html")

def user_login(request):
    return render(request,"login_user.html")

def signup_user_data(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # Check password match
        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect("signup_user")

        # Check username or email already exists
        if registrationdb.objects.filter(reg_username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect("signup_user")

        if registrationdb.objects.filter(reg_email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect("signup_user")

        # Save
        registrationdb.objects.create(
            reg_username=username,
            reg_email=email,
            reg_password=password,
            reg_confirm_password=confirm_password
        )

        messages.success(request, "Account created successfully!")
        return redirect("user_login")

    return redirect("signup_user")
def user_login_session(request):
    if request.method == "POST":
        us = request.POST.get("username")
        pswd = request.POST.get("password")

        user = registrationdb.objects.filter(reg_username=us, reg_password=pswd).first()

        if user:
            request.session['reg_username'] = us
            request.session['reg_email'] = user.reg_email
            messages.success(request,"successfully login to home page")
            return redirect("home_page")
        else:
            messages.error(request, "Invalid username or password")
            return redirect("user_login")
def user_logout(request):
    request.session.flush()
    return redirect('home_page')

def opportunities_page(request):
    favorites_count = 0
    uname = request.session.get('reg_username')

    if uname:
        favorites_count = Favorite.objects.filter(
            user_name=uname
        ).count()
    return render(request, "opportunities.html",{'favorites_count':favorites_count})
def countries_page(request):
    favorites_count = 0
    uname = request.session.get('reg_username')

    if uname:
        favorites_count = Favorite.objects.filter(
            user_name=uname
        ).count()
    return render(request,"countries.html",{'favorites_count':favorites_count})
def contact_page(request):
    favorites_count = 0
    uname = request.session.get('reg_username')

    if uname:
        favorites_count = Favorite.objects.filter(
            user_name=uname
        ).count()
    return render(request,"contact.html",{'favorites_count':favorites_count})
def contact_data_save(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")
        obj = contactdb(contact_name=name,contact_email=email,contact_subject=subject,contact_message=message)
        obj.save()
        return redirect(contact_page)

def institution_details(request, id):
    # fetch institution normally
    inst = institutionsdb.objects.get(id=id)

    # fetch related data
    courses = Course.objects.filter(institution=inst)
    jobs = Jobdb.objects.filter(institution=inst)
    programs = Programdb.objects.filter(institution=inst)
    internships = Internshipdb.objects.filter(institution=inst)

    context = {
        'inst': inst,
        'courses': courses,
        'jobs': jobs,
        'programs': programs,
        'internships': internships
    }
    return render(request, "institution_details.html", context)

def add_favorite_course(request, course_id):
    if 'reg_username' not in request.session:
        return redirect('user_login')

    username = request.session['reg_username']
    course = Course.objects.get(id=course_id)

    if not Favorite.objects.filter(user_name=username, course=course).exists():
        Favorite.objects.create(
            user_name=username,
            course=course,
            institution=course.institution
        )

    return redirect('institution_details', course.institution.id)



def add_favorite_job(request, job_id):
    if 'reg_username' not in request.session:
        return redirect('user_login')

    username = request.session['reg_username']
    job = Jobdb.objects.get(id=job_id)

    if not Favorite.objects.filter(user_name=username, job=job).exists():
        Favorite.objects.create(
            user_name=username,
            job=job,
            institution=job.institution
        )

    return redirect('institution_details', job.institution.id)

def add_favorite_program(request, program_id):
    if 'reg_username' not in request.session:
        return redirect('user_login')

    username = request.session['reg_username']
    program = Programdb.objects.get(id=program_id)

    if not Favorite.objects.filter(user_name=username, program=program).exists():
        Favorite.objects.create(
            user_name=username,
            program=program,
            institution=program.institution
        )

    return redirect('institution_details', program.institution.id)


def add_favorite_internship(request, internship_id):
    if 'reg_username' not in request.session:
        messages.warning(request, "Please login first")
        return redirect('user_login')

    username = request.session['reg_username']

    internship = Internshipdb.objects.get(id=internship_id)

    # check already added or not
    exists = Favorite.objects.filter(
        user_name=username,
        internship=internship
    ).exists()

    if exists:
        messages.info(request, "Internship already in favorites")
    else:
        Favorite.objects.create(
            user_name=username,
            internship=internship,
            institution=internship.institution
        )
        messages.success(request, "Internship added to favorites")

    return redirect('institution_details', internship.institution.id)


def favorites_page(request):
    if 'reg_username' not in request.session:
        return redirect('user_login')

    favorites = Favorite.objects.filter(
        user_name=request.session['reg_username']
    )

    favorites_count = favorites.count()

    return render(request, "favorites.html", {
        "favorites": favorites,
        "favorites_count": favorites_count
    })

def add_feedback(request, institution_id):
    if "reg_username" not in request.session:
        return redirect('user_login')

    institution = institutionsdb.objects.get(id=institution_id)

    if request.method == "POST":
        rating = request.POST.get("rating")
        comment = request.POST.get("comment")

        Feedback.objects.create(
            user_name=request.session["reg_username"],
            institution=institution,
            rating=rating,
            comment=comment
        )

    return redirect('institution_details', institution_id)

def remove_favorite(request, fav_id):
    if 'reg_username' not in request.session:
        return redirect('user_login')

    username = request.session['reg_username']

    Favorite.objects.filter(
        id=fav_id,
        user_name=username
    ).delete()

    messages.success(request, "Removed from favorites")
    return redirect('favorites_page')






