from django.urls import path
from webapp import views

urlpatterns = [
    path('home_page/',views.home_page, name="home_page"),
    path('about_us/', views.about_page, name="about_page"),
    path('institution_page/', views.institution_page, name="institution_page"),
    path('signup_user/',views.signup_user, name="signup_user"),
    path('user_login/', views.user_login, name="user_login"),
    path('signup_user_data/',views.signup_user_data, name="signup_user_data"),
    path('user_login_session/', views.user_login_session, name="user_login_session"),
    path('logout/', views.user_logout, name='user_logout'),
    path('opportunities_page/', views.opportunities_page, name='opportunities_page'),
    path('countries_page/', views.countries_page, name="countries_page"),
    path('contact_page/',views.contact_page, name="contact_page"),
    path('contact_data_save/',views.contact_data_save, name="contact_data_save"),
    path('institution_details/<int:id>/', views.institution_details, name='institution_details'),


    path('favorite/course/<int:course_id>/', views.add_favorite_course, name='add_favorite_course'),
    path('favorite/job/<int:job_id>/', views.add_favorite_job, name='add_favorite_job'),
    path('favorite/program/<int:program_id>/', views.add_favorite_program, name='add_favorite_program'),
    path('favorite/internship/<int:internship_id>/', views.add_favorite_internship, name='add_favorite_internship'),

    path('favorites/', views.favorites_page, name='favorites_page'),
    path('feedback/<int:institution_id>/',views.add_feedback,name='add_feedback'),
    path('favorite/remove/<int:fav_id>/', views.remove_favorite, name='remove_favorite'),

]