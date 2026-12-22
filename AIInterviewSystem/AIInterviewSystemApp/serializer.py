from rest_framework import serializers

from AIInterviewSystemApp.models import CandidateTable, ComplaintsTable, FeedbackTable, HRTable, JobApplicationTable, JobTable, LoginTable, QuestionTable, ResultTable, ResumeTable, UserAnswer


class LoginTableserializer(serializers.ModelSerializer):
    class Meta:
        model=LoginTable
        fields=['Username','Password','Usertype']

class HRserializer(serializers.ModelSerializer):
    class Meta:
        model=HRTable
        fields=['LOGIN','Name','Address','Phone','Email']

class CandidateTableserializer(serializers.ModelSerializer):
    class Meta:
        model=CandidateTable
        fields=['LOGIN','Name','Age','Gender','Address','Phone','Email','Qualification']

class FeedbackTableserializer(serializers.ModelSerializer):
    class Meta:
        model=FeedbackTable
        fields=['Feedback','CANDIDATE','Date','Rate']

class ComplaintsTableserializer(serializers.ModelSerializer):
    class Meta:
        model=ComplaintsTable
        fields=['CANDIDATE','Complaint','Date','Reply']

class JobTableserializer(serializers.ModelSerializer):
    class Meta:
        model=JobTable
        fields=['HR','JobName','Description','Expdate','Experience','Package','Skill','Qualification','Requirement','Img','CutOff_score','CreatedDate']

class ResumeTableserializer(serializers.ModelSerializer):
    class Meta:
        model=ResumeTable
        fields=['CANDIDATE','JOBTABLE','Date','File','Title']  

class JobApplicationTableserializer(serializers.ModelSerializer):
    class Meta:
        model=JobApplicationTable
        fields=['Date','RESUME','JOB','Status']

class QuestionTableserializer(serializers.ModelSerializer):
    class Meta:
        model=QuestionTable   
        fields=['JOB','question_text','answer_text','score','created_at']

class ResultTableserializer(serializers.ModelSerializer):
    class Meta:
        model=ResultTable
        fields=['CANDIDATE','QUESTION','Score','Date']

class UserAnswerserializer(serializers.ModelSerializer):
    class Meta:
        model=UserAnswer
        fields=['QUESTION','CANDIDATE','user_answer','ai_score','created_at']
          
