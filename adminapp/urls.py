from django.urls import path
from adminapp import views

urlpatterns = [

    path('index_page/', views.index_page, name="index_page"),
    path('add_institutions/', views.add_institutions, name="add_institutions"),
    path('add_institutions_data/', views.add_institutions_data, name="add_institutions_data"),
    path('view_institutions/',views.view_institutions, name="view_institutions"),
    path('edit_institutions/<int:institution_id>/', views.edit_institutions, name="edit_institutions"),
    path('update_institutions/<int:inst_id>/', views.update_institutions, name="update_institutions"),
    path('delete_institutions/<int:i_id>/', views.delete_institution, name="delete_institution"),
    path("view_users/", views.view_users, name="view_users"),
    path('view-messages/', views.view_messages, name='view_messages'),
    path('delete-message/<int:message_id>/', views.delete_message, name='delete_message'),
    path('admin/feedbacks/', views.institution_feedbacks, name='institution_feedbacks'),

    path('admin_login/',views.admin_login,name="admin_login"),
    path('admin_logout/', views.admin_logout, name="admin_logout"),



]