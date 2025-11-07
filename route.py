from api.enhance_resume import enhance_resume
from api.identify_gaps_overlaps import identify_gaps_overlaps
from api.overlap_explanation import overlap_explanation
from api.interview_questions import interview_questions
from api.compare_resume import compare_resume
from api.pre_screening_questions import pre_screening_questions
from api.detailed_screening_questions import detailed_screening_questions
from api.get_candidate import get_candidate
from api.candidate_onboarding import candidate_onboarding
from api.upload_resume import upload_resume
from api.get_jobdata import get_jobdata
from api.resume_acceptance import resume_acceptance
from api.job_search import job_search
from api.candidate_search import candidate_search
from api.rtr_email import rtr_email
from api.open_position import open_position
from api.company_achievements import company_achievements_email
from api.project_success_story import project_success_story
from api.location_insights import location_insights
from api.enhance_generate_jd import enhance_generate_jd
from api.new_partnership_announcements import new_partnership_announcements
from api.login_authentication import login_authentication
from api.find_job import find_job
from api.customer_submission_email import customer_submission_email
from api.multiple_boolean_search import multiple_boolean_search
from api.upload_resume_mod import upload_resume_mod
from api.candidate_notifications import candidate_notifications
from api.multiple_nlp_search import multiple_nlp_search
from api.followup_rtr import followup_rtr
from api.candidate_referral import candidate_referral
from api.candidate_offboarding import candidate_offboarding
from api.candidate_search_direct import candidate_search_direct
from api.scorecard_generation import scorecard_generation
from api.interview_first_email import interview_first_email
from api.candidate_search_modified import candidate_search_modified
from api.followup_interview_availability import followup_interview_availability
from api.offer_acceptance_follow_up import offer_acceptance_follow_up
from api.interview_confirmation_client import interview_confirmation_client



"""Initializing the routes of all the APIs here."""
def initialize_routes(api):
    api.add_resource(enhance_resume, "/eximius/api/enhanceresume")  
    api.add_resource(identify_gaps_overlaps, "/eximius/api/identifygapsoverlaps") 
    api.add_resource(overlap_explanation, "/eximius/api/overlapexplanation")  
    api.add_resource(interview_questions, "/eximius/api/interviewquestions")
    api.add_resource(compare_resume, "/eximius/api/compareresume")
    api.add_resource(pre_screening_questions,"/eximius/api/prescreeningquestions")
    api.add_resource(detailed_screening_questions,"/eximius/api/detailedscreeningquestions")
    api.add_resource(candidate_onboarding,"/eximius/api/candidateonboardingemail")
    api.add_resource(get_candidate,"/eximius/api/getData/getcandidate")
    api.add_resource(upload_resume,"/eximius/api/getData/uploadresume")
    api.add_resource(get_jobdata,"/eximius/api/getData/getjobdata")
    api.add_resource(resume_acceptance, "/eximius/api/resumeacceptance")
    api.add_resource(job_search,"/eximius/api/jobsearch")
    api.add_resource(candidate_search,"/eximius/api/candidatesearch")
    api.add_resource(rtr_email, "/eximius/api/rtremail")
    api.add_resource(open_position,"/eximius/api/openposition")
    api.add_resource(project_success_story,"/eximius/api/projectsucessstory")
    api.add_resource(company_achievements_email,"/eximius/api/companyachievementsemail")
    api.add_resource(enhance_generate_jd,"/eximius/api/enhancegeneratejd")
    api.add_resource(new_partnership_announcements,"/eximius/api/newpartnershipannouncements")
    api.add_resource(location_insights,"/eximius/api/locationinsights")
    api.add_resource(login_authentication,"/eximius/api/loginauth")
    api.add_resource(find_job,'/eximius/api/getData/Job')
    api.add_resource(customer_submission_email,'/eximius/api/customersubmissionemail')
    api.add_resource(multiple_boolean_search,'/eximius/api/booleansearch')
    api.add_resource(upload_resume_mod,"/eximius/api/getData/uploadresumemod")
    api.add_resource(candidate_notifications,"/eximius/api/candidatenotifications")
    api.add_resource(multiple_nlp_search,'/eximius/api/nlpsearch')
    api.add_resource(followup_rtr,'/eximius/api/followuprtr')    
    api.add_resource(candidate_referral,'/eximius/api/referralemail')
    api.add_resource(candidate_offboarding,'/eximius/api/candidateoffboarding')    
    api.add_resource(scorecard_generation,"/eximius/api/scorecardgeneration")
    api.add_resource(candidate_search_direct,"/eximius/api/candidatesearchdirect")
    api.add_resource(interview_first_email,"/eximius/api/interviewfirstemail")
    api.add_resource(candidate_search_modified,"/eximius/api/candidatesearchmodified")
    api.add_resource(followup_interview_availability,"/eximius/api/followupinterviewavailability")    
    api.add_resource(interview_confirmation_client,"/eximius/api/interviewconfirmationclient")
    api.add_resource(offer_acceptance_follow_up,"/eximius/api/offeracceptancefollowup")