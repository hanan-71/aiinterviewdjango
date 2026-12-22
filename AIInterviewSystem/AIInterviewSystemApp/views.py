from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.views import View

from AIInterviewSystemApp.form import *
from AIInterviewSystemApp.models import *

# Create your views here.




class LoginPage(View):
    def get(self,request):
        return render(request, 'login.html')
    def post(self, request):
        try:
            username1 = request.POST['username']
            password1 = request.POST['Password']

            login_obj = LoginTable.objects.get(Username=username1,Password=password1)

            request.session['userid'] = login_obj.id

            if login_obj.Usertype == "admin":
                return HttpResponse('''<script>alert("Login successful");window.location = "/AdminDashboard";</script>''')

            elif login_obj.Usertype == "HR":
                return HttpResponse('''<script>alert("HR login successful");window.location = "/HRDashboard";</script>''')

            elif login_obj.Usertype == "candidate":
                return HttpResponse('''<script>alert("Login successful");window.location = "/CandidateDashboard";</script>''')
            
            else:
                return HttpResponse('''<script>alert("Invalid user");window.location = "/login";</script>''')

        except LoginTable.DoesNotExist:
            return HttpResponse('''<script>alert("Invalid credentials");window.location = "/login";</script>''')
            




# //////////////////////////////////// ADMIN /////////////////////////////////////

class ComplaintsPage(View):
    def get(self,request):
        c=ComplaintsTable.objects.all()
        return render(request, 'admin/complaints.html',{'complaints':c})

class SendReply(View):
    def post(self,request,cid):
        obj=ComplaintsTable.objects.get(id=cid)
        obj.Reply=request.POST['Reply']
        obj.save()
        return HttpResponse('''<script>alert("Reply added");window.location = "/ComplaintsPage";</script>''')


class VerifyHR(View):
    def get(self,request):
        c=HRTable.objects.all()
        return render(request, 'admin/verify.html',{'hr':c})

class AcceptHr(View):
    def get(self,request, lid):
        obj=LoginTable.objects.get(id=lid)
        obj.Usertype='HR'
        obj.save()
        return HttpResponse('''<script>alert("Accepted");window.location = "/VerifyHR";</script>''')

class RejectHr(View):
    def get(self,request, lid):
        obj=LoginTable.objects.get(id=lid)
        obj.Usertype='Rejected'
        obj.save()
        return HttpResponse('''<script>alert("Rejected");window.location = "/VerifyHR";</script>''')

class ViewCandidate(View):
    def get(self,request):
        c=CandidateTable.objects.all()
        return render(request, 'admin/view candidate.html',{'candidate':c})

class AcceptCandidate(View):
    def get(self,request, lid):
        obj=LoginTable.objects.get(id=lid)
        obj.Usertype='candidate'
        obj.save()
        return HttpResponse('''<script>alert("Accepted");window.location = "/ViewCandidate";</script>''')

class RejectCandidate(View):
    def get(self,request, lid):
        obj=LoginTable.objects.get(id=lid)
        obj.Usertype='Rejected'
        obj.save()
        return HttpResponse('''<script>alert("Rejected");window.location = "/ViewCandidate";</script>''')

class ViewFeedback(View):
    def get(self,request):
        c=FeedbackTable.objects.all()
        return render(request, 'admin/view feedback.html',{'feedback':c})

class AdminDashboard(View):
    def get(self,request):
        return render(request, 'admin/admin dashboard.html')


# //////////////////////////////////////////// CANDIDATE////////////////////////


class CandidateReg(View):
    def get(self,request):
        return render(request, 'candidate/candidate reg.html')

    def post(self,request):
        c=CandidateForm(request.POST)
        if c.is_valid():
            form=c.save(commit= False)
            form.LOGIN=LoginTable.objects.create(Username=request.POST['Username'],Password=request.POST['Password'],Usertype="pending")
            form.save()
            return redirect('/')

class JobApplication(View):
    def get(self,request):
        c=JobApplicationTable.objects.all()
        return render(request, 'candidate/job application.html',{'JobApplication':c})

class JobTables(View):
    def get(self,request):
        c=JobTable.objects.all()
        return render(request, 'candidate/job table.html',{'job':c})

class Send_request(View):
    def get(self,request, jid):
        obj=JobTable.objects.get(id=jid)
        request_obj=JobApplicationTable()
        request_obj.JOB=obj
        request_obj.RESUME=ResumeTable.objects.get(CANDIDATE__LOGIN_id=request.session['userid'])
        request_obj.Status='pending'
        request_obj.save()
        return HttpResponse('''<script>alert("Application send successfully");window.location = "/JobTable";</script>''')


class Resume(View):
    def get(self,request):
        return render(request, 'candidate/resume.html')

    def post(self,request):
        title=request.POST['Title']
        file=request.FILES['File']
        resume_obj=ResumeTable()
        resume_obj.CANDIDATE=CandidateTable.objects.get(LOGIN_id=request.session['userid'])
        resume_obj.File=file
        resume_obj.Title=title
        resume_obj.save()
        return HttpResponse('''<script>alert("Resume send successfully");window.location = "/ViewResume";</script>''')

class ViewResume(View):
    def get(self,request):
        obj=ResumeTable.objects.filter(CANDIDATE__LOGIN_id=request.session['userid'])
        return render(request, 'candidate/view resume.html',{'resume':obj})

class DeleteResume(View):
    def get(self,request, id):
        obj=ResumeTable.objects.get(id=id)
        obj.delete()
        return HttpResponse('''<script>alert("Deleted");window.location = "/ViewResume";</script>''')
    

class CandidateDashboard(View):
    def get(self,request):
        return render(request, 'candidate/candidate dashboard.html')

# ///////////////////////////HR///////////////////////////

class CandidateRequest(View):
    def get(self,request):
        c=JobApplicationTable.objects.all()
        return render(request, 'HR/verify candidate.html',{'candidate':c})

class AcceptCandidateRequest(View):
    def get(self,request, lid):
        obj=JobApplicationTable.objects.get(id=lid)
        obj.Status='Accepted'
        obj.save()
        return HttpResponse('''<script>alert("Accepted");window.location = "/CandidateRequest";</script>''')

class RejectCandidateRequest(View):
    def get(self,request, lid):
        obj=JobApplicationTable.objects.get(id=lid)
        obj.Status='Rejected'
        obj.save()
        return HttpResponse('''<script>alert("Rejected");window.location = "/CandidateRequest";</script>''')

class FeedbackAndComplaints(View):
    def get(self,request):
        c=FeedbackTable.objects.all()
        return render(request, 'HR/feedback and complaints.html',{'feedback':c})

class JobManage(View):
    def get(self,request):
        c=JobTable.objects.all()
        return render(request, 'HR/job manage.html',{'job':c})

class DeleteJob(View):
    def get(self,request, jid):
        obj=JobTable.objects.get(id=jid)
        obj.delete()
        return HttpResponse('''<script>alert("Deleted");window.location = "/JobManage";</script>''')

class Registration(View):
    def get(self,request):
        return render(request, 'HR/registration.html')

    def post(self,request):
        f=HRForm(request.POST)
        if f.is_valid():
            form=f.save(commit= False)
            form.LOGIN=LoginTable.objects.create(Username=request.POST['Username'],Password=request.POST['Password'],Usertype="pending")
            form.save()
            return redirect('/')

class HRDashboard(View):
    def get(self,request):
        return render(request, 'HR/HR dashboard.html')

class AddJob(View):
    def get(self,request):
        return render(request, 'HR/add job.html')

    def post(self,request):
        f=JobForm(request.POST, request.FILES)
        if f.is_valid():
            form=f.save(commit= False)
            form.HR=HRTable.objects.get(LOGIN_id=request.session['userid'])
            form.save()
            return redirect("/JobManage")

class EditJob(View):
    def get(self,request,jid):
        obj=JobTable.objects.get(id=jid)
        return render(request, 'HR/edit job.html',{'job':obj, 'date':str(obj.Expdate)})

    def post(self,request,jid):
        obj=JobTable.objects.get(id=jid)
        f=JobForm(request.POST, instance=obj)
        if f.is_valid():
            form=f.save(commit= False)
            form.save()
            return redirect("/JobManage")












