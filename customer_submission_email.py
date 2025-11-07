from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.customer_submission_email_helper import customer_submission_email_helper
from helper.doc_converter_helper import doc_converter
from database.cosmos_db import cosmos_db_jd
from helper.api_authentication_helper import token_required

class customer_submission_email(Resource):
    @token_required
    def post(self):
        try:
            jd_id = request.form.get('job_id')
            skills = request.form.get('skills')
            job_primary_skill = request.form.get('jobPrimarySkill')
            job_experience = request.form.get('jobExperience')
            certification_and_licenses = request.form.get('CertificationAndLicenses')
            job_title = request.form.get('jobTitle')
            job_domain = request.form.get('jobDomain')
            location = request.form.get('location')
            client_name =  request.form.get('clientName')

            resume_file = request.files.get('file')
            resume_content = request.form.get('resume_content')
            jd = request.form.get('jd')
            

            ed_qualification = request.form.get('education')
            sender_name = request.form.get('senderName')
            sender_position = request.form.get('senderPosition')
            sender_email = request.form.get('senderEmail')
            sender_phone_number = request.form.get('senderPhoneNumber')
            sender_company_name = request.form.get('senderCompanyName')

            if resume_file and resume_file.filename != "":
                txt_resume = doc_converter(resume_file)
            elif resume_content and resume_content != "":
                txt_resume = resume_content
            else:
                return make_response(jsonify({"error": "Invalid input. 'file' or 'resume_content' is required.", "status_code": 400}), 400)

            if jd and jd != "":
                job_dec = jd
            elif jd_id and jd_id != "":
                jd_detail = cosmos_db_jd("").find_item_in_cosmos(id=jd_id)
                if jd_detail:
                    job_dec = jd_detail[0]["jobDescInformation"]["aboutJD"]
                else:
                    return make_response(jsonify({"error": "Invalid input. 'JD id' not exist", "status_code": 400}), 400)
            else:
                return make_response(jsonify({"error": "Invalid input. 'JD id' or 'JD content' is required.", "status_code": 400}), 400)

            result = customer_submission_email_helper(txt_resume, job_dec, job_primary_skill, skills, job_experience, ed_qualification, certification_and_licenses,job_title,client_name, location, job_domain, sender_name, sender_email, sender_position, sender_phone_number, sender_company_name)
            return make_response(jsonify(result), result.get("status_code", 200))

        except Exception as e:
            return make_response(jsonify({"error": str(e), "status_code": 400}))