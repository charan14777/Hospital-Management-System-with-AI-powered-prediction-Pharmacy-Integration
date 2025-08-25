"""

Developed By : Charan kumar



"""




from django.contrib import admin
from django.urls import path
from hospital import views
from django.contrib.auth.views import LoginView,LogoutView


#-------------FOR ADMIN RELATED URLS
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home_view,name=''),


    path('aboutus', views.aboutus_view),
    path('contactus', views.contactus_view),


    path('adminclick', views.adminclick_view),
    path('doctorclick', views.doctorclick_view),
    path('patientclick', views.patientclick_view),
    path('pharmacyclick', views.pharmacyclick_view),
    path('medicineVendorclick', views.medicineVendorclick_view),


    path('adminsignup', views.admin_signup_view),
    path('doctorsignup', views.doctor_signup_view,name='doctorsignup'),
    path('patientsignup', views.patient_signup_view),
    path('pharmacysignup', views.pharmacy_signup_view),
    path('medicinevendorsignup', views.medicinevendor_signup_view),

    
    path('adminlogin', LoginView.as_view(template_name='hospital/adminlogin.html')),
    path('doctorlogin', LoginView.as_view(template_name='hospital/doctorlogin.html')),
    path('patientlogin', LoginView.as_view(template_name='hospital/patientlogin.html')),
    path('pharmacylogin', LoginView.as_view(template_name='hospital/pharmacylogin.html')),
    path('medicinevendorlogin', LoginView.as_view(template_name='hospital/medicinevendorlogin.html')),



    path('afterlogin', views.afterlogin_view,name='afterlogin'),
    path('logout', LogoutView.as_view(template_name='hospital/index.html'),name='logout'),


    path('admin-dashboard', views.admin_dashboard_view,name='admin-dashboard'),

    path('admin-doctor', views.admin_doctor_view,name='admin-doctor'),
    path('admin-view-doctor', views.admin_view_doctor_view,name='admin-view-doctor'),
    path('delete-doctor-from-hospital/<int:pk>', views.delete_doctor_from_hospital_view,name='delete-doctor-from-hospital'),
    path('update-doctor/<int:pk>', views.update_doctor_view,name='update-doctor'),
    path('admin-add-doctor', views.admin_add_doctor_view,name='admin-add-doctor'),
    path('admin-approve-doctor', views.admin_approve_doctor_view,name='admin-approve-doctor'),
    path('approve-doctor/<int:pk>', views.approve_doctor_view,name='approve-doctor'),
    path('reject-doctor/<int:pk>', views.reject_doctor_view,name='reject-doctor'),
    path('admin-view-doctor-specialisation',views.admin_view_doctor_specialisation_view,name='admin-view-doctor-specialisation'),


    path('admin-patient', views.admin_patient_view,name='admin-patient'),
    path('admin-view-patient', views.admin_view_patient_view,name='admin-view-patient'),
    path('delete-patient-from-hospital/<int:pk>', views.delete_patient_from_hospital_view,name='delete-patient-from-hospital'),
    path('update-patient/<int:pk>', views.update_patient_view,name='update-patient'),
    path('admin-add-patient', views.admin_add_patient_view,name='admin-add-patient'),
    path('admin-approve-patient', views.admin_approve_patient_view,name='admin-approve-patient'),
    path('approve-patient/<int:pk>', views.approve_patient_view,name='approve-patient'),
    path('reject-patient/<int:pk>', views.reject_patient_view,name='reject-patient'),
    path('admin-discharge-patient', views.admin_discharge_patient_view,name='admin-discharge-patient'),
    path('discharge-patient/<int:pk>', views.discharge_patient_view,name='discharge-patient'),
    path('download-pdf/<int:pk>', views.download_pdf_view,name='download-pdf'),




    path('admin-appointment', views.admin_appointment_view,name='admin-appointment'),
    path('admin-view-appointment', views.admin_view_appointment_view,name='admin-view-appointment'),
    path('admin-add-appointment', views.admin_add_appointment_view,name='admin-add-appointment'),
    path('admin-approve-appointment', views.admin_approve_appointment_view,name='admin-approve-appointment'),
    path('approve-appointment/<int:pk>', views.approve_appointment_view,name='approve-appointment'),
    path('reject-appointment/<int:pk>', views.reject_appointment_view,name='reject-appointment'),

    path('admin-pharmacy', views.admin_pharmacy_view,name='admin-pharmacy'),
    path('admin-add-pharmacy', views.admin_add_pharmacy_view,name='admin-add-pharmacy'),
    path('admin-approve-pharmacy', views.admin_approve_pharmacy_view,name='admin-approve-pharmacy'),
    path('delete-pharmacy-from-hospital/<int:pk>', views.delete_pharmacy_from_hospital_view,name='delete-pharmacy-from-hospital'),
    path('update-pharmacy/<int:pk>', views.update_pharmacy_view,name='update-pharmacy'),
    path('approve-pharmacy/<int:pk>', views.approve_pharmacy_view,name='approve-pharmacy'),
    path('reject-pharmacy/<int:pk>', views.reject_pharmacy_view,name='reject-pharmacy'),
    path('admin-view-pharmacy', views.admin_view_pharmacy_view,name='admin-view-pharmacy'),  

    path('admin-medicineVendors', views.admin_vendor_view,name='admin-medicineVendors'),
    path('admin-add-medicineVendors', views.admin_add_medicineVendors_view,name='admin-add-medicineVendors'),
    path('admin-approve-medicineVendors', views.admin_approve_medicineVendor_view,name='admin-approve-medicineVendors'),
    path('delete-medicineVendors-from-hospital/<int:pk>', views.delete_medicineVendors_from_hospital_view,name='delete-medicineVendors-from-hospital'),
    path('update-medicineVendors/<int:pk>', views.update_medicineVendors_view,name='update-medicineVendors'),
    path('approve-medicineVendors/<int:pk>', views.approve_medicineVendors_view,name='approve-medicineVendors'),
    path('reject-medicineVendors/<int:pk>', views.reject_medicineVendors_view,name='reject-medicineVendors'),
    path('admin-view-medicineVendors', views.admin_view_medicineVendors_view,name='admin-view-medicineVendors'),

]


#---------FOR DOCTOR RELATED URLS-------------------------------------
urlpatterns +=[
    path('doctor-dashboard', views.doctor_dashboard_view,name='doctor-dashboard'),
    path('search', views.search_view,name='search'),

    path('doctor-patient', views.doctor_patient_view,name='doctor-patient'),
    path('doctor-view-patient', views.doctor_view_patient_view,name='doctor-view-patient'),
    path('doctor-view-discharge-patient',views.doctor_view_discharge_patient_view,name='doctor-view-discharge-patient'),

    path('doctor-appointment', views.doctor_appointment_view,name='doctor-appointment'),
    path('doctor-view-appointment', views.doctor_view_appointment_view,name='doctor-view-appointment'),
    path('doctor-delete-appointment',views.doctor_delete_appointment_view,name='doctor-delete-appointment'),
    path('delete-appointment/<int:pk>', views.delete_appointment_view,name='delete-appointment'),
]




#---------FOR PATIENT RELATED URLS-------------------------------------
urlpatterns +=[

    path('patient-dashboard', views.patient_dashboard_view,name='patient-dashboard'),
    path('patient-appointment', views.patient_appointment_view,name='patient-appointment'),
    path('patient-book-appointment', views.patient_book_appointment_view,name='patient-book-appointment'),
    path('patient-view-appointment', views.patient_view_appointment_view,name='patient-view-appointment'),
    path('patient-view-doctor', views.patient_view_doctor_view,name='patient-view-doctor'),
    path('searchdoctor', views.search_doctor_view,name='searchdoctor'),
    path('patient-discharge', views.patient_discharge_view,name='patient-discharge'),

]

urlpatterns +=[

    path('pharmacy-dashboard', views.pharmacy_dashboard_view,name='pharmacy-dashboard'),
    path('pharmacy-add-tender', views.pharmacy_add_tender_view,name='pharmacy-add-tender'),
    path('pharmacy-view-bids', views.pharmacy_view_bids_view,name='pharmacy-view-bids'),

]

urlpatterns +=[

    path('medicineVendor-dashboard', views.medicinevendor_dashboard_view,name='medicineVendor-dashboard'),
    path('patient-appointment', views.patient_appointment_view,name='patient-appointment'),
    path('patient-book-appointment', views.patient_book_appointment_view,name='patient-book-appointment'),
    path('patient-view-appointment', views.patient_view_appointment_view,name='patient-view-appointment'),
    path('patient-view-doctor', views.patient_view_doctor_view,name='patient-view-doctor'),
    path('searchdoctor', views.search_doctor_view,name='searchdoctor'),
    path('patient-discharge', views.patient_discharge_view,name='patient-discharge'),

]

