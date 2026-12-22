"""
URL configuration for AIInterviewSystem project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from AIInterviewSystemApp.views import *
urlpatterns = [

    path('',LoginPage.as_view(), name='LoginPage'),

    # ///////////////////////////////// ADMIN //////////////////////////////////////////
    path('ComplaintsPage',ComplaintsPage.as_view(), name='ComplaintsPage'),
    path('SendReply/<int:cid>', SendReply.as_view(), name='SendReply'),
    path('VerifyHR',VerifyHR.as_view(), name='VerifyHR'),
    path('AcceptHr/<int:lid>', AcceptHr.as_view(), name='AcceptHr'),
    path('RejectHr/<int:lid>', RejectHr.as_view(), name='RejectHr'),
    path('ViewCandidate',ViewCandidate.as_view(), name='ViewCandidate'),
    path('AcceptCandidate/<int:lid>', AcceptCandidate.as_view(), name='AcceptCandidate'),
    path('RejectCandidate/<int:lid>', RejectCandidate.as_view(), name='RejectCandidate'),
    path('ViewFeedback',ViewFeedback.as_view(), name='ViewFeedback'),
    path('AdminDashboard',AdminDashboard.as_view(), name='AdminDashboard'),


    # //////////////////////////////////////////////CANDIDATE////////////////////////
    path('CandidateReg',CandidateReg.as_view(), name='CandidateReg'),
    path('JobApplication',JobApplication.as_view(), name='JobApplication'),
    path('JobTable',JobTables.as_view(), name='JobTable'),
    path('Send_request/<int:jid>',Send_request.as_view(), name='Send_request'),
    path('Resume',Resume.as_view(), name='Resume'),
    path('ViewResume',ViewResume.as_view(), name='ViewResume'),
    path('DeleteResume/<int:id>',DeleteResume.as_view(), name='DeleteResume'),
    path('CandidateDashboard',CandidateDashboard.as_view(), name='CandidateDashboard'),

    # /////////////////////////HR///////////////////////////////////
    path('CandidateRequest',CandidateRequest.as_view(), name='CandidateRequest'),
    path('AcceptCandidateRequest/<int:lid>', AcceptCandidateRequest.as_view(), name='AcceptCandidateRequest'),
    path('RejectCandidateRequest/<int:lid>', RejectCandidateRequest.as_view(), name='RejectCandidateRequest'),
    path('FeedbackAndComplaints',FeedbackAndComplaints.as_view(), name='FeedbackAndComplaints'),
    path('JobManage',JobManage.as_view(), name='JobManage'),
    path('DeleteJob/<int:jid>', DeleteJob.as_view(), name='DeleteJob'),
    path('Registration',Registration.as_view(), name='Registration'),
    path('HRDashboard',HRDashboard.as_view(), name='HRDashboard'),
    path('AddJob', AddJob.as_view(), name='AddJob'),
    path('EditJob/<int:jid>', EditJob.as_view(), name='EditJob'),

    # ////////////////////////////////////////////////////////////////

  





   
]
