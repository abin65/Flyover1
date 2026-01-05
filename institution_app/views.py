from django.shortcuts import render, redirect
from django.core.files.storage import FileSystemStorage
from django.utils.datastructures import MultiValueDictKeyError
from django.contrib import messages
from adminapp.models import institutionsdb
from institution_app.models import Course, Jobdb, Programdb, Internshipdb

# Create your views here.

def int_index_page(request):
    return render(request,"institution_index_page.html")
def institution_login(request):
    return render(request,"institution_login.html")
def institution_login_check(request):
    if request.method == "POST":
        name = request.POST.get("name")
        password = request.POST.get("password")
        try:
            inst = institutionsdb.objects.get(institution_name=name, institution_password=password)
            # store inst.id in session
            request.session['institution_id'] = inst.id
            return redirect('institution_dashboard')
        except:
            return render(request, "institution_login.html", {"error": "Invalid username or password"})
def institution_dashboard(request):
    if "institution_id" not in request.session:
        return redirect("institution_login")
    inst_id = request.session["institution_id"]
    inst = institutionsdb.objects.get(id=inst_id)
    return render(request, "institution_index_page.html", {"inst": inst})

def institution_profile(request):
    # check if not logged in
    if "institution_id" not in request.session:
        return redirect("institution_login")

    # get specific logged institution
    inst = institutionsdb.objects.get(id=request.session["institution_id"])
    return render(request, "institution_profile.html", {"inst": inst})
def add_course(request):
    if request.method == "POST":
        inst_id = request.session.get("institution_id")
        inst = institutionsdb.objects.get(id=inst_id)

        course_name = request.POST.get("course_name")
        course_description = request.POST.get("course_description")
        course_duration = request.POST.get("course_duration")
        course_fees = request.POST.get("course_fees")
        course_image = request.FILES.get("course_image")  # ⭐ image

        Course.objects.create(
            institution=inst,
            course_name=course_name,
            course_description=course_description,
            course_duration=course_duration,
            course_fees=course_fees,
            course_image=course_image
        )

        messages.success(request, "Course Added Successfully!")
        return redirect("add_course")

    return render(request, "add_course.html")

def view_courses(request):
    if "institution_id" not in request.session:
        return redirect("institution_login")

    inst_id = request.session.get("institution_id")
    inst = institutionsdb.objects.get(id=inst_id)

    courses = Course.objects.filter(institution=inst)

    return render(request, "view_courses.html", {"courses": courses, "inst": inst})
def edit_course(request, course_id):
    if "institution_id" not in request.session:
        return redirect("institution_login")

    course = Course.objects.get(id=course_id)

    if request.method == "POST":
        course.course_name = request.POST.get("course_name")
        course.course_description = request.POST.get("course_description")
        course.course_duration = request.POST.get("course_duration")
        course.course_fees = request.POST.get("course_fees")

        # 👇 IMAGE UPDATE
        if request.FILES.get("course_image"):
            course.course_image = request.FILES["course_image"]

        course.save()
        messages.success(request, "Course Updated Successfully!")
        return redirect("view_courses")

    return render(request, "edit_course.html", {"course": course})
def delete_course(request, course_id):
    if "institution_id" not in request.session:
        return redirect("institution_login")

    inst_id = request.session["institution_id"]

    try:
        course = Course.objects.get(id=course_id, institution_id=inst_id)
        course.delete()
        messages.success(request, "Course deleted successfully!")
    except Course.DoesNotExist:
        messages.error(request, "Course not found or permission denied!")

    return redirect("view_courses")



def add_job(request):
    # Check login session
    if "institution_id" not in request.session:
        return redirect("institution_login")

    if request.method == "POST":
        inst_id = request.session.get("institution_id")
        inst = institutionsdb.objects.get(id=inst_id)

        job_title = request.POST.get("title")
        job_description = request.POST.get("description")
        job_location = request.POST.get("location")
        job_type = request.POST.get("type")
        salary = request.POST.get("salary")
        deadline = request.POST.get("deadline")
        job_image = request.FILES.get("image")

        Jobdb.objects.create(
            institution=inst,
            job_title=job_title,
            job_description=job_description,
            job_location=job_location,
            job_type=job_type,
            job_salary=salary,
            deadline=deadline,
            job_image=job_image
        )

        messages.success(request, "Job Added Successfully!")
        return redirect("add_job")  # stay in page after save

    return render(request, "add_job.html")
def view_jobs(request):
    if "institution_id" not in request.session:
        return redirect("institution_login")

    inst_id = request.session["institution_id"]
    inst = institutionsdb.objects.get(id=inst_id)

    jobs = Jobdb.objects.filter(institution=inst).order_by('-created_date')

    return render(request, "view_job.html", {"jobs": jobs})
def edit_job(request, job_id):
    if "institution_id" not in request.session:
        return redirect("institution_login")

    job = Jobdb.objects.get(id=job_id)

    if request.method == "POST":
        job.job_title = request.POST.get("title")
        job.job_description = request.POST.get("description")
        job.job_location = request.POST.get("location")
        job.job_type = request.POST.get("type")
        job.job_salary = request.POST.get("salary")
        job.deadline = request.POST.get("deadline")

        # update image only if new one given
        if request.FILES.get("image"):
            job.job_image = request.FILES.get("image")

        job.save()
        messages.success(request, "Job Updated Successfully!")
        return redirect("view_jobs")

    return render(request, "edit_job.html", {"job": job})
def delete_job(request, job_id):
    if "institution_id" not in request.session:
        return redirect("institution_login")

    inst_id = request.session["institution_id"]

    try:
        job = Jobdb.objects.get(id=job_id, institution_id=inst_id)
        job.delete()
        messages.success(request, "Job deleted successfully!")
    except Jobdb.DoesNotExist:
        messages.error(request, "Job not found or permission denied!")

    return redirect("view_jobs")

def add_program(request):

    if "institution_id" not in request.session:
        return redirect("institution_login")

    if request.method == "POST":

        inst = institutionsdb.objects.get(id=request.session["institution_id"])

        name = request.POST.get("name")
        desc = request.POST.get("description")
        duration = request.POST.get("duration")
        fee = request.POST.get("fee")
        img = request.FILES.get("image")

        Programdb.objects.create(
            institution=inst,
            program_name=name,
            program_description=desc,
            program_duration=duration,
            program_fee=fee,
            program_image=img
        )

        messages.success(request, "Program added successfully!")
        return redirect("add_program")

    return render(request, "add_program.html")
def view_programs(request):
    if "institution_id" not in request.session:
        return redirect("institution_login")

    inst_id = request.session["institution_id"]

    programs = Programdb.objects.filter(institution_id=inst_id)

    return render(request, "view_program.html", {"programs": programs})
def edit_program(request, program_id):
    if "institution_id" not in request.session:
        return redirect("institution_login")

    program = Programdb.objects.get(id=program_id)

    if request.method == "POST":
        program.program_name = request.POST.get("program_name")
        program.program_description = request.POST.get("program_description")
        program.program_duration = request.POST.get("program_duration")
        program.program_fee = request.POST.get("program_fee")

        # update image only if a new one is uploaded
        if request.FILES.get("program_image"):
            program.program_image = request.FILES.get("program_image")

        program.save()
        messages.success(request, "Program Updated Successfully!")
        return redirect("view_programs")

    return render(request, "edit_program.html", {"program": program})
def delete_program(request, program_id):
    if "institution_id" not in request.session:
        return redirect("institution_login")

    inst_id = request.session["institution_id"]

    try:
        program = Programdb.objects.get(id=program_id, institution_id=inst_id)
        program.delete()
        messages.success(request, "Program deleted successfully!")
    except Programdb.DoesNotExist:
        messages.error(request, "Program not found or permission denied!")

    return redirect("view_programs")

def add_internship(request):
    if "institution_id" not in request.session:
        return redirect("institution_login")

    if request.method == "POST":
        inst = institutionsdb.objects.get(id=request.session["institution_id"])

        title = request.POST.get("internship_title")
        desc = request.POST.get("internship_description")
        location = request.POST.get("internship_location")
        duration = request.POST.get("internship_duration")
        stipend = request.POST.get("internship_stipend")
        deadline = request.POST.get("deadline")
        image = request.FILES.get("internship_image")

        Internshipdb.objects.create(
            institution=inst,
            internship_title=title,
            internship_description=desc,
            internship_location=location,
            internship_duration=duration,
            internship_stipend=stipend,
            deadline=deadline,
            internship_image=image
        )

        messages.success(request, "Internship added successfully!")
        return redirect("add_internship")

    return render(request, "add_internship.html")
def view_internships(request):
    if "institution_id" not in request.session:
        return redirect("institution_login")

    inst_id = request.session["institution_id"]
    internships = Internshipdb.objects.filter(institution_id=inst_id)

    return render(request, "view_internship.html", {"internships": internships})
def edit_internship(request, internship_id):
    if "institution_id" not in request.session:
        return redirect("institution_login")

    internship = Internshipdb.objects.get(id=internship_id)

    if request.method == "POST":
        internship.internship_title = request.POST.get("internship_title")
        internship.internship_description = request.POST.get("internship_description")
        internship.internship_location = request.POST.get("internship_location")
        internship.internship_duration = request.POST.get("internship_duration")
        internship.internship_stipend = request.POST.get("internship_stipend")
        internship.deadline = request.POST.get("deadline")

        if request.FILES.get("internship_image"):
            internship.internship_image = request.FILES.get("internship_image")

        internship.save()
        messages.success(request, "Internship Updated Successfully!")
        return redirect("view_internships")

    return render(request, "edit_internship.html", {"internship": internship})
def delete_internship(request, internship_id):
    if "institution_id" not in request.session:
        return redirect("institution_login")

    inst_id = request.session["institution_id"]

    try:
        internship = Internshipdb.objects.get(id=internship_id, institution_id=inst_id)
        internship.delete()
        messages.success(request, "Internship removed successfully!")
    except Internshipdb.DoesNotExist:
        messages.error(request, "Permission denied or internship not found!")

    return redirect("view_internships")

def institution_logout(request):
    request.session.flush()   # clears all session data
    return redirect("home_page")





















