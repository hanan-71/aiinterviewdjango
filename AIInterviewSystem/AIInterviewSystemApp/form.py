from django.forms import ModelForm

from AIInterviewSystemApp.models import *
class LoginForm(ModelForm):
    class Meta():
        model=LoginTable
        fields=['Username','Password','Usertype']

class HRForm(ModelForm):
    class Meta():
        model=HRTable
        fields=['Name','Address','Phone','Email']

class CandidateForm(ModelForm):
    class Meta():
        model=CandidateTable
        fields=['Name','Age','Gender','Address','Phone','Email','Qualification']

class FeedbackForm(ModelForm):
    class Meta():
        model=FeedbackTable
        fields=['Feedback','Rate']

class ComplaintsForm(ModelForm):
    class Meta():
        model=ComplaintsTable
        fields=['Complaint','Reply']

class ResumeForm(ModelForm):
    class Meta():
        model=ResumeTable
        fields=['File','Title']

class JobForm(ModelForm):
    class Meta():
        model=JobTable
        fields=['JobName','Description','Qualification','Requirment', 'Img','CutOff_score','Expdate','Experience','Package','Skill']

class JobApplicationForm(ModelForm):
    class Meta():
        model=JobApplicationTable
        fields=['Status']

class WebCamVideoForm(ModelForm):
    class Meta():
        model=WebCamVideo
        fields=['Video_file']

class QuestionForm(ModelForm):
    class Meta():
        model=QuestionTable
        fields=['question_text','answer_text','score']

class ResultForm(ModelForm):
    class Meta():
        model=ResultTable
        fields=['Score'] 

class UserAnswerForm(ModelForm):
    class Meta():
        model=UserAnswer
        fields=['user_answer','ai_score']