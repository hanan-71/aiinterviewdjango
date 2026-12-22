from django.db import models

# Create your models here.
class LoginTable(models.Model):
    Username = models.CharField(max_length=30, null=True, blank=True)
    Password = models.CharField(max_length=30, null=True, blank=True)
    Usertype = models.CharField(max_length=30, null=True, blank=True)

class HRTable(models.Model):
    LOGIN = models.ForeignKey(LoginTable, on_delete=models.CASCADE, null=True, blank=True)
    Name = models.CharField(max_length=30, null=True, blank=True)
    Address = models.CharField(max_length=100, null=True, blank=True)
    Phone = models.BigIntegerField(null=True, blank=True)
    Email = models.CharField(max_length=30, null=True, blank=True)

class CandidateTable(models.Model):
    LOGIN = models.ForeignKey(LoginTable, on_delete=models.CASCADE, null=True, blank=True)
    Name = models.CharField(max_length=30, null=True, blank=True)
    Age = models.IntegerField(null=True, blank=True)
    Gender = models.CharField(max_length=20, null=True, blank=True)
    Address = models.CharField(max_length=50, null=True, blank=True)
    Phone = models.BigIntegerField(null=True, blank=True)
    Email = models.CharField(max_length=30, null=True, blank=True)
    Qualification = models.CharField(max_length=500, null=True, blank=True)

class FeedbackTable(models.Model):
    Feedback = models.CharField(max_length=200, null=True, blank=True)
    CANDIDATE = models.ForeignKey(CandidateTable, on_delete=models.CASCADE, null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)
    Rate = models.FloatField(null=True, blank=True)

class ComplaintsTable(models.Model):
    CANDIDATE = models.ForeignKey(CandidateTable, on_delete=models.CASCADE, null=True, blank=True)
    Complaint = models.CharField(max_length=200, null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)
    Reply = models.CharField(max_length=200, null=True, blank=True)


class JobTable(models.Model):
    HR = models.ForeignKey(HRTable, on_delete=models.CASCADE, null=True, blank=True)
    JobName = models.CharField(max_length=20, null=True, blank=True)
    Description = models.CharField(max_length=500, null=True, blank=True)
    Expdate = models.DateField(null=True, blank=True)
    Experience = models.CharField(max_length=50, null=True, blank=True)
    Package = models.FloatField(null=True, blank=True)
    Skill = models.CharField(max_length=500, null=True, blank=True)
    Qualification = models.CharField(max_length=500, null=True, blank=True)
    Requirment = models.CharField(max_length=100, blank=True, null=True)
    Img = models.FileField(upload_to="jobimage/", blank=True, null=True)
    CutOff_score = models.IntegerField(blank=True, null=True)
    CreatedDate = models.DateField(auto_now_add=True, null=True, blank=True)

class ResumeTable(models.Model):
    CANDIDATE = models.ForeignKey(CandidateTable, on_delete=models.CASCADE, null=True, blank=True)
    JOBTABLE = models.ForeignKey(JobTable, on_delete=models.CASCADE, null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)
    File = models.FileField(upload_to='file/',null=True, blank=True)
    Title = models.CharField(max_length=100,null=True, blank=True)

class JobApplicationTable(models.Model):
    Date = models.DateField(auto_now_add=True, null=True, blank=True)
    RESUME = models.ForeignKey(ResumeTable, on_delete=models.CASCADE, null=True, blank=True)
    JOB = models.ForeignKey(JobTable, on_delete=models.CASCADE, null=True, blank=True)
    Status = models.CharField(max_length=20, null=True, blank=True)

class VideoTable(models.Model):
    JOBAPPLICATION = models.ForeignKey(JobApplicationTable, on_delete=models.CASCADE, null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)
    Video = models.FileField(null=True, blank=True)


class QuestionTable(models.Model):
    JOB = models.ForeignKey(JobTable, on_delete=models.CASCADE, blank=True, null=True)
    question_text =models.TextField()
    answer_text =models.TextField()
    score = models.IntegerField()
    created_at=models.DateField(auto_now_add=True)

class ResultTable(models.Model):
    CANDIDATE = models.ForeignKey(CandidateTable, on_delete=models.CASCADE, null=True, blank=True)
    QUESTION = models.ForeignKey(QuestionTable, on_delete=models.CASCADE, null=True, blank=True)
    Score = models.IntegerField(null=True, blank=True)
    Date = models.DateField(auto_now_add=True, null=True, blank=True)


class UserAnswer(models.Model):
    QUESTION =models.ForeignKey(QuestionTable,on_delete=models.CASCADE,null=True)
    CANDIDATE =models.ForeignKey(CandidateTable, on_delete=models.CASCADE, null=True, blank=True)
    user_answer =models.TextField()
    ai_score = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)


class WebCamVideo(models.Model):
    RESUME = models.ForeignKey(ResumeTable, on_delete=models.CASCADE, null=True, blank=True)
    JOB = models.ForeignKey(JobTable, on_delete=models.CASCADE, null=True, blank=True)
    Video_file = models.FileField(upload_to='webcam_videos/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)


