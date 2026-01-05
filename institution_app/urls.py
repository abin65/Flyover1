from django.urls import path
from institution_app import views

urlpatterns = [

    path('int_index_page/', views.int_index_page, name="int_index_page"),
    path('institution_login/', views.institution_login, name="institution_login"),
    path('login_check/', views.institution_login_check, name="institution_login_check"),
    path('dashboard/', views.institution_dashboard, name="institution_dashboard"),
    path('institution_profile/', views.institution_profile, name="institution_profile"),


    path('add_course/', views.add_course, name="add_course"),
    path('courses/', views.view_courses, name="view_courses"),
    path('courses/edit/<int:course_id>/', views.edit_course, name="edit_course"),
    path('delete_course/<int:course_id>/', views.delete_course, name="delete_course"),

    path('add_job/', views.add_job, name="add_job"),
    path('view_jobs/', views.view_jobs, name="view_jobs"),
    path('edit_job/<int:job_id>/', views.edit_job, name="edit_job"),
    path('delete_job/<int:job_id>/', views.delete_job, name="delete_job"),

    path('add_program/', views.add_program, name='add_program'),
    path('view_programs/', views.view_programs, name="view_programs"),
    path('edit_program/<int:program_id>/', views.edit_program, name='edit_program'),
    path('delete_program/<int:program_id>/', views.delete_program, name='delete_program'),

    path('add_internship/', views.add_internship, name="add_internship"),
    path('view_internships/', views.view_internships, name="view_internships"),
    path('edit_internship/<internship_id>/',views.edit_internship, name="edit_internship"),
    path('delete_internship/<internship_id>/', views.delete_internship,name="delete_internship"),

    path('institution_logout/', views.institution_logout, name="institution_logout"),





]