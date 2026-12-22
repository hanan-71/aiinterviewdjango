from django.contrib import admin

from AIInterviewSystemApp.models import CandidateTable, ComplaintsTable, FeedbackTable, HRTable, JobApplicationTable, JobTable, LoginTable, QuestionTable, ResultTable, ResumeTable, VideoTable

# Register your models here.

admin.site.register(LoginTable)
admin.site.register(HRTable)
admin.site.register(CandidateTable)
admin.site.register(FeedbackTable)
admin.site.register(ComplaintsTable)
admin.site.register(ResumeTable)
admin.site.register(JobTable)
admin.site.register(JobApplicationTable)
admin.site.register(VideoTable)
admin.site.register(QuestionTable)
admin.site.register(ResultTable)